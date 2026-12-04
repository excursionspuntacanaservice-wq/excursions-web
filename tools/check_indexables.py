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
_fallo1 = bool(bad)

# Regla de Carlos 4-dic-2026: "lo que funciona se sube". Ninguna página abierta puede
# volver a ocultarse (noindex), borrarse, redirigirse ni salir del sitemap. Solo se añade.
def _lista(n):
    return [l for l in (root / 'tools' / n).read_text().split('\n') if l and not l.startswith('#')]
bad2 = []
for f in _lista('indexables-lock.txt'):
    p = root / f
    if not p.exists(): bad2.append(f + ' BORRADA'); continue
    h = p.read_text(errors='ignore').split('</head>')[0]
    if 'noindex' in h: bad2.append(f + ' con noindex')
    if 'http-equiv="refresh"' in h: bad2.append(f + ' redirigida')
for f in _lista('sitemap-lock.txt'):
    if f'<loc>https://excursionspuntacana.net/{f}</loc>' not in sm: bad2.append(f + ' fuera del sitemap')
print('\n'.join(bad2) or 'OK: %d páginas abiertas bloqueadas' % len(_lista('indexables-lock.txt')))
sys.exit(1 if (bad2 or _fallo1) else 0)
