#!/usr/bin/env python3
"""27-dic (Carlos): barco privado desde Cap Cana = $850 en total con recogida, o $650 si llegan por su cuenta al punto de salida.
La página prometía recogida en Cap Cana dentro de los $650. Uso: python3 tools/barco_capcana_27dic.py [--check]"""
import html, json, re, sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent
ZONAS = 'Punta Cana, Bávaro, Cap Cana, Uvero Alto'
T = { # corta (junto al precio), fila de la tabla, pregunta, respuesta
 'en': ('From Cap Cana: $850 total with pickup, or $650 if you come to the boat on your own.', 'Up to 10 people from Cap Cana, with pickup',
        'How much is the private boat from Cap Cana?', '$850 in total for up to 10 people with pickup at your hotel or marina in Cap Cana. If you come to the departure point on your own, it is $650. It is the same 3-hour private boat.'),
 'es': ('Desde Cap Cana: $850 en total con recogida, o $650 si llegan por su cuenta al barco.', 'Hasta 10 personas desde Cap Cana, con recogida',
        '¿Cuánto cuesta el barco privado desde Cap Cana?', '$850 en total hasta 10 personas, con recogida en tu hotel o marina de Cap Cana. Si llegan por su cuenta al punto de salida, son $650. Es el mismo barco privado de 3 horas.'),
 'fr': ('Depuis Cap Cana : $850 au total avec prise en charge, ou $650 si vous venez au bateau par vos propres moyens.', 'Jusqu’à 10 personnes depuis Cap Cana, avec prise en charge',
        'Combien coûte le bateau privé depuis Cap Cana ?', '$850 au total jusqu’à 10 personnes, avec prise en charge à votre hôtel ou marina de Cap Cana. Si vous venez au point de départ par vos propres moyens, c’est $650. C’est le même bateau privé de 3 heures.'),
 'pt': ('Saindo de Cap Cana: $850 no total com busca, ou $650 se vocês forem até o barco por conta própria.', 'Até 10 pessoas de Cap Cana, com busca',
        'Quanto custa o barco privativo saindo de Cap Cana?', '$850 no total para até 10 pessoas, com busca no seu hotel ou marina em Cap Cana. Se vocês forem por conta própria até o ponto de saída, são $650. É o mesmo barco privativo de 3 horas.'),
 'de': ('Ab Cap Cana: $850 insgesamt mit Abholung oder $650, wenn Sie selbst zum Boot kommen.', 'Bis zu 10 Personen ab Cap Cana, mit Abholung',
        'Was kostet das Privatboot ab Cap Cana?', '$850 insgesamt für bis zu 10 Personen, mit Abholung an Ihrem Hotel oder der Marina in Cap Cana. Wenn Sie selbst zum Abfahrtsort kommen, sind es $650. Es ist dasselbe Privatboot für 3 Stunden.'),
 'it': ('Da Cap Cana: $850 in totale con prelievo, oppure $650 se raggiungete la barca per conto vostro.', 'Fino a 10 persone da Cap Cana, con prelievo',
        'Quanto costa la barca privata da Cap Cana?', '$850 in totale fino a 10 persone, con prelievo nel tuo hotel o marina di Cap Cana. Se raggiungete il punto di partenza per conto vostro, sono $650. È la stessa barca privata di 3 ore.'),
 'pl': ('Z Cap Cana: $850 łącznie z odbiorem albo $650, jeśli sami dojedziecie do łodzi.', 'Do 10 osób z Cap Cana, z odbiorem',
        'Ile kosztuje prywatna łódź z Cap Cana?', '$850 łącznie do 10 osób, z odbiorem z hotelu lub mariny w Cap Cana. Jeśli sami dojedziecie do miejsca wypłynięcia, cena to $650. To ta sama prywatna łódź na 3 godziny.'),
}
LD = re.compile(r'(<script type="application/ld\+json">)(.*?)(</script>)', re.S)
LL = '- Desde Cap Cana: 850 USD en total hasta 10 personas con recogida, o 650 USD si llegan por su cuenta al punto de salida. / From Cap Cana: $850 total for up to 10 people with pickup, or $650 if you come to the departure point on your own.\n'
LT = {'es/precios-excursiones-punta-cana.html': ('Desde Cap Cana y Uvero Alto, Saona,', 'Barco privado desde Cap Cana: $850 con recogida. '),
      'punta-cana-excursion-prices.html': ('From Cap Cana and Uvero Alto, Saona,', 'Private boat from Cap Cana: $850 with pickup. ')}

def ruta(l, precio):
    n = ('barco-privado-punta-cana-precio.html' if l == 'es' else 'private-boat-punta-cana-price.html') if precio else 'private-boat.html'
    return ('' if l == 'en' else l + '/') + n

def faq(s, q, a):
    vis = '<details><summary>%s</summary><p>%s</p></details>' % (html.escape(q, quote=False), html.escape(a, quote=False))
    if vis not in s: s = re.sub(r'(<div class="faq">(?:<p class="faq-more">.*?</p>)?)', lambda m: m.group(1) + vis, s, count=1, flags=re.S)
    def ld(m):
        d = json.loads(m.group(2))
        for x in d.get('@graph', [d]):
            if x.get('@type') == 'FAQPage' and q not in [e['name'] for e in x['mainEntity']]:
                x['mainEntity'].insert(0, {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}})
                return m.group(1) + json.dumps(d, ensure_ascii=False) + m.group(3)
        return m.group(0)
    return LD.sub(ld, s)

def cambia(l, precio, s):
    corta, fila, q, a = T[l]
    if precio:
        if fila not in s:
            s = re.sub(r'(<p class="intro big">.*?)(</p>)', lambda m: m.group(1) + ' <b>' + corta + '</b>' + m.group(2), s, count=1, flags=re.S)
            s = re.sub(r'(<tbody><tr>.*?</tr>)', lambda m: m.group(1) + '<tr><th scope="row">%s</th><td>$850</td><td>—</td></tr>' % fila, s, count=1, flags=re.S)
    else:
        s = s.replace('<span>' + ZONAS + '</span>', '<span>Punta Cana, Bávaro, Uvero Alto · Cap Cana: $850</span>')
        s = re.sub(r'(<p class="bk-kids">[^<]*)(</p>)', lambda m: m.group(0) if corta in m.group(0) else m.group(1) + '<br><b>' + corta + '</b>' + m.group(2), s) if '<br><b>' + corta not in s else s
        # en el formulario la nota de opciones sustituye a bk-kids: también ahí
        s = re.sub(r'data-opts-note="([^"]*)"', lambda m: m.group(0) if corta in m.group(1) else 'data-opts-note="%s %s"' % (m.group(1), corta), s)
    return faq(s, q, a)

def main(check):
    mal = []
    todo = [(ruta(l, p), (lambda s, l=l, p=p: cambia(l, p, s)), l, p) for l in T for p in (False, True)]
    for f, (ancla, txt) in LT.items(): todo.append((f, (lambda s, a=ancla, t=txt: s if t in s else s.replace(a, t + a, 1)), None, None))
    ANT = '- Incluye: capitán y tripulación, snacks y bebidas nacionales (ron, jugos y refrescos).'
    todo.append(('llms.txt', lambda s: s if LL in s else s.replace(ANT, LL + ANT, 1), None, None))
    for f, fn, l, p in todo:
        s = (R / f).read_text(encoding='utf-8'); t = fn(s)
        if check:
            if t != s or '850' not in s: mal.append(f)
            if l and (s.count(T[l][2]) < 2 or (not p and s.count(T[l][0]) < 3) or T[l][0] not in s or '<span>' + ZONAS + '</span>' in s): mal.append(f + ' incompleta')
        elif t != s: (R / f).write_text(t, encoding='utf-8'); print('✎', f)
    if check:
        if mal: print('MAL barco privado desde Cap Cana:', mal); sys.exit(1)
        print('OK barco privado: desde Cap Cana $850 con recogida o $650 por su cuenta, 7 idiomas')
if __name__ == '__main__': main('--check' in sys.argv)
