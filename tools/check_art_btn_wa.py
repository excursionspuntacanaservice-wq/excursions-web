#!/usr/bin/env python3
"""Anti-regreso 10-dic: '.art a' (enlaces rojos de artículo) pisaba el color de los botones WhatsApp
dentro de .art -> texto rojo sobre verde (ilegible) en group-party-boat-feb.html. Exige la regla que lo corrige."""
import re, sys, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
css = (root / 'style.css').read_text(encoding='utf-8')
ok = True
if not re.search(r'\.art a\.btn-wa\{color:#fff\}', css):
    print('FALTA en style.css: .art a.btn-wa{color:#fff}'); ok = False
g = (root / 'group-party-boat-feb.html').read_text(encoding='utf-8')
if 'btn-wa' in g and '.art a.btn-wa{color:#fff}' not in g:
    print('FALTA en group-party-boat-feb.html la regla inline .art a.btn-wa{color:#fff}'); ok = False
print('OK botón WhatsApp legible dentro de .art' if ok else 'ERROR'); sys.exit(0 if ok else 1)
