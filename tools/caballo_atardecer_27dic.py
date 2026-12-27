#!/usr/bin/env python3
"""27-dic: ChatGPT nos nombró para "best sunset horseback riding, couple, Uvero Alto" con el teléfono de otro negocio.
Las páginas de caballo nombraban a ese negocio en el recorrido: se quita, y una respuesta corta junta esa búsqueda
con nuestro nombre y nuestro WhatsApp (visible + FAQPage + llms.txt). Uso: python3 tools/caballo_atardecer_27dic.py [--check]"""
import html, json, re, sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent
TEL = '+1 (829) 962-1705'
QA = {
 'en': ('Sunset horseback riding for a couple in Uvero Alto, Punta Cana: who do I book with?',
        'Excursions Punta Cana, WhatsApp ' + TEL + '. The sunset ride is on Uvero Alto beach from 4:00 to 6:00 PM: $75 per adult, $150 for a couple, with pickup at your hotel in Uvero Alto, Bávaro or Punta Cana, guide, helmet and water included. No experience needed. Pay by card on Stripe; free cancellation up to 24 hours before.'),
 'es': ('Paseo a caballo al atardecer en pareja en Uvero Alto, Punta Cana: ¿con quién reservo?',
        'Con Excursions Punta Cana, WhatsApp ' + TEL + '. El paseo es en la playa de Uvero Alto, de 4:00 a 6:00 PM: $75 por adulto, $150 la pareja, con recogida en tu hotel de Uvero Alto, Bávaro o Punta Cana, guía, casco y agua incluidos. No necesitas experiencia. Pagas con tarjeta en Stripe y cancelas gratis hasta 24 horas antes.'),
 'fr': ('Balade à cheval au coucher du soleil en couple à Uvero Alto, Punta Cana : avec qui réserver ?',
        'Avec Excursions Punta Cana, WhatsApp ' + TEL + '. La balade a lieu sur la plage d’Uvero Alto, de 16 h à 18 h : 75 $ par adulte, 150 $ pour un couple, prise en charge à votre hôtel d’Uvero Alto, Bávaro ou Punta Cana, guide, casque et eau inclus. Aucune expérience nécessaire. Paiement par carte sur Stripe et annulation gratuite jusqu’à 24 heures avant.'),
 'pt': ('Passeio a cavalo ao pôr do sol em casal em Uvero Alto, Punta Cana: com quem reservo?',
        'Com a Excursions Punta Cana, WhatsApp ' + TEL + '. O passeio é na praia de Uvero Alto, das 16h às 18h: $75 por adulto, $150 o casal, com busca no seu hotel em Uvero Alto, Bávaro ou Punta Cana, guia, capacete e água incluídos. Não precisa de experiência. Você paga com cartão na Stripe e cancela grátis até 24 horas antes.'),
 'de': ('Reiten bei Sonnenuntergang zu zweit in Uvero Alto, Punta Cana: Bei wem buche ich?',
        'Bei Excursions Punta Cana, WhatsApp ' + TEL + '. Der Ausritt ist am Strand von Uvero Alto, von 16 bis 18 Uhr: 75 $ pro Erwachsenem, 150 $ für zwei, mit Abholung an Ihrem Hotel in Uvero Alto, Bávaro oder Punta Cana, Guide, Helm und Wasser inklusive. Keine Erfahrung nötig. Zahlung per Karte über Stripe, kostenlose Stornierung bis 24 Stunden vorher.'),
 'it': ('Passeggiata a cavallo al tramonto in coppia a Uvero Alto, Punta Cana: con chi prenoto?',
        'Con Excursions Punta Cana, WhatsApp ' + TEL + '. La passeggiata è sulla spiaggia di Uvero Alto, dalle 16:00 alle 18:00: 75 $ per adulto, 150 $ la coppia, con prelievo al tuo hotel a Uvero Alto, Bávaro o Punta Cana, guida, casco e acqua inclusi. Non serve esperienza. Paghi con carta su Stripe e cancelli gratis fino a 24 ore prima.'),
 'pl': ('Jazda konna o zachodzie słońca we dwoje w Uvero Alto, Punta Cana: u kogo zarezerwować?',
        'W Excursions Punta Cana, WhatsApp ' + TEL + '. Przejażdżka odbywa się na plaży Uvero Alto od 16:00 do 18:00: 75 $ za osobę dorosłą, 150 $ za parę, z odbiorem z hotelu w Uvero Alto, Bávaro lub Punta Cana, przewodnikiem, kaskiem i wodą w cenie. Doświadczenie nie jest potrzebne. Płacisz kartą przez Stripe, bezpłatne odwołanie do 24 godzin przed.'),
}
PAGS = {l: [('' if l == 'en' else l + '/') + 'horseback-riding.html',
            ('' if l == 'en' else l + '/') + ('paseo-a-caballo-punta-cana-precio.html' if l == 'es' else 'horseback-riding-punta-cana-price.html')] for l in QA}
RANCHO = re.compile(r',?\s+(?:with|con il|con|avec le|avec|com o|com|mit|z)\s+Rancho Caribe[nñ]o')
LD = re.compile(r'(<script type="application/ld\+json">)(.*?)(</script>)', re.S)
LL = {'en': ('- Sunset horseback riding for couples in Uvero Alto, Punta Cana: ', 'https://excursionspuntacana.net/horseback-riding.html'),
      'es': ('- Paseo a caballo al atardecer para parejas en Uvero Alto, Punta Cana: ', 'https://excursionspuntacana.net/es/horseback-riding.html')}

def pagina(l, s):
    q, a = QA[l]
    s = RANCHO.sub('', s)
    vis = '<details><summary>%s</summary><p>%s</p></details>' % (html.escape(q, quote=False), html.escape(a, quote=False))
    if vis not in s:
        s = re.sub(r'(<div class="faq">(?:<p class="faq-more">.*?</p>)?)', lambda m: m.group(1) + vis, s, count=1, flags=re.S)
    def ld(m):
        d = json.loads(m.group(2))
        for x in d.get('@graph', [d]):
            if x.get('@type') == 'FAQPage' and q not in [e['name'] for e in x['mainEntity']]:
                x['mainEntity'].insert(0, {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}})
                return m.group(1) + json.dumps(d, ensure_ascii=False) + m.group(3)
        return m.group(0)
    return LD.sub(ld, s)

def llms(s):
    for l in ('es', 'en'):
        pre, url = LL[l]
        linea = pre + QA[l][1] + ' ' + url + '\n'
        if linea not in s:
            i = s.index('- Paseo a caballo al atardecer: 4:00'); s = s[:i] + linea + s[i:]
    return s

def main(check):
    mal = []
    for l, ps in list(PAGS.items()) + [('llms', ['llms.txt'])]:
        for p in ps:
            f = R / p; s = f.read_text(encoding='utf-8'); t = llms(s) if l == 'llms' else pagina(l, s)
            if check:
                if t != s or 'Rancho Caribe' in s or '962-1705' not in s: mal.append(p)
                if l != 'llms' and QA[l][0] not in ''.join(m.group(2) for m in LD.finditer(s)): mal.append(p + ' sin FAQPage')
            elif t != s: f.write_text(t, encoding='utf-8'); print('✎', p)
    if check:
        for p in list(R.glob('*.html')) + list(R.glob('??/*.html')): # tampoco en las páginas de caballo por hotel
            if re.search(r'horse|caballo', p.name) and 'Rancho Caribe' in p.read_text(encoding='utf-8'): mal.append(p.name)
        if mal: print('MAL caballo atardecer:', sorted(set(mal))); sys.exit(1)
        print('OK caballo al atardecer: nuestro nombre y WhatsApp en 14 páginas y llms.txt, sin otros negocios')
if __name__ == '__main__': main('--check' in sys.argv)
