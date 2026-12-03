#!/usr/bin/env python3
"""Anti-regreso: las páginas de hotel que traen clics/impresiones en Google
(Search Console 28 días al 2-dic-2026) NO pueden volver a noindex ni salir del sitemap."""
import sys, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
sm = (root / 'sitemap.xml').read_text()
bad = []
for f in (root / 'tools/google-indexables.txt').read_text().split():
    head = (root / f).read_text().split('</head>')[0]
    if 'noindex' in head: bad.append(f + ' tiene noindex')
    if f'<loc>https://excursionspuntacana.net/{f}</loc>' not in sm: bad.append(f + ' fuera del sitemap')
print('\n'.join(bad) or 'OK: %d páginas indexables' % len((root / 'tools/google-indexables.txt').read_text().split()))
sys.exit(1 if bad else 0)
