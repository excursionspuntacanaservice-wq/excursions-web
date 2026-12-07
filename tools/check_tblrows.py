#!/usr/bin/env python3
"""Anti-regreso (Clarity 4-dic): en las tablas de horarios de las paginas de hotel (.art-tbl), tocar la hora o el
precio debe llevar a la reserva. app.js hace tocable cada fila con un solo enlace en la 1a celda.
Comprueba: app.js conserva la regla, y cada tour enlazado desde una tabla de hotel tiene formulario #bk-side.
"""
import glob, os, re, sys
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
fail = []
js = open(os.path.join(ROOT, 'app.js'), encoding='utf-8').read()
for needle in ("'.art-tbl tbody tr'", "deadtap_tblrow", "#bk-side'"):
    if needle not in js:
        fail.append('app.js sin ' + needle)
m = re.search(r"var TBK = /\(\^\|\\/\)\(([^)]*)\)", js)
slugs = m.group(1).split('|') if m else []
if not slugs:
    fail.append('app.js sin lista TBK')
pages = glob.glob(os.path.join(ROOT, 'tours-from-*.html')) + glob.glob(os.path.join(ROOT, '*', 'excursiones-desde-*.html')) + glob.glob(os.path.join(ROOT, '*', 'tours-from-*.html'))
for path in sorted(pages):
    t = open(path, encoding='utf-8').read()
    tb = re.search(r'<div class="art-tbl">(.*?)</table>', t, re.S)
    if not tb:
        continue
    d = os.path.dirname(path)
    for h in re.findall(r'<tr><td><a href="([^"#]+)"', tb.group(1)):
        if os.path.basename(h)[:-5] in slugs:
            tgt = os.path.normpath(os.path.join(d, h))
            if not os.path.exists(tgt) or 'id="bk-side"' not in open(tgt, encoding='utf-8').read():
                fail.append(os.path.relpath(path, ROOT) + ': ' + h + ' sin #bk-side')
if fail:
    print('\n'.join(sorted(set(fail))[:50])); sys.exit(1)
print('OK filas de tabla: %d paginas de hotel revisadas' % len(pages))
