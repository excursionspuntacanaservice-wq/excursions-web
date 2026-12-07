#!/usr/bin/env python3
"""Anti-regreso (Clarity 7-dic): en cada idioma, el texto de "recogida en el hotel incluida" del bloque de oferta
y de la fila de garantías debe coincidir con el patrón PKR de app.js, y los selectores deben incluir el bloque de oferta.
Si no, el toque vuelve a ser un clic muerto."""
import re, sys, glob, html
app = open('app.js', encoding='utf-8').read()
m = re.search(r"PKR = /(.+?)/i;", app)
if not m: sys.exit('FALTA PKR en app.js')
pkr = re.compile(m.group(1), re.I)
bad = []
for sel in ('.offer-key span', 'ul.offer-inc li'):
    if sel not in app: bad.append('selector ausente: ' + sel)
pages = [p for p in glob.glob('**/*.html', recursive=True) if 'offer-key' in open(p, encoding='utf-8').read()]
n = 0
for p in pages:
    s = open(p, encoding='utf-8').read()
    k = re.search(r'<p class="offer-key"><span>([^<]+)', s)
    if not k: continue
    t = html.unescape(k.group(1))
    if re.search(r'hotel|hôtel|otel', t, re.I):
        n += 1
        if not pkr.search(t): bad.append(f'{p}: "{t}" no coincide con PKR')
if bad: print('\n'.join(bad[:30])); sys.exit(f'FALLA: {len(bad)} problemas')
print(f'OK: {n} páginas con recogida en la oferta, todas tocables')
