#!/usr/bin/env python3
"""Anti-regreso 13-dic: toda página /es/ con hreflang en lleva la redirección es2en (inglés sin español → EN)
y apunta a su versión EN. Ver tools/add_es_en_redirect.py."""
import re, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
bad = []; n = 0
for f in sorted((ROOT / "es").glob("*.html")):
    s = f.read_text(encoding="utf-8")
    m = re.search(r'<link rel="alternate" hreflang="en" href="https://excursionspuntacana\.net(/[^"]*)"', s)
    if not m: continue
    n += 1
    sc = re.search(r'<script>/\*es2en\*/(.*?)</script>', s, re.S)
    if not sc or ('return location})().replace("%s"' % m.group(1)) not in sc.group(1) or 'indexOf("es")>=0' not in sc.group(1) or 'lang=en' not in sc.group(1):
        bad.append(f.name)
if bad:
    print("FALTA o mal es2en en:", bad[:20], len(bad)); sys.exit(1)
print("OK es2en en", n, "páginas /es/")
