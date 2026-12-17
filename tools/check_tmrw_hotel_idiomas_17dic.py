#!/usr/bin/env python3
"""Anti-regreso 17-dic: toda página de hotel tours-from-*.html con hora de Saona en la intro tiene el párrafo
"¿Vas mañana?" (.tmrw) justo tras el botón principal, con el hotel y la hora de la propia intro, en EN/FR/DE/IT/PT/PL."""
import glob, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from add_tmrw_hotel_idiomas_17dic import target, ROOT
bad, n = [], 0
for lang in ['', 'fr', 'de', 'it', 'pt', 'pl']:
    for f in glob.glob(os.path.join(ROOT, lang, 'tours-from-*.html')):
        t = open(f, encoding='utf-8').read(); g = target(t)
        if not g: continue
        n += 1; r = os.path.relpath(f, ROOT)
        m = re.search(r'<p class="top-cta">.*?</p><p class="tmrw">(.*?)</p>', t)
        if not m: bad.append(r + ': falta ¿Vas mañana? tras el botón'); continue
        if '<b>%s</b>' % g[1] not in m.group(1) or '<b>%s</b>' % g[2] not in m.group(1): bad.append(r + ': hotel/hora no coinciden con la intro')
        if '6 PM' in m.group(1) or '18' in re.sub(r'<b>.*?</b>', '', m.group(1)): bad.append(r + ': corte distinto de 22 h')
if n < 400: bad.append('solo %d páginas de hotel con hora (esperado >= 400)' % n)
if bad: print('\n'.join(bad)); sys.exit(1)
print('OK ¿Vas mañana? en %d páginas de hotel (EN + 5 idiomas)' % n)
