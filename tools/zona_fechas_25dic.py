#!/usr/bin/env python3
"""25-dic: ChatGPT cita tours-from-bavaro-hotels para "Saona el 31-dic o el 1-ene" pero avisa "las fechas festivas necesitan confirmación",
porque la página no las dice. Añade bajo el botón de reservar, en las páginas de zona, cadena y hotel (tours-from-*, excursiones-desde-*),
la línea con los dos días sin salida y el enlace al calendario. Misma verdad que noSale() de app.js.
Medir 7-ene (cita sin esa pega). Uso: python3 tools/zona_fechas_25dic.py [--check]"""
import pathlib, re, sys
R = pathlib.Path(__file__).resolve().parent.parent
L = {'en': ('.', 'tours-from-*.html', 'Saona Island runs every day <b>except December 25, 2026 and January 1, 2027</b>. December 31, 2026: yes, it runs. <a href="saona-island-dates.html">See every Saona date</a>.'),
     'es': ('es', 'excursiones-desde-*.html', 'La Isla Saona sale todos los días <b>excepto el 25 de diciembre de 2026 y el 1 de enero de 2027</b>. El 31 de diciembre de 2026 sí sale. <a href="isla-saona-fechas.html">Ver todas las fechas de la Saona</a>.')}
CTA = re.compile(r'<p class="top-cta">.*?</p>', re.S)
chk, bad, n, ch = '--check' in sys.argv, [], 0, 0
for d, g, t in L.values():
    for p in sorted((R / d).glob(g)):
        s = p.read_text(encoding='utf-8'); n += 1
        x = re.sub(r'<!--zf25-->.*?<!--/zf25-->', '', s, flags=re.S)
        m = CTA.search(x)
        if not m: bad.append(f'{p.name}: sin botón de reservar arriba'); continue
        x = x[:m.end()] + f'<!--zf25--><p class="fest">{t}</p><!--/zf25-->' + x[m.end():]
        if x != s:
            ch += 1
            if chk: bad.append(f'{p.name}: sin la línea de fechas')
            else: p.write_text(x, encoding='utf-8')
if n < 150: bad.append(f'solo {n} páginas')
if bad: print('\n'.join(bad[:20])); sys.exit(1)
print(f'OK fechas en {n} páginas de zona y hotel, cambiadas {ch}')
