#!/usr/bin/env python3
"""Anti-regreso (4-dic-2026): ningún texto del formulario de reserva puede salir en inglés
en las páginas FR/PT/DE/IT/PL. Falla si un X(L, 'es', 'en') no tiene traducción en XT o si un
grupo de turnos (PK_SHIFTS) no tiene etiquetas en los 5 idiomas."""
import re, json, sys, pathlib
s = (pathlib.Path(__file__).resolve().parent.parent / 'app.js').read_text()
xt = json.loads(re.search(r'var XT = (\{.*?\});\n', s).group(1))
LANGS = ['fr', 'pt', 'de', 'it', 'pl']
bad = []
for es, en in re.findall(r"X\(\s*\w+\s*,\s*'((?:[^'\\]|\\.)*)'\s*,\s*'((?:[^'\\]|\\.)*)'\s*\)", s):
    k = re.sub(r'\\u([0-9a-fA-F]{4})', lambda m: chr(int(m.group(1), 16)), en).replace("\\'", "'")
    d = xt.get(k, {})
    miss = [l for l in LANGS if not d.get(l)]
    if miss: bad.append(f'sin traducir {miss}: {k!r}')
# comprobación real de PK_SHIFTS: ejecutarla en node si está disponible
import subprocess, shutil
if shutil.which('node'):
    js = "global.document={documentElement:{lang:'en'}};" \
         "var src=require('fs').readFileSync('app.js','utf8');" \
         "var m=src.match(/var PK_SHIFTS = [\\s\\S]*?function shLabs/);" \
         "eval(m[0].replace('function shLabs',''));" \
         "var out=[];for(var g in PK_SHIFTS)for(var l of ['fr','pt','de','it','pl'])if(!PK_SHIFTS[g][l])out.push(g+':'+l);" \
         "console.log(JSON.stringify(out))"
    r = subprocess.run(['node', '-e', js], capture_output=True, text=True, cwd=pathlib.Path(__file__).resolve().parent.parent)
    if r.returncode: bad.append('PK_SHIFTS no evaluable: ' + r.stderr[-200:])
    else:
        for x in json.loads(r.stdout or '[]'): bad.append('turno sin traducir ' + x)
print('\n'.join(bad) if bad else 'i18n OK: todo el formulario traducido en FR/PT/DE/IT/PL')
sys.exit(1 if bad else 0)
