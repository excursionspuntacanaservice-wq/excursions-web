# Anti-regreso (8-dic noche, Carlos: "Party Boat está vendiendo… hay que poner todos los productos top"):
# 1) las 7 portadas llevan la fila de tours top con precio y botón de fecha (#top-tours, .tt-c, .tt-d), antes de las garantías;
# 2) Saona (7 idiomas) y Saona VIP tienen "Mañana · fecha" en la primera pantalla del móvil: tarjeta compacta sa-tight
#    (EN/FR/DE/IT/PT/PL) o marcador data-dq en la plantilla x-first (ES, VIP); 3) app.js y style.css tienen su código.
import sys
bad = []
app = open('app.js', encoding='utf-8').read(); css = open('style.css', encoding='utf-8').read()
for k in ["$$('[data-dq]')", "$$('.tt-c[data-href]')", "ev('tt_date')"]:
    if k not in app: bad.append('app.js sin ' + k)
for k in ['.tt-row', '.sa-tight']:
    if k not in css: bad.append('style.css sin ' + k)
for L in ['', 'es/', 'fr/', 'de/', 'it/', 'pt/', 'pl/']:
    s = open(L + 'index.html', encoding='utf-8').read()
    if 'id="top-tours"' not in s or s.count('class="tt-c"') < 5 or 'tt-d' not in s: bad.append(L + 'index.html sin tours top')
    elif s.find('id="top-tours"') > s.find('<section class="trust"'): bad.append(L + 'index.html: tours top no está arriba')
    f = L + 'saona-island.html'; s = open(f, encoding='utf-8').read()
    if 'sa-tight' not in s and 'data-dq="top"' not in s: bad.append(f + ' sin fechas en primera pantalla')
# 11-dic (Agente Web): caballo es la página de tour con más entradas desde ChatGPT (6 sesiones en 1 día) y no tenía fechas
# en la primera pantalla del móvil -> marcador data-dq en el héroe de las 7 versiones; .th .dq-h legible sobre la foto.
if '.th .dq-h' not in css: bad.append('style.css sin .th .dq-h')
# 24-dic: caballo pasó a la ficha con precio (tools/ficha_v2_24dic.py); ahí app.js pone las fechas encima del botón .offer .hero-cta.
for f in [L + 'horseback-riding.html' for L in ['', 'es/', 'fr/', 'de/', 'it/', 'pt/', 'pl/']]:
    s = open(f, encoding='utf-8').read()
    if 'class="offer"' not in s or 'hero-cta v2-cta" type="button" data-open="bk-modal"' not in s: bad.append(f + ' sin ficha con fechas')
for f in ['saona-vip.html', 'es/saona-vip.html']:
    if 'data-dq="top"' not in open(f, encoding='utf-8').read(): bad.append(f + ' sin data-dq')
if bad: print('\n'.join(bad)); sys.exit(1)
print('tours top en portadas + fechas en primera pantalla de Saona/VIP OK')
