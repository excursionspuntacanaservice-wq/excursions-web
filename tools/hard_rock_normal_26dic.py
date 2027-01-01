#!/usr/bin/env python3
"""26-dic-2026 (Carlos por voz, 6:04 PM RD): el Hard Rock Punta Cana está dentro de la zona: precio normal en todas las excursiones.

Saona, Catalina y Santo Domingo $75 / $37.50; snorkel $65 / $32.50; Party Boat $65; Saona VIP $120. Antes llevaba el precio de Macao
($75 + $60 de transporte, $85 con 4 o más, snorkel y Party Boat $75). Igual que app.js (NORMAL_RX) y el checkout v11 (Make 7603112).
Dreams Macao y el resto de Macao y Uvero Alto no cambian.
- Páginas del Hard Rock (7 idiomas): se les quita el transporte y el precio de zona.
- Páginas compartidas: su fila de la tabla o de la lista. Las páginas "hoteles de Macao" dicen "(Hard Rock: $…)" junto al precio de zona.
Las de snorkel, Catalina y Party Boat por hotel salen de sus generadores. Caballo ($75) y buggy no cambian.
Uso: python3 tools/hard_rock_normal_26dic.py [--check]"""
import pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import saona_macao_22dic as SM
import saona_hotel_exacto_idiomas_22dic as ID
R = pathlib.Path(__file__).resolve().parent.parent
MACAO_NOTA = [' (Macao area price)', ' (precio de la zona de Macao)'] + [x['mac'] for x in ID.T.values()]
DREAMS = re.compile(r'<li><a href="[^"]*dreams-macao\.html">.*?</li>|<a href="[^"]*dreams-macao\.html">[^<]*</a>[^<|]*', re.S)
ROW = re.compile(r'<tr\b.*?</tr>', re.S)
MAR = re.compile(r'href="(?:snorkel|party-boat)')
HRL = re.compile(r'(<a href="[^"]*hard-rock[^"]*">[^<]*</a>)([^<|]*)')

def lang(n): return n.split('/')[0] if '/' in n else 'en'

def sin_extra(s, d):
    """quita el transporte y el precio de 4 o más; deja el precio por persona"""
    for x in (' ' + d['TR'], ' ' + d['F'], ' ' + d['K']): s = s.replace(x, '')
    return s.replace(d['S'], '$75')

def propia(s, d):
    """página del Hard Rock"""
    guard = []
    def g(m): guard.append(m.group(0)); return f'\x00{len(guard) - 1}\x00'
    s = sin_extra(DREAMS.sub(g, s), d)
    for x in MACAO_NOTA: s = s.replace(x, '')
    s = re.sub(r'\$85(?![\d.])', '$75', s).replace('$42.50', '$37.50').replace('"price": "85"', '"price": "75"').replace('"price": "42.5', '"price": "37.5')
    s = ROW.sub(lambda m: m.group(0).replace('$75', '$65') if MAR.search(m.group(0)) else m.group(0), s)
    return re.sub('\x00(\\d+)\x00', lambda m: guard[int(m.group(1))], s)

def compartida(n, s, d):
    # listas "Hard Rock · 6:45 AM · precio" y filas de tabla con enlace al Hard Rock
    s = HRL.sub(lambda m: m.group(1) + re.sub(r'\$85(?![\d.])', '$75', sin_extra(m.group(2), d)), s)
    s = ROW.sub(lambda m: re.sub(r'\$85(?![\d.])', '$75', sin_extra(m.group(0), d)) if re.search(r'<a href="[^"]*hard-rock', m.group(0)) and 'dreams-macao' not in m.group(0) else m.group(0), s)
    s = s.replace('<td>Hard Rock, Dreams Macao · $85', '<td>Hard Rock · $75; Dreams Macao · $85').replace('Macao (Hard Rock, Dreams Macao)', 'Macao (Dreams Macao)')
    b = n.split('/')[-1]
    if re.search(r'macao-hotels|hoteles-de-macao', b) and not re.search(r'horse|caballo|buggy', b): s = hub(s, d)
    return s

def hub(s, d):
    """página de zona de Macao: junto al precio de la zona, el del Hard Rock"""
    mar = lambda x: '$65' if x == '75' else '$75'
    pre = r'((?:<b>|<td>))\$(75|85)((?: (?:' + d['P'] + r'))?)((?: ' + re.escape(d['TR']) + ' ' + re.escape(d['F']) + r')?)(?![^<]{0,120}\(Hard Rock)(?=[ <·])'
    def f(m):
        i = s.rfind('<tr>', 0, m.start()); fila = s[i:m.start()] if i > s.rfind('</tr>', 0, m.start()) else ''
        if re.search(r'horse|caballo|hard-rock|dreams-macao', fila): return m.group(0)
        return m.group(0) + f' (Hard Rock: {"$75" if m.group(4) else mar(m.group(2))})'
    return re.sub(pre, f, s)

def arregla(n, s):
    d = SM.L[lang(n)]
    if 'hard-rock' in n: return s if re.search(r'horse|caballo|buggy', n) else propia(s, d)
    return compartida(n, s, d)

def main(check):
    bad, hr = [], 0
    for f in sorted(list(R.glob('*.html')) + [p for l in ('es', 'fr', 'de', 'pt', 'it', 'pl') for p in (R / l).glob('*.html')]):
        n = f.relative_to(R).as_posix(); s = f.read_text(encoding='utf-8')
        if 'ard Rock' not in s: continue
        t = arregla(n, s); hr += 'hard-rock' in n
        if t != s:
            if check: bad.append(n)
            else: f.write_text(t, encoding='utf-8')
    ll = (R / 'llms.txt').read_text(encoding='utf-8')
    for i, x in enumerate(ll.split('\n'), 1):
        if 'Hard Rock' in x and (re.search(r'\$85|\$60(?! for kids 5 to 8)|\$42\.50|Macao \(Hard Rock|Dreams Macao, Hard Rock', x) or re.search(r'(?i)(snorkel|party boat).*\$75', x)): bad.append(f'llms.txt:{i}')
    a = (R / 'app.js').read_text(encoding='utf-8')
    if 'NORMAL_RX = / (riu (palace )?macao|hard ?rock) /' not in a: bad.append('app.js: el Hard Rock vuelve a llevar precio de zona lejana')
    if hr < 31: bad.append(f'solo {hr} páginas del Hard Rock')
    if bad and check: print('MAL: Hard Rock con precio de Macao en', len(bad), bad[:12]); sys.exit(1)
    print('OK Hard Rock a precio normal:', hr, 'páginas propias', bad or '')
if __name__ == '__main__': main('--check' in sys.argv)
