#!/usr/bin/env python3
"""25-dic: un chofer independiente o una empresa de traslados debe poder registrarse en partners.html."""
import re, sys
h = open('partners.html', encoding='utf-8').read()
fallos = [t for t in ('escribe «independiente»', 'write “independent”', 'value="Taxista"', 'value="Chofer de transfer"',
                      'value="Dueño de empresa de traslados"', 'value="Rent a car"', 'value="correo"') if t not in h]
if not re.search(r'<meta[^>]+noindex', h):
    fallos.append('partners.html debe seguir en noindex')
if fallos:
    print('FALLA partners chofer:', fallos); sys.exit(1)
print('OK partners chofer')
