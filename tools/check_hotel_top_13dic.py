#!/usr/bin/env python3
"""Anti-regreso 13-dic: páginas de hotel con tabla de tours arriba + botón Reservar; páginas de cadena nombran hoteles."""
import sys, glob
a = open('app.js', encoding='utf-8').read()
bad = []
if "intro.parentNode.insertBefore(h2, intro)" not in a or "hp_top_shown" not in a: bad.append('app.js hp-top')
for c in ['riu', 'iberostar', 'palladium', 'majestic', 'barcelo']:
    for f in glob.glob(f'saona-island-from-{c}.html') + glob.glob(f'*/saona-island-from-{c}.html') + glob.glob(f'es/isla-saona-desde-{c}.html'):
        if 'bp-complex' not in open(f, encoding='utf-8').read(): bad.append(f)
if bad: print('FALLA', bad); sys.exit(1)
print('OK hotel-top y cadenas')
