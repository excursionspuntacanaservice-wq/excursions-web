#!/usr/bin/env python3
"""Anti-regreso 17-dic (Carlos 16-dic 9:22 PM): Saona desde Uvero Alto = +$15/persona (clásica $90 / $52.50 niño, VIP $135 / $75).
Las páginas de Saona de hoteles de Uvero Alto no pueden mostrar $85, y el checkout apunta a Make 7483261 (v4)."""
import glob, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT)
HOT = re.compile(r"zoetry|sivory|excellence|finest|sirenis|breathless|secrets-tides|onyx|live-aqua|alltra|nickelodeon|chic|el-faro|dreams-punta-cana", re.I)
bad = []
for f in glob.glob('**/*.html', recursive=True):
    b = os.path.basename(f)
    if 'saona' in b and HOT.search(b) and 'vip' not in b and re.search(r'\$85(?![\d.,])', open(f, encoding='utf-8').read()): bad.append(f + ': Saona desde Uvero con $85')
a = open('app.js', encoding='utf-8').read()
if 'vltk2rjofnamalnoqjqu73projgi94nb' not in a: bad.append('app.js no apunta al checkout v15 (Make 7686949 = v14 7684352 = v13 7637758 = v12 7608600 + delfines desde mañana = v10 7588539 + Hard Rock Bávaro = v9 7586724 + Royalton Splash Bávaro = v8 7576430 = v7 7556085 = v6 7514136 + Party Boat/Snorkel $75 en zona lejana, incluye todo v4-v6)')
if '* (vip ? 135 : 90)' not in a: bad.append('app.js sin precio Uvero 90/135')
if bad: print('\n'.join(bad)); sys.exit(1)
print('OK Uvero Alto Saona $90 / VIP $135')
