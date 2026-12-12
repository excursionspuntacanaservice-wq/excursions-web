#!/usr/bin/env python3
"""Anti-regreso 12-dic: la sección de reseñas (#reviews) debe enlazar a la ficha REAL de Google.
Clarity 11-dic: visitante de ChatGPT aterrizó en saona-island.html#reviews y tocó 46 veces
(6 clics de rabia) sin poder abrir las reseñas. Cada página con .rev-top debe tener
el bloque 5.0 como enlace y un enlace "ver todas las reseñas" a la ficha de Google."""
import glob, sys
PID = 'query_place_id=ChIJP2tF-Q2TqI4ReE00kqLMYPU'
bad = []; n = 0
for f in sorted(glob.glob('*.html') + glob.glob('*/*.html')):
    s = open(f, encoding='utf-8').read()
    if 'rev-top' not in s: continue
    n += 1
    if '<p class="rev-top">' in s: bad.append(f + ': rev-top sin enlace'); continue
    a = s.find('<a class="rev-top"')
    if a < 0 or PID not in s[a:a+400]: bad.append(f + ': rev-top sin ficha Google'); continue
    m = s.find('class="rev-more"', a)
    if m < 0 or PID not in s[m:m+400] or s.find('</section>', a) < m: bad.append(f + ': falta rev-more')
if bad: print('\n'.join(bad)); sys.exit(1)
if n < 40: print('solo', n, 'páginas con reseñas'); sys.exit(1)
print('OK', n, 'páginas con reseñas enlazadas a Google')
