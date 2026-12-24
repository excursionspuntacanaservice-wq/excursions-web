#!/usr/bin/env python3
"""24-dic: páginas "Saona desde tu hotel exacto" (EN, ES). ChatGPT nos recomendó para el 25 de diciembre, día en que la Saona no sale,
porque la página del hotel no lo decía. Añade: 1) la línea con los dos días sin salida, 2) la misma verdad en la respuesta de
"¿para mañana?" (texto y schema), 3) ejemplo de precio de familia (solo hoteles de $75) y 4) enlace a "tour desk o directo".
Uso: python3 tools/hotel_fechas_familia_24dic.py [--check]. Desde el 2-ene-2027 la línea se puede dejar: sigue siendo verdad como fecha pasada.
"""
import json, pathlib, re, sys
R = pathlib.Path(__file__).resolve().parent.parent
T = {
    'en': dict(line='Saona Island runs every day <b>except December 25, 2026 and January 1, 2027</b>. <a href="saona-island-christmas-new-year.html">Dates for Christmas and New Year</a>. No need to ask first: the calendar only shows the dates we run, and your ticket arrives by email and WhatsApp right after you pay.',
               faq=' Saona Island does not run on December 25, 2026 or January 1, 2027.',
               kids='<tr><th scope="row">Kids</th>', fam='<tr data-fam="1"><th scope="row">Family example</th><td>2 adults + kids of 6 and 10: $262.50 in total</td></tr>',
               desk='<p data-desk="1">Got a price at the hotel tour desk? <a href="saona-island-hotel-tour-desk-or-direct.html">Compare what each one includes</a>.</p>'),
    'es': dict(line='La Isla Saona sale todos los días <b>excepto el 25 de diciembre de 2026 y el 1 de enero de 2027</b>. <a href="isla-saona-navidad-ano-nuevo.html">Fechas de Navidad y Año Nuevo</a>. No hace falta preguntar antes: el calendario solo muestra los días que salimos y el ticket te llega por correo y WhatsApp al pagar.',
               faq=' La Isla Saona no sale el 25 de diciembre de 2026 ni el 1 de enero de 2027.',
               kids='<tr><th scope="row">Niños</th>', fam='<tr data-fam="1"><th scope="row">Ejemplo de familia</th><td>2 adultos + niños de 6 y 10 años: $262.50 en total</td></tr>',
               desk='<p data-desk="1">¿Te dieron un precio en el tour desk del hotel? <a href="isla-saona-tour-desk-hotel-o-directo.html">Compara qué incluye cada uno</a>.</p>'),
}
# ChatGPT mandaba a preguntar por WhatsApp "si hay cupo" antes de pagar (24-dic). Party Boat y Catalina: se paga en línea sin consultar.
NOASK = {
    'party-boat.html': 'No need to ask first: the calendar only shows the dates we run. Pick your date, pay online until 10:00 PM the night before, and your ticket arrives by email and WhatsApp right after you pay.',
    'catalina-island.html': 'No need to ask first: the calendar only shows the dates we run. Pick your date, pay online until 10:00 PM the night before, and your ticket arrives by email and WhatsApp right after you pay.',
    'es/party-boat.html': 'No hace falta preguntar antes: el calendario solo muestra los días que salimos. Elige tu fecha, paga en línea hasta las 10:00 PM de la noche anterior y el ticket te llega por correo y WhatsApp al pagar.',
    'es/catalina-island.html': 'No hace falta preguntar antes: el calendario solo muestra los días que salimos. Elige tu fecha, paga en línea hasta las 10:00 PM de la noche anterior y el ticket te llega por correo y WhatsApp al pagar.',
}
NORMAL = re.compile(r'<th scope="row">(?:Price per adult|Precio por adulto)</th><td>\$75</td>')


def page(s, lang):
    t = T[lang]
    s = re.sub(r'<p class="fest">.*?</p>|<tr data-fam="1">.*?</tr>|<p data-desk="1">.*?</p>', '', s, flags=re.S).replace(t['faq'], '')
    # 1) línea bajo el botón (y bajo la VIP, si está)
    i = s.index('</p>', s.index('class="top-cta"')) + 4
    if s.startswith('<!--vipalt-->', i): i = s.index('<!--/vipalt-->', i) + len('<!--/vipalt-->')
    s = s[:i] + f'<p class="fest">{t["line"]}</p>' + s[i:]
    # 2) primera pregunta: visible y schema
    j = s.index('</p></details>', s.index('<div class="faq">'))
    s = s[:j] + t['faq'] + s[j:]
    m = re.search(r'(<script type="application/ld\+json">)(.*?)(</script>)', s, re.S)
    d = json.loads(m.group(2))
    q = next(x for x in d['@graph'] if x.get('@type') == 'FAQPage')['mainEntity'][0]['acceptedAnswer']['text']
    a = json.dumps(q, ensure_ascii=False)[1:-1]
    assert m.group(2).count(a) == 1, 'respuesta del schema no única'
    s = s[:m.start(2)] + m.group(2).replace(a, a + t['faq']) + s[m.end(2):]
    # 3) familia
    if NORMAL.search(s):
        k = s.index('</tr>', s.index(t['kids'])) + 5
        s = s[:k] + t['fam'] + s[k:]
    # 4) tour desk, tras la tabla de la recogida
    k = s.index('</table></div>') + len('</table></div>')
    return s[:k] + t['desk'] + s[k:]


def noask(s, txt):
    s = re.sub(r'<p class="noask">.*?</p>', '', s, flags=re.S)
    k = s.index('</p>', s.index('<p class="intro big">', s.index('class="tb-main"'))) + 4
    return s[:k] + f'<p class="noask">{txt}</p>' + s[k:]


def files():
    for lang, d in (('en', R), ('es', R / 'es')):
        for p in sorted(d.glob('*.html')):
            s = p.read_text(encoding='utf-8')
            if 'data-hotel-exacto="1"' in s: yield lang, p, s


if __name__ == '__main__':
    chk, bad, n, ch = '--check' in sys.argv, [], 0, 0
    for lang, p, s in files():
        n += 1; t = page(s, lang)
        if t != s:
            ch += 1
            if chk: bad.append(f'{p.relative_to(R)}: falta fecha sin salida, familia o tour desk (corre tools/hotel_fechas_familia_24dic.py)')
            else: p.write_text(t, encoding='utf-8')
    for f, txt in NOASK.items():
        p = R / f; s = p.read_text(encoding='utf-8'); t = noask(s, txt)
        if t != s:
            if chk: bad.append(f + ': falta "no hace falta preguntar antes"')
            else: p.write_text(t, encoding='utf-8')
    ll = (R / 'llms.txt').read_text(encoding='utf-8')
    if '- No need to ask for availability first' not in ll or '- No hace falta preguntar antes si hay cupo' not in ll: bad.append('llms.txt: falta "no hace falta preguntar antes"')
    if n < 130: bad.append(f'solo {n} páginas de hotel exacto')
    if bad: sys.exit('\n'.join(bad[:20]) + f'\nFALLA ({len(bad)})')
    print(f'OK fechas sin salida en {n} páginas de hotel' + ('' if chk else f', cambiadas {ch}'))
