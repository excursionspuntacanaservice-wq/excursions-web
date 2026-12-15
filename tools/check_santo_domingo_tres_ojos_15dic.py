#!/usr/bin/env python3
"""15-dic (Carlos): el tour a Santo Domingo SÍ incluye Los Tres Ojos (1ª parada, sin baño),
~1 h 45 min de viaje, regreso ~6–6:30 PM. Anti-regreso: ninguna página de Santo Domingo
puede omitir Los Tres Ojos ni volver a decir 2 h 45 / "un par de horas"."""
import glob,json,re,sys
bad=[]
files=[f for f in glob.glob('**/*.html',recursive=True) if re.search(r'santo-domingo',f)]
assert len(files)>=56,len(files)
prohib=['2 hours 45','2 horas 45','couple of hours','par de horas','deux heures','zwei Stunden','due ore','duas horas','dwóch godzin','no incluye Los Tres Ojos',"doesn't include Los Tres Ojos"]
for f in files:
    s=open(f,encoding='utf-8').read()
    if 'Los Tres Ojos' not in s: bad.append(f+': falta Los Tres Ojos')
    for p in prohib:
        if p in s: bad.append(f+': dice "%s"'%p)
    for js in re.findall(r'<script type="application/ld\+json">(.*?)</script>',s,re.S):
        try: json.loads(js)
        except Exception as e: bad.append(f+': JSON-LD roto '+str(e))
    main=f.endswith('santo-domingo.html') or 'precio' in f or 'tour-price' in f
    if main:
        faq=re.search(r'"FAQPage".*?"mainEntity": \[(.*?)\]\}',s,re.S)
        if not faq or 'Tres Ojos' not in faq.group(1)[:600]: bad.append(f+': FAQ Tres Ojos no es la 1ª del schema')
        if '1 h 45' not in s and '1h45' not in s and '1 Std. 45' not in s: bad.append(f+': falta 1 h 45')
l=open('llms.txt',encoding='utf-8').read()
if 'SÍ incluye Los Tres Ojos' not in l: bad.append('llms.txt sin Tres Ojos')
if '2 h 45' in l: bad.append('llms.txt dice 2 h 45')
print('\n'.join(bad) or 'OK %d páginas Santo Domingo con Los Tres Ojos'%len(files))
sys.exit(1 if bad else 0)
