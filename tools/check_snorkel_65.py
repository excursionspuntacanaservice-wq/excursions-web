#!/usr/bin/env python3
"""Anti-regreso 13-dic (Carlos): snorkel $65 adulto / $32.50 niño en web, schema y llms.txt; checkout v2."""
import glob, re, sys
bad = []
for f in glob.glob('*.html') + glob.glob('*/*.html'):
    t = open(f, encoding='utf-8').read()
    for m in re.finditer(r'<[^>]*data-slug="snorkeling-punta-cana"[^>]*>', t):
        if 'data-adult' in m.group(0) and 'data-adult="65"' not in m.group(0): bad.append(f + ' form')
    if re.search(r'(^|/)(snorkel|snorkeling)-(punta-cana|from|desde|punta-cana-price|punta-cana-precio)', f) and 'guide' not in f and 'guia' not in f:
        if re.search(r'"price": *"75"', t): bad.append(f + ' schema')
        d = re.search(r'<meta name="description" content="([^"]*)"', t)
        zona = re.search(r'(uvero|cap-cana|macao)', f)  # Carlos 22-dic: desde estas zonas el snorkel es $75 (check_pb_snorkel_uvero_22dic.js)
        if d and not zona and re.search(r'\$\s?75\b|\b75\s?(\$|USD)', d.group(1)): bad.append(f + ' meta')
l = open('llms.txt', encoding='utf-8').read()
if 'Precio: 65 USD por adulto (13 años o más), 32.50 USD' not in l: bad.append('llms.txt')
if 'qlorcag9i7z5c9rr2fcmw6uwuj56v5ve' not in open('app.js', encoding='utf-8').read(): bad.append('app.js HOOK (checkout v10 Make 7588539)')
if bad: print('FALLA', bad[:20]); sys.exit(1)
print('OK snorkel $65')
