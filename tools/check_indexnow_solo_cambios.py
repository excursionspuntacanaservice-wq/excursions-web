#!/usr/bin/env python3
"""Anti-regreso 19-dic: IndexNow solo avisa páginas nuevas o con cambio real.
Bing Webmaster: 118.000 avisos en 35 días para 1.321 páginas. IndexNow: "Do not resubmit unchanged URLs"."""
import re,sys
s=open('.github/workflows/indexnow.yml',encoding='utf-8').read()
code='\n'.join(l for l in s.splitlines() if not l.lstrip().startswith('#'))
err=[]
if re.search(r'^\s*schedule:',code,re.M): err.append('indexnow.yml no puede tener cron (reenvía todo sin cambios)')
if 'sitemap.xml' in code.split('jobs:')[0]: err.append('un cambio de sitemap.xml no debe disparar IndexNow')
if not re.search(r'default:\s*false',code): err.append('"todo el sitemap" debe venir apagado por defecto')
m=re.search(r'MAX_CAMBIADAS:\s*(\d+)',code); u=re.search(r'MAX_URLS:\s*(\d+)',code)
if not m or int(m.group(1))>200: err.append('falta MAX_CAMBIADAS <= 200 (cambio de plantilla no se avisa)')
if not u or int(u.group(1))>200: err.append('falta MAX_URLS <= 200 por push')
if err: print('\n'.join(err)); sys.exit(1)
print('OK IndexNow solo cambios')
