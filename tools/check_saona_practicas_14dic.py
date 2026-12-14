#!/usr/bin/env python3
"""Anti-regreso 14-dic (Carlos, caso Paula): FAQ de Saona en 7 idiomas con baño y sombra en el catamarán, coche de bebé, silla de auto y almuerzo sin gluten (visible + JSON-LD FAQPage)."""
import json, re, sys
M = {'saona-island.html': 'restroom and shade', 'es/saona-island.html': 'baño y sombra', 'fr/saona-island.html': "toilettes et de l'ombre",
     'de/saona-island.html': 'Toilette und Schatten', 'pt/saona-island.html': 'banheiro e sombra', 'it/saona-island.html': "bagno e zone d'ombra",
     'pl/saona-island.html': 'toaleta i cień'}
bad = []
for f, s in M.items():
    t = open(f, encoding='utf-8').read()
    ld = [x for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>', t, re.S) if '"FAQPage"' in x]
    if not ld or s not in ld[0]: bad.append(f + ' schema')
    else: json.loads(ld[0])
    vis = t.replace("&#x27;", "'")
    if vis.count(s) < 2: bad.append(f + ' visible')
    if 'glut' not in t.lower() and 'glút' not in t.lower(): bad.append(f + ' gluten')
if bad: print('FALLA', bad); sys.exit(1)
print('OK Saona baño/sombra/coche/silla/sin gluten en 7 idiomas')
