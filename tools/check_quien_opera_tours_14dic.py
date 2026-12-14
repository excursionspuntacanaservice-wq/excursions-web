#!/usr/bin/env python3
"""Anti-regreso 14-dic: FAQ "quién opera" (LLC EE.UU., sin RNC) en 10 tours EN/ES + zona $85 en la 1.ª pantalla de Saona en 6 idiomas."""
import json, re, sys
bad = []
for s in ['catalina-island','santo-domingo','party-boat','snorkeling-punta-cana','buggy','atv','horseback-riding','dolphin-explorer','samana','private-boat']:
    for f, k in [(s + '.html', 'Who operates your'), ('es/' + s + '.html', '¿Quién opera tu')]:
        t = open(f, encoding='utf-8').read()
        ld = [x for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>', t, re.S) if '"FAQPage"' in x]
        if not ld or k not in ld[0] or t.count(k) < 2: bad.append(f)
        else: json.loads(ld[0])
        if 'RNC' in t: bad.append(f + ' RNC')
for f in ['saona-island.html'] + [l + '/saona-island.html' for l in ['fr','de','pt','it','pl']]:
    t = open(f, encoding='utf-8').read(); b = t.find('<body')
    if 'class="offer-zone"' not in t or '$85' not in t[b:b + 15000]: bad.append(f + ' zona85')
if bad: print('FALLA', bad); sys.exit(1)
print('OK quién opera en 10 tours + zona $85 Saona')
