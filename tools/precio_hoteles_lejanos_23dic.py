#!/usr/bin/env python3
"""23-dic: las páginas de hotel (tours-from-* / excursiones-desde-*, 7 idiomas) dicen el MISMO precio que cobra el checkout.

Hallazgo: 196 páginas de Uvero Alto, Cap Cana y Macao seguían con snorkel y party boat a $65 en la tabla; el checkout cobra $75
(Carlos 22-dic, #360 solo cambió las 42 páginas "<tour>-from-<zona>-hotels"). Y en Uvero Alto la descripción decía
"Saona Island $85" con la tabla en $90 (EN/ES).

Página lejana = su fila de Isla Saona dice $85, $90 o "+ $60" (precio de zona, igual que zoneFar() de app.js). RIU Palace Macao no lo es.
Idempotente. Uso: python3 tools/precio_hoteles_lejanos_23dic.py [--check] [idiomas: en es fr de pt it pl]
"""
import pathlib, re, sys
R = pathlib.Path(__file__).resolve().parent.parent
CHECK = '--check' in sys.argv
LANGS = [a for a in sys.argv[1:] if a in ('en', 'es', 'fr', 'de', 'pt', 'it', 'pl')] or ['en', 'es', 'fr', 'de', 'pt', 'it', 'pl']
ROW = re.compile(r'<tr\b.*?</tr>', re.S)
SAONA = re.compile(r'href="saona-island\.html"')
SEA = re.compile(r'href="(?:snorkeling-|snorkel-|party-boat)')

def files():
    for l in LANGS:
        d, g = (R, 'tours-from-*.html') if l == 'en' else (R / l, 'excursiones-desde-*.html' if l == 'es' else 'tours-from-*.html')
        yield from sorted(d.glob(g))

def zone(s):
    r = next((x for x in ROW.findall(s) if SAONA.search(x)), None)
    if not r: return None
    if '$90' in r: return 'uvero'
    return 'lejos' if ('$85' in r or '$60' in r) else 'cerca'

def fix(s, z):
    if z in ('uvero', 'lejos'):
        s = ROW.sub(lambda m: re.sub(r'(?<!Hard Rock: )\$65', '$75', m.group(0)) if SEA.search(m.group(0)) else m.group(0), s)
    if z == 'uvero':
        s = re.sub(r'((?:Saona Island|Isla Saona) )\$85(?=, snork)', r'\1$90', s)  # descripción, og y schema
        s = re.sub(r'(<h2>[^<]*)\$85(?![–\d])', r'\1$85–$90', s)  # "Por qué $85 en las islas": Saona $90, Catalina y Santo Domingo $85
    return s

bad, n = [], 0
if CHECK:
    app = (R / 'app.js').read_text(encoding='utf-8')
    if 'zoneFar' not in app: bad.append('app.js sin zoneFar: revisar la regla de precio por zona')
for p in files():
    s = p.read_text(encoding='utf-8'); z = zone(s)
    if not z: continue
    rel = p.relative_to(R).as_posix()
    if CHECK:
        want = '$65' if z == 'cerca' else '$75'
        for r in ROW.findall(s):
            if SEA.search(r):
                n += 1
                got = re.search(r'\$\d+', r)
                if got and got.group(0) != want: bad.append(f'{rel}: snorkel/party boat {got.group(0)}, el checkout cobra {want}')
        if fix(s, z) != s: bad.append(rel + ': precio de zona sin actualizar')
        if z != 'cerca' and 'riu-palace-macao' in rel: bad.append(rel + ': RIU Palace Macao es precio de Bávaro')
    else:
        t = fix(s, z)
        if t != s: p.write_text(t, encoding='utf-8'); n += 1
if CHECK and n < 200 * len(LANGS) / 7: bad.append(f'solo {n} filas revisadas')
if bad: print('\n'.join(sorted(set(bad))[:40]), f'\nFALLA ({len(set(bad))})'); sys.exit(1)
print(('OK precio por zona en páginas de hotel, filas: ' if CHECK else 'páginas cambiadas: ') + str(n))
