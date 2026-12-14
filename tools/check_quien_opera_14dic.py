#!/usr/bin/env python3
"""Anti-regreso 14-dic: FAQ "quién opera" (credenciales verificables) en Saona EN/ES y columna "punto de recogida" + fecha de revisión en las páginas de recogida por hotel."""
import re, sys
bad = []
for f, s in [('saona-island.html', 'Who operates your Saona Island excursion?'), ('es/saona-island.html', '¿Quién opera tu excursión a Isla Saona?')]:
    t = open(f, encoding='utf-8').read()
    if t.count(s) < 2: bad.append(f + ' faq+schema')   # en <summary> y en el JSON-LD FAQPage
    if 'CASTILLO GLOBAL LLC' not in t: bad.append(f + ' llc')
for f, col in [('saona-island-pickup-by-hotel.html', 'Pickup point'), ('es/isla-saona-recogida-por-hotel.html', 'Punto de recogida')]:
    t = open(f, encoding='utf-8').read()
    if '<th scope="col">' + col + '</th>' not in t: bad.append(f + ' col')
    rows = re.findall(r'<tr><th scope="row">.*?</tr>', t)
    if not rows or any(r.count('<td>') != 4 for r in rows): bad.append(f + ' rows')
    if 'December 14, 2026' not in t and '14 de diciembre de 2026' not in t: bad.append(f + ' fecha')
if bad: print('FALLA', bad); sys.exit(1)
print('OK quién opera + punto de recogida')
