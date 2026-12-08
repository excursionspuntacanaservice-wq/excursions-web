#!/usr/bin/env python3
"""Anti-regreso 8-dic "Fecha primero": "¿Cuándo vas? Mañana / Pasado mañana / Otra fecha" en el visor de fotos,
la portada en móvil y las páginas de hotel (Clarity 7 d: 44 % de toques de Saona en fotos y 0 al botón del visor).
Falla si se pierde el módulo, sus eventos, sus traducciones o el botón principal de las páginas de hotel que lo alimenta."""
import glob, re, sys

app = open('app.js', encoding='utf-8').read()
css = open('style.css', encoding='utf-8').read()
err = []
for k in ["strip('photo'", "strip('home'", "ev('dq_hotel')", "ev('dq_arrive')", "ev('qk_start')", "get('date')", ".top-cta a.btn-sea[href*=\"#bk-side\"]"]:
    if k not in app:
        err.append('app.js sin: ' + k)
for en in ['When are you going?', 'Other date']:
    m = re.search(r'"' + re.escape(en) + r'": \{([^}]*)\}', app)
    if not m or any('"%s"' % l not in m.group(1) for l in ('fr', 'pt', 'de', 'it', 'pl')):
        err.append('traducción incompleta: ' + en)
if '.dq-b{' not in css:
    err.append('style.css sin .dq-b')
n = 0
for f in glob.glob('*.html') + glob.glob('*/*.html'):
    s = open(f, encoding='utf-8').read()
    if '"lb-cta"' in s:
        err.append(f + ': lb-cta fijo en HTML')
    if 'class="top-cta"><a class="btn btn-sea' in s:
        n += 1
if n < 300:
    err.append('solo %d páginas de hotel con botón principal (esperado >= 300)' % n)
if err:
    print('\n'.join(err)); sys.exit(1)
print('fecha primero OK: visor, portada y %d páginas de hotel' % n)
