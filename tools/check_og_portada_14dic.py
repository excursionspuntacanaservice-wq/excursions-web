#!/usr/bin/env python3
"""Carlos 14-dic-2026: la vista previa de los links (WhatsApp) NO usa img/og.jpg (vista aérea, "horriblemente fea").
Portada por defecto = img/og-saona-botes.jpg (catamaranes en la piscina natural). Falla si alguna página vuelve a og.jpg."""
import pathlib, re, sys
root = pathlib.Path(__file__).resolve().parent.parent
bad = [str(p.relative_to(root)) for p in root.rglob('*.html')
       if 'node_modules' not in p.parts and '.git' not in p.parts
       and re.search(r'og:image" content="[^"]*/img/og\.jpg"', p.read_text(errors='ignore'))]
if bad:
    print('og:image con og.jpg en', len(bad), 'páginas:', bad[:5]); sys.exit(1)
print('OK: ninguna página usa og.jpg como vista previa')
