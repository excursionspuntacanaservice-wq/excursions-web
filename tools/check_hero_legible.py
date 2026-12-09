#!/usr/bin/env python3
"""8-dic: título legible en Party Boat y botones de fecha sin ' · ' colgando (anti-regreso)."""
import sys, pathlib
r = pathlib.Path(__file__).resolve().parent.parent
css = (r / 'style.css').read_text(); js = (r / 'app.js').read_text()
bad = []
if ':has(img[src*="partyboat"])::after' not in css: bad.append('falta capa oscura del hero Party Boat')
if '.th-tour.th-v2 h1{text-shadow:0 1px 3px' not in css.replace('.th-v2 h1,', ''): bad.append('falta sombra fuerte del H1')
if "q.innerHTML.replace(' · <span', '<span')" not in js: bad.append("botón .dq-b vuelve a copiar ' · '")
pb = (r / 'party-boat.html').read_text()
if 'partyboat-1200.webp 1200w' not in pb or not (r / 'img/partyboat-1200.webp').exists(): bad.append('falta foto 1200w del hero Party Boat (móvil carga la de 1600)')
if bad: print('FALLA:', '; '.join(bad)); sys.exit(1)
print('OK hero legible + botones de fecha')
