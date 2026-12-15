#!/usr/bin/env python3
"""15-dic: respuesta exacta "¿Puedo reservar Isla Saona para mañana desde <hotel>?" en las 20 páginas
de hotel de Saona (EN saona-island-from-*.html y ES es/isla-saona-desde-*.html).

Por qué: la venta de Julie (15-dic) vino de ChatGPT a Saona "para mañana" desde su hotel. ChatGPT lee
HTML estático: la pregunta exacta va visible (párrafo .tmrw tras la intro), primera en el FAQ y primera
en el schema FAQPage. Hora y precio salen de la propia página (tabla "Approx. pickup"/"Recogida aproximada"
y "Price per adult"/"Precio por adulto"), así Cap Cana sigue en $85.
Idempotente: si la página ya tiene class="tmrw" no la toca.
"""
import glob, html, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

T = {
    'en': {
        'glob': 'saona-island-from-*.html',
        'h1': r'<h1>Saona Island from (.+?): pickup time and price</h1>',
        'time': r'Approx\. pickup</th><td>([^<]+)</td>',
        'price': r'Price per adult</th><td>(\$\d+)',
        'q': 'Can I book Saona Island for tomorrow from {h}?',
        'a': ('Yes. There is always space: you can book and pay online until 4:00 AM Punta Cana time on the day '
              'of the tour. Pickup at {h} is around {t}, {p} per adult, free cancellation up to 24 hours before, '
              'and your ticket arrives by email and WhatsApp right after you pay.'),
        'vis': '<b>Going tomorrow?</b> ',
    },
    'es': {
        'glob': 'es/isla-saona-desde-*.html',
        'h1': r'<h1>Isla Saona desde (.+?): (?:hora de )?recogida y precio</h1>',
        'time': r'Recogida aproximada</th><td>([^<]+)</td>',
        'price': r'Precio por adulto</th><td>(\$\d+)',
        'q': '¿Puedo reservar Isla Saona para mañana desde {h}?',
        'a': ('Sí. Siempre hay cupo: puedes reservar y pagar en línea hasta las 4:00 AM (hora de Punta Cana) del '
              'mismo día del tour. La recogida en {h} es hacia las {t}, {p} por adulto, cancelación gratis hasta '
              '24 horas antes, y tu ticket llega por correo y WhatsApp en cuanto pagas.'),
        'vis': '<b>¿Vas mañana?</b> ',
    },
}


def files(lang):
    out = []
    for f in sorted(glob.glob(os.path.join(ROOT, T[lang]['glob']))):
        t = open(f, encoding='utf-8').read()
        if re.search(T[lang]['h1'], t):  # solo páginas de hotel (no países ni cruceros)
            out.append(f)
    return out


def apply(f, lang):
    c = T[lang]
    t = open(f, encoding='utf-8').read()
    if 'class="tmrw"' in t:
        return False
    h = html.unescape(re.search(c['h1'], t).group(1))
    tm = re.search(c['time'], t).group(1).strip()
    p = re.search(c['price'], t).group(1)
    q = c['q'].format(h=h)
    a = c['a'].format(h=h, t=tm, p=p)
    # 1) schema: primera pregunta del FAQPage
    anchor = '"FAQPage", "inLanguage": "%s", "mainEntity": [' % lang
    assert t.count(anchor) == 1, (f, 'schema')
    js = json.dumps({"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}, ensure_ascii=False)
    t = t.replace(anchor, anchor + js + ', ', 1)
    # 2) FAQ visible: primera pregunta
    fa = '<div class="faq">'
    assert t.count(fa) == 1, (f, 'faq')
    t = t.replace(fa, fa + '<details><summary>%s</summary><p>%s</p></details>' % (html.escape(q, False), html.escape(a, False)), 1)
    # 3) párrafo visible tras la intro (antes del botón principal)
    cta = '<p class="top-cta">'
    assert t.count(cta) == 1, (f, 'cta')
    t = t.replace(cta, '<p class="tmrw">%s%s</p>' % (c['vis'], html.escape(a, False)) + cta, 1)
    open(f, 'w', encoding='utf-8').write(t)
    return True


if __name__ == '__main__':
    n = 0
    for lang in T:
        fs = files(lang)
        print(lang, len(fs), 'páginas')
        for f in fs:
            n += apply(f, lang)
    print('cambiadas', n)
    sys.exit(0)
