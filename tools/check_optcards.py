#!/usr/bin/env python3
"""Anti-regreso (Clarity 2 y 3-dic): ninguna tarjeta de opcion (.opt-card) puede quedar 'muerta'.

app.js hace tocable cada .opt-card si se cumple UNA de estas:
  1. el formulario de reserva tiene una opcion con el mismo nombre (h3 == .opt-n), o
  2. el formulario no tiene opciones y el precio de la tarjeta == data-adult del formulario, o
  3. la pagina tiene un enlace de WhatsApp (wa.me) -> abre WhatsApp con el nombre de la opcion.
Tambien comprueba que app.js conserva los tres caminos.
"""
import glob, os, re, sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
fail = []

js = open(os.path.join(ROOT, 'app.js'), encoding='utf-8').read()
for needle in ("'.opt-cards .opt-card'", "deadtap_optcard'", "deadtap_optcard_wa", "data-adult"):
    if needle not in js:
        fail.append('app.js sin ' + needle)

for path in sorted(glob.glob(os.path.join(ROOT, '**', '*.html'), recursive=True)):
    t = open(path, encoding='utf-8').read()
    if 'class="opt-card"' not in t:
        continue
    rel = os.path.relpath(path, ROOT)
    m = re.search(r'<form class="bk[^"]*" id="bk-side"[^>]*>', t)
    if not m:
        fail.append(rel + ': tiene .opt-card pero no formulario #bk-side')
        continue
    adult = (re.search(r'data-adult="(\d+)"', m.group(0)) or [None, ''])[1]
    form = t[m.start():t.find('</form>', m.start())]
    opts = [o.strip() for o in re.findall(r'class="opt-n">([^<]+)<', form)]
    has_wa = 'wa.me/' in t
    for name, price in re.findall(r'<div class="opt-card"><h3>([^<]+)</h3><p class="opt-pr">\$(\d+)', t):
        name = name.strip()
        if name in opts or (not opts and price == adult) or has_wa:
            continue
        fail.append('%s: tarjeta "%s" ($%s) quedaria sin accion' % (rel, name, price))

if fail:
    print('\n'.join(fail))
    sys.exit(1)
print('opt-cards OK')
