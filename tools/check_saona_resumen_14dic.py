#!/usr/bin/env python3
"""14-dic: resumen citable (precio, recogida, incluye, cancelación, quién vende) bajo el H1 de Saona en 7 idiomas. Hipótesis: ChatGPT cita lo que la página dice primero."""
import pathlib,sys,re
R=pathlib.Path(__file__).resolve().parent.parent;bad=[]
for l in ['.','es','fr','de','pt','it','pl']:
    s=(R/l/'saona-island.html').read_text()
    m=re.search(r'<p class="lede lede-facts">([^<]+)</p>',s)
    if not m:bad.append(f'{l}: falta resumen');continue
    t=m.group(1)
    for k in ['75','6:20','24','CASTILLO GLOBAL LLC']:
        if k.replace(':','h') not in t and k not in t:bad.append(f'{l}: falta {k}')
    if re.search(r'pi[ñn]a|cerve|beer|bi[eè]re|bier|cerveja|birra|piwo',t,re.I):bad.append(f'{l}: menciona cerveza/piña (no incluidas)')
if bad:print('FALLA:','; '.join(bad));sys.exit(1)
print('OK resumen Saona 7 idiomas')
