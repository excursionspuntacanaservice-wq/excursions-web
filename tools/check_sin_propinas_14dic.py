#!/usr/bin/env python3
"""Carlos 14-dic-2026: no pedir propinas a los clientes. En "qué llevar" nunca va "efectivo para propinas"
(ni en ningún idioma). Solo si el cliente pregunta: las propinas son opcionales. Falla si vuelve a aparecer
dinero/efectivo junto a propina en la misma frase."""
import pathlib, re, sys
root = pathlib.Path(__file__).resolve().parent.parent
cash = re.compile(r'cash|efectivo|bargeld|dinheiro|espèces|argent liquide|contanti|gotówk', re.I)
tip = re.compile(r'propina|\btips?\b|\btip\.|pourboire|trinkgeld|gorjeta|\bmanc[ei]a?\b|napiw', re.I)
sent = re.compile(r'[^.>"\n]{0,120}(?:cash|efectivo|bargeld|dinheiro|espèces|argent liquide|contanti|gotówk)[^.<"\n]{0,100}', re.I)
bad = []
for p in root.rglob('*'):
    if p.suffix not in ('.html', '.py', '.json', '.js', '.txt') or '.git' in p.parts or 'node_modules' in p.parts or p.name == pathlib.Path(__file__).name:
        continue
    for m in sent.finditer(p.read_text(errors='ignore')):
        if tip.search(m.group(0)):
            bad.append(f'{p.relative_to(root)}: {m.group(0).strip()[:120]}')
if bad:
    print(f'Pedimos efectivo para propinas en {len(bad)} sitios:'); print('\n'.join('  ' + b for b in bad[:8])); sys.exit(1)
print('OK: ninguna página pide efectivo para propinas')
