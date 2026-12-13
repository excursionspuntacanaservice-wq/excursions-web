#!/usr/bin/env python3
"""13-dic: ChatGPT manda a turistas con navegador en inglés a páginas /es/ (Clarity 12/13-dic:
es/excursiones-desde-riu-republica 4 s y es/isla-saona-desde-melia 14 s → tocan "English").
Redirección espejo de la EN→ES que ya existe: en /es/, si el navegador NO tiene español en su
lista y el primero es inglés, viene de fuera, no es bot y no pidió ?lang=es → versión EN (hreflang)
con ?lang=en (no rebota). Guarda epc_ref para que la fuente (ChatGPT/Google) no se pierda.
Idempotente: reemplaza el bloque marcado si ya existe."""
import re, pathlib, json
ROOT = pathlib.Path(__file__).resolve().parent.parent
MARK = "/*es2en*/"
def snippet(target):
    t = json.dumps(target)
    return ('<script>' + MARK + '(function(){try{var n=navigator;if(n.webdriver||/bot|crawl|spider|slurp|preview|gpt|perplexity|lighthouse|inspection/i.test(n.userAgent||""))return;'
            'var L=(n.languages&&n.languages.length?n.languages:[n.language||""]).map(function(x){return String(x).slice(0,2).toLowerCase()});'
            'if(L[0]!=="en"||L.indexOf("es")>=0)return;var q=location.search;'
            'if(document.referrer.indexOf(location.host)>=0||/[?&]lang=es\\b/.test(q)||/[?&](fbclid|utm_source=(meta|ig|fb|facebook)\\b)/.test(q))return;'
            '(function(){try{sessionStorage.setItem("epc_ref",document.referrer)}catch(x){}return location})().replace(' + t + '+(q?q+"&":"?")+"lang=en"+location.hash);}catch(e){}})();</script>')
n = 0
for f in sorted((ROOT / "es").glob("*.html")):
    s = f.read_text(encoding="utf-8")
    m = re.search(r'<link rel="alternate" hreflang="en" href="https://excursionspuntacana\.net(/[^"]*)"', s)
    if not m:
        continue
    target = m.group(1)
    s2 = re.sub(r'<script>' + re.escape(MARK) + r'.*?</script>', '', s, flags=re.S)
    s2 = s2.replace('<meta charset="utf-8">', '<meta charset="utf-8">' + snippet(target), 1)
    if s2 != s:
        f.write_text(s2, encoding="utf-8"); n += 1
print("páginas /es/ con es2en:", n)
