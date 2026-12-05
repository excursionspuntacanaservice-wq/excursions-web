#!/usr/bin/env python3
"""Anti-regreso (Clarity 5-dic): toda pagina HTML debe empezar por <!doctype html> y no tener
contenido antes de <html>. El 3-dic un script de oferta familiar metio un <p> dentro de "<!doctype"
en saona-island de ES/FR/DE/IT/PT/PL: el texto salia encima del logo y el navegador iba en modo quirks.
"""
import glob, os, re, sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
fail = []
for path in sorted(glob.glob(os.path.join(ROOT, '**', '*.html'), recursive=True)):
    rel = os.path.relpath(path, ROOT)
    if rel.startswith(('node_modules', '.git')) or re.match(r'google[0-9a-f]+\.html$', os.path.basename(rel)):
        continue
    s = open(path, encoding='utf-8', errors='replace').read().lstrip('﻿')
    if not re.match(r'<!doctype html>\s*<html[\s>]', s, re.I):
        fail.append(rel + ' :: ' + s[:70].replace('\n', ' '))
if fail:
    print('Paginas con inicio roto (%d):' % len(fail))
    print('\n'.join(fail[:50]))
    sys.exit(1)
print('doctype OK')
