#!/usr/bin/env python3
"""14-dic: FAQ 'quién opera' (LLC EE.UU., operador en Bayahibe, salida 9:30–10) visible + schema en Saona FR/PT/DE/IT/PL. Sin RNC ni licencia."""
import pathlib,sys,re,json
R=pathlib.Path(__file__).resolve().parent.parent;bad=[]
for l in ['fr','pt','de','it','pl']:
    s=(R/l/'saona-island.html').read_text()
    vis=re.findall(r'<details><summary>[^<]*</summary><p>[^<]*CASTILLO GLOBAL LLC[^<]*Bayahibe',s)
    if not vis:bad.append(f'{l}: falta FAQ visible')
    ld=json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>',s,re.S).group(1))
    faq=[n for n in ld.get('@graph',[]) if n.get('@type')=='FAQPage']
    if not faq or not any('CASTILLO GLOBAL LLC' in q['acceptedAnswer']['text'] for q in faq[0]['mainEntity']):bad.append(f'{l}: falta en schema')
    if re.search(r'\bRNC\b|licen[cç]',s,re.I) and 'RNC' in s:bad.append(f'{l}: cita RNC')
if bad:print('FALLA:','; '.join(bad));sys.exit(1)
print('OK quién opera Saona FR/PT/DE/IT/PL')
