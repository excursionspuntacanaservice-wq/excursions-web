#!/usr/bin/env python3
"""Anti-regreso 15-dic: las 20 páginas de hotel de Saona (EN y ES) responden "¿Saona para mañana desde <hotel>?"
visible, primera en el FAQ y primera en el schema FAQPage válido, con la hora y el precio de la propia página."""
import glob, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
bad = []
for lang, pat, h1, price, q0 in [
    ('en', 'saona-island-from-*.html', r'<h1>Saona Island from ', r'Price per adult</th><td>(\$\d+)', 'Can I book Saona Island for tomorrow from'),
    ('es', 'es/isla-saona-desde-*.html', r'<h1>Isla Saona desde ', r'Precio por adulto</th><td>(\$\d+)', '¿Puedo reservar Isla Saona para mañana desde')]:
    fs = [f for f in glob.glob(os.path.join(ROOT, pat)) if re.search(h1, open(f, encoding='utf-8').read()) and re.search(price, open(f, encoding='utf-8').read())]
    if len(fs) < 20: bad.append('%s: solo %d páginas de hotel' % (lang, len(fs)))
    for f in fs:
        t = open(f, encoding='utf-8').read(); n = os.path.relpath(f, ROOT); p = re.search(price, t).group(1)
        m = re.search(r'<p class="tmrw">(.*?)</p>', t)
        if not m or '4:00 AM' not in m.group(1) or p not in m.group(1): bad.append(n + ': párrafo mañana falta o sin 4:00 AM/precio ' + p); continue
        if t.find('class="tmrw"') > t.find('class="top-cta"'): bad.append(n + ': párrafo mañana debe ir antes del botón')
        fq = re.search(r'<div class="faq"><details><summary>([^<]+)', t)
        if not fq or not fq.group(1).startswith(q0): bad.append(n + ': 1ª pregunta FAQ no es la de mañana')
        for s in re.findall(r'<script type="application/ld\+json">(.*?)</script>', t, re.S):
            d = json.loads(s)
            for g in (d.get('@graph', [d]) if isinstance(d, dict) else d):
                if isinstance(g, dict) and g.get('@type') == 'FAQPage':
                    if not g['mainEntity'][0]['name'].startswith(q0): bad.append(n + ': schema 1ª pregunta no es la de mañana')
                    if p not in g['mainEntity'][0]['acceptedAnswer']['text']: bad.append(n + ': schema sin precio ' + p)
                    break
            else: continue
            break
        else: bad.append(n + ': sin FAQPage')
if bad: print('\n'.join(bad)); sys.exit(1)
print('OK Saona mañana desde hotel: 20 EN + 20 ES')
