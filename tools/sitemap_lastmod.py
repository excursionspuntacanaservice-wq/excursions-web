#!/usr/bin/env python3
"""Pone <lastmod> = fecha del último commit que cambió cada página (solo sube la fecha, nunca la baja).
Motivo 14-dic: 901 URLs con la misma fecha y las páginas cambiadas 13–14 dic con lastmod viejo → Google deja de fiarse de lastmod.
Uso: python3 tools/sitemap_lastmod.py  (necesita historial git; en CI fetch-depth: 0)"""
import os,re,subprocess
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
shallow=subprocess.run(['git','-C',ROOT,'rev-parse','--is-shallow-repository'],capture_output=True,text=True).stdout.strip()=='true'
# fecha por archivo: git log sin el commit frontera (en clon superficial el commit frontera "toca" todo)
out=subprocess.run(['git','-C',ROOT,'log','--format=@%cs','--name-only','HEAD'],capture_output=True,text=True).stdout
dates={};cur=None;commits=[]
for line in out.splitlines():
    if line.startswith('@'):cur=line[1:];commits.append([cur,[]])
    elif line.strip():commits[-1][1].append(line.strip())
if shallow and commits:commits=commits[:-1]
for d,files in commits:
    for f in files: dates.setdefault(f,d)
p=os.path.join(ROOT,'sitemap.xml');s=open(p,encoding='utf-8').read();n=0
def rep(m):
    global n
    loc,old=m.group(1),m.group(2)
    rel=loc.replace('https://excursionspuntacana.net/','')
    if rel=='' or rel.endswith('/'):rel+='index.html'
    new=dates.get(rel)
    if new and new>old:
        n+=1;return m.group(0).replace(f'<lastmod>{old}</lastmod>',f'<lastmod>{new}</lastmod>')
    return m.group(0)
s=re.sub(r'<url><loc>([^<]+)</loc><lastmod>([0-9-]+)</lastmod>',rep,s)
open(p,'w',encoding='utf-8').write(s);print(f'{n} lastmod actualizados')
