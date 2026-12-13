#!/usr/bin/env python3
"""Anti-regreso 13-dic: las páginas de Bahía Príncipe nombran los hoteles del complejo
(ChatGPT eligió a un competidor porque su ficha nombraba 'Bahia Principe Fantasia')."""
import sys, glob
fs = glob.glob('*bahia-principe*.html') + glob.glob('*/*bahia-principe*.html')
bad = [f for f in fs if 'Fantasia Punta Cana' not in open(f, encoding='utf-8').read()]
if len(fs) < 14 or bad:
    print('FALLA', len(fs), bad); sys.exit(1)
print('OK', len(fs), 'páginas nombran el complejo Bahía Príncipe')
