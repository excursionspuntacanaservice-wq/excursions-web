#!/usr/bin/env python3
"""Anti-regreso (Carlos 10-dic-2026): Isla Saona siempre tiene cupo y se reserva hasta las 4:00 AM RD del mismo día.
- app.js: firstDay/lateCut/tomorrow reciben el tour; Saona (no VIP) usa SAONA_H = 4 y nunca el corte de las 10 PM.
- Ninguna página de Saona (no VIP) vuelve a decir que se reserva hasta las 10 PM del día anterior."""
import re, sys, glob, os
os.chdir(os.path.join(os.path.dirname(__file__), '..'))
bad = []
js = open('app.js', encoding='utf8').read()
for need in ['var SAONA_H = 4;', "function isSaona(t)", "isSaona(t) ? (h < SAONA_H ? 0 : 1)", "function lateCut(t) { return !isSaona(t)",
             'tomorrow(tourOf(form))', 'tomorrow(tourOf(fm))', 'firstDay(tn)', 'lateCut(tn)', "if (!x) x = document.querySelector('form.bk[data-tour]');"]:
    if need not in js: bad.append('app.js sin: ' + need)
if re.search(r'tomorrow\(\)\)', js.split('function tomorrow')[1].split('\n', 1)[1].replace('o.d < tomorrow()', '')):
    bad.append('app.js: validación de fecha sin tour (tomorrow())')
pat = re.compile(r'(antes de las 10(:00)? PM|before 10(:00)? PM|until 10:00 PM|hasta las 10:00 PM|jusqu’à 22 h|bis 22:00 Uhr|fino alle 22:00|até as 22h|do 22:00)')
for f in glob.glob('**/*.html', recursive=True):
    n = os.path.basename(f)
    if 'saona' not in n or 'vip' in n: continue
    s = open(f, encoding='utf8').read()
    m = pat.search(s)
    if m: bad.append(f'{f}: "{m.group(0)}" (Saona se reserva hasta las 4 AM del mismo día)')
if bad:
    print('\n'.join(bad[:40])); sys.exit(1)
print('OK Saona 4 AM')
