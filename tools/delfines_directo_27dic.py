#!/usr/bin/env python3
"""27-dic-2026 (Carlos, 9:06 AM RD): los delfines se venden directo desde mañana, como los demás tours (corte 10 PM); no se consulta antes.

Antes la web solo dejaba pagar a más de 4 días (EN/ES) y en FR/PT/DE/IT/PL no dejaba pagar. Ahora las 7 páginas cobran en línea
(mismo formulario que el Party Boat de cada idioma, $120 por persona) y dicen lo que pasa después: la hora exacta y la recogida se
confirman tras el pago; si el parque no tiene lugar, otra fecha o reembolso total. Nunca se dice que el cupo ya está confirmado.
Cobro: Make 7608600 (v12). app.js no manda la hora de la tabla (Make guarda POR CONFIRMAR).
Uso: python3 tools/delfines_directo_27dic.py [--check]"""
import pathlib, re, sys
R = pathlib.Path(__file__).resolve().parent.parent
LANGS = ('en', 'es', 'fr', 'pt', 'de', 'it', 'pl')
# kids = línea bajo el precio · trust = bajo el botón · note = nota del formulario · chat = botón de WhatsApp del formulario
T = {
 'en': dict(u='per person · Funtastic + Explorer', ppl='People', kids='Explorer program included (normally $155) · minimum height 1 m',
   trust='Pay online, even for tomorrow (until 10 PM). We confirm your exact time and pickup after you pay',
   note='After you pay, we confirm your exact time and pickup. If the park has no space that day, you choose another date or get a full refund.', chat='Ask on WhatsApp'),
 'es': dict(u='por persona · Funtastic + Explorer', ppl='Personas', kids='Programa Explorer incluido (normalmente $155) · estatura mínima 1 m',
   trust='Paga en línea, también para mañana (hasta las 10 PM). La hora exacta y la recogida te las confirmamos después del pago',
   note='Después del pago te confirmamos la hora exacta y la recogida. Si el parque no tiene lugar ese día, eliges otra fecha o te devolvemos todo.', chat='Pregunta por WhatsApp'),
 'fr': dict(u='par personne · Funtastic + Explorer', ppl='Personnes', kids='Programme Explorer inclus (normalement $155) · taille minimum 1 m',
   trust='Payez en ligne, même pour demain (jusqu’à 22 h). Nous confirmons l’heure exacte et la prise en charge après le paiement',
   note='Après le paiement, nous vous confirmons l’heure exacte et la prise en charge. Si le parc n’a pas de place ce jour-là, vous choisissez une autre date ou nous vous remboursons tout.'),
 'pt': dict(u='por pessoa · Funtastic + Explorer', ppl='Pessoas', kids='Programa Explorer incluído (normalmente $155) · altura mínima 1 m',
   trust='Pague online, até para amanhã (até as 22h). Confirmamos o horário exato e a busca depois do pagamento',
   note='Depois do pagamento, confirmamos o horário exato e a busca. Se o parque não tiver vaga nesse dia, você escolhe outra data ou devolvemos tudo.'),
 'de': dict(u='pro Person · Funtastic + Explorer', ppl='Personen', kids='Explorer-Programm inklusive (normalerweise $155) · Mindestgröße 1 m',
   trust='Online bezahlen, auch für morgen (bis 22 Uhr). Genaue Uhrzeit und Abholung bestätigen wir nach der Zahlung',
   note='Nach der Zahlung bestätigen wir Ihnen die genaue Uhrzeit und die Abholung. Hat der Park an diesem Tag keinen Platz, wählen Sie ein anderes Datum oder erhalten alles zurück.'),
 'it': dict(u='a persona · Funtastic + Explorer', ppl='Persone', kids='Programma Explorer incluso (normalmente $155) · altezza minima 1 m',
   trust='Paga online, anche per domani (fino alle 22). Confermiamo l’orario esatto e il prelievo dopo il pagamento',
   note='Dopo il pagamento ti confermiamo l’orario esatto e il prelievo. Se il parco non ha posto quel giorno, scegli un’altra data o ti rimborsiamo tutto.'),
 'pl': dict(u='za osobę · Funtastic + Explorer', ppl='Osoby', kids='Program Explorer w cenie (normalnie $155) · minimalny wzrost 1 m',
   trust='Zapłać online, także na jutro (do 22:00). Dokładną godzinę i odbiór potwierdzamy po płatności',
   note='Po płatności potwierdzamy dokładną godzinę i odbiór. Jeśli park nie ma miejsca tego dnia, wybierasz inny termin albo zwracamy całą kwotę.'),
}
TXT = [  # preguntas (texto y schema) y llms.txt
 ('For dates more than 4 days away you book and pay online; for sooner dates, write us on WhatsApp and we check availability first.',
  'You book and pay online, even for tomorrow (until 10 PM the night before). After you pay, we confirm your exact time and pickup; if the park has no space that day, you choose another date or get a full refund.'),
 ('Para fechas a más de 4 días reservas y pagas en línea; para fechas más cercanas, escríbenos por WhatsApp y confirmamos la disponibilidad antes.',
  'Reservas y pagas en línea, también para mañana (hasta las 10 PM de la noche anterior). Después del pago te confirmamos la hora exacta y la recogida; si el parque no tiene lugar ese día, eliges otra fecha o te devolvemos todo.'),
 ('Online payment for dates more than 4 days away; sooner dates on WhatsApp.',
  'Online payment for any date from tomorrow, until 10:00 PM the night before; exact time and pickup are confirmed after payment, and if the park has no space that day the guest picks another date or gets a full refund.'),
 ('horseback, buggy and ATV until 10:00 PM the night before.', 'horseback, buggy, ATV and swim with dolphins until 10:00 PM the night before.'),
 ('caballo, buggy y ATV, hasta las 10:00 PM de la noche anterior.', 'caballo, buggy, ATV y nado con delfines, hasta las 10:00 PM de la noche anterior.'),
 ('private boats, groups, Coco Bongo and dolphins within 4 days.', 'private boats, groups and Coco Bongo.'),
 ('barco privado, grupos, Coco Bongo y delfines con 4 días o menos.', 'barco privado, grupos y Coco Bongo.'),
]
CONF = [  # "confirmación al instante" es del pago: en delfines la hora y el lugar se confirman después
 ('Stripe checkout and instant confirmation', 'Stripe checkout, receipt at once'), ('Stripe y confirmación al instante', 'Stripe, recibo al instante'),
 ('Paiement Stripe et confirmation immédiate', 'Paiement Stripe, reçu immédiat'), ('Checkout da Stripe e confirmação na hora', 'Checkout da Stripe, recibo na hora'),
 ('Stripe-Checkout und sofortige Bestätigung', 'Stripe-Checkout, Beleg sofort'), ('Checkout Stripe e conferma immediata', 'Checkout Stripe, ricevuta immediata'),
 ('Płatność Stripe i natychmiastowe potwierdzenie', 'Płatność Stripe, rachunek od razu')]
VIEJO = re.compile(r'data-min-days|data-min="5"|dates more than 4 days|fechas a más de 4 días|dolphins within 4 days|delfines con 4 días|Sooner date\?|¿Fecha más cercana\?')
FORM = re.compile(r'<form class="bk(?: bk-sticky)?" id="(bk-side|bk-m)".*?</form>', re.S)

def path(l, n): return R / ('' if l == 'en' else l) / n

def visto(f, t):
    """lo común a los dos caminos: precio, nota y personas"""
    f = re.sub(r'<div class="bk-top">.*?</p></div>(?=<div class="fld dp">)', lambda m: '<div class="bk-top"><div class="bk-price"><b>$120</b><span>' + t['u'] + '</span></div>\n<p class="bk-kids">' + t['kids'] + '</p></div>', f, count=1, flags=re.S)
    f = re.sub(r'(id="l-adults">)[^<]*', lambda m: m.group(1) + t['ppl'], f, count=1)
    return f if t['note'] in f else f.replace('<ul class="bk-notes">', '<ul class="bk-notes"><li>' + t['note'] + '</li>', 1)

def pagina(l, s):
    t = T[l]
    for a, b in CONF: s = s.replace(a, b)
    if l in ('en', 'es'):
        s = s.replace(' data-min-days="5"', '')
        s = re.sub(r'Sooner date\? Ask on WhatsApp|¿Fecha más cercana\? Pregunta por WhatsApp', t['chat'], s)
        s = FORM.sub(lambda m: visto(m.group(0), t), s)
    elif 'data-mode="chat"' in s:
        tl = re.search(r'data-tour-l="([^"]*)"', s).group(1)
        pb = {m.group(1): m.group(0) for m in FORM.finditer(path(l, 'party-boat.html').read_text(encoding='utf-8'))}
        def f(m):
            x = pb[m.group(1)]
            x = re.sub(r'data-tour="Party Boat" data-tour-l="[^"]*" data-slug="party-boat" data-adult="65" data-child="65"',
                       lambda _: f'data-tour="Dolphin Explorer" data-tour-l="{tl}" data-slug="dolphin-explorer" data-adult="120" data-child="120"', x)
            assert 'dolphin-explorer' in x and 'party' not in x.lower(), (l, m.group(1))
            return visto(x, t)
        s = FORM.sub(f, s)
    return re.sub(r'<p class="v2-trust">[^<]*</p>', lambda m: '<p class="v2-trust">' + t['trust'] + '</p>', s, count=1)

def cambia(p, s):
    n = p.relative_to(R).as_posix()
    if n.endswith('dolphin-explorer.html'): s = pagina(n.split('/')[0] if '/' in n else 'en', s)
    if n.endswith('index.html'): s = s.replace('data-href="dolphin-explorer.html#bk-side" data-min="5"', 'data-href="dolphin-explorer.html#bk-side"')
    for a, b in TXT: s = s.replace(a, b)
    return s

def main(check):
    bad = []; todo = [R / 'llms.txt'] + sorted(p for l in LANGS for p in path(l, '.').glob('*.html'))
    for p in todo:
        s = p.read_text(encoding='utf-8'); t = cambia(p, s); n = p.relative_to(R).as_posix()
        if check:
            if t != s or VIEJO.search(s): bad.append(n)
        elif t != s: p.write_text(t, encoding='utf-8'); print('✎', n)
    if check:
        for l in LANGS:
            s = path(l, 'dolphin-explorer.html').read_text(encoding='utf-8')
            if s.count('data-mode="pay"') != 2 or s.count(T[l]['note']) < 2 or 'data-mode="chat"' in s: bad.append(l + ': los 2 formularios de delfines deben cobrar y decir que la hora se confirma tras el pago')
        if bad: print('MAL delfines directo:', bad[:12]); sys.exit(1)
        print('OK delfines: se pagan desde mañana en 7 idiomas, hora y recogida tras el pago')
if __name__ == '__main__': main('--check' in sys.argv)
