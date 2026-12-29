#!/usr/bin/env python3
"""19-dic (Carlos 3:29 AM RD "Ponlo 85"): Saona, Catalina y Santo Domingo desde Macao
(Dreams Macao; Hard Rock ya no desde el 26-dic) = $85 por adulto / $42.50 niño 5-8, como cobra
el checkout (ZONE85 en app.js) y PRECIOS-Y-REGLAS.md. El caballo de Macao NO cambia ($75).
Uso: python3 tools/macao_85_19dic.py [--check]"""
import re, glob, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HORSE = r'horse|caballo|cheval|pferd|reit|cavall|cavalo|konn|konie|jazd'
ISL = r'saona|catalina|santo.?domingo|domingo'
# Riu Palace Macao NO: está en el complejo Riu (Arena Gorda), recogida 7:25 con Bávaro, $75.
MAC_PAGE = re.compile(r'(dreams-macao|macao-hotels|hoteles-de-macao)')

def macao_page(n):
    # 22-dic: Party Boat y Snorkel desde Macao = $75 / niño $37.50 (Carlos 22-dic, +$10 zona lejana); no son Saona $85.
    return MAC_PAGE.search(n) and not re.search(HORSE, n) and not re.search(r'party-boat|snorkel', n)

def fix_page(s):
    out, last = [], 0
    for m in re.finditer(r'\$75(?![\d.])|\$37\.50|"price": "75"|"price": "37\.5"', s):
        back = s[max(0, m.start() - 600):m.start()].lower()
        hs = [x.end() for x in re.finditer(HORSE, back)]
        ii = [x.end() for x in re.finditer(ISL, back)]
        if hs and (not ii or hs[-1] > ii[-1]):
            continue
        # 23-dic: en la tabla de tours, la fila de snorkel y la de Party Boat desde Macao son $75 (tools/precio_hoteles_lejanos_23dic.py).
        tr = s.rfind('<tr>', 0, m.start())
        if tr > s.rfind('</tr>', 0, m.start()) and re.search(r'href="[^"]*(snorkel|party-boat)', s[tr:m.start()]):
            continue
        if tr > s.rfind('</tr>', 0, m.start()) and 'Hard Rock' in s[tr:m.start()] and 'Dreams Macao' not in s[tr:m.start()]:
            continue  # 26-dic: fila del Hard Rock = precio normal
        # 22-dic: Saona desde Macao con 1–3 pers. = $75 + $60 de transporte (tools/saona_macao_22dic.py); no es Macao a $75.
        if '$60' in s[m.end():m.end() + 90] or s[m.end():m.end() + 3] == ' (4' or s[m.end():m.end() + 3] == ' (a':
            continue
        if s.rfind('<!--pb29-->', 0, m.start()) > s.rfind('<!--/pb29-->', 0, m.start()): continue  # 29-dic: línea del Party Boat del hotel ($75)
        if s[:m.start()].endswith('(Hard Rock: '): continue  # 26-dic: Hard Rock = precio normal
        rep = {'$75': '$85', '$37.50': '$42.50', '"price": "75"': '"price": "85"', '"price": "37.5"': '"price": "42.5"'}[m.group(0)]
        out.append(s[last:m.start()]); out.append(rep); last = m.end()
    out.append(s[last:]); return ''.join(out)

ROWS = [
    # tabla de precio por zona: Macao | adulto | niño
    (re.compile(r'(<th scope="row">Macao</th><td>)\$75(</td><td>)\$37\.50(</td>)'), r'\g<1>$85\g<2>$42.50\g<3>'),
    # tabla de recogida por zona: Macao | hora | precio
    (re.compile(r'(<th scope="row">Macao</th><td>[^<]*AM</td><td>)\$75(</td>)'), r'\g<1>$85\g<2>'),
    # tabla por hotel: hotel | Macao | hora | precio
    (re.compile(r'(<td>Macao</td><td>[^<]*AM</td><td>)\$75(</td>)'), r'\g<1>$85\g<2>'),
]

TXT = [
 ('From Punta Cana, Bávaro, Cabeza de Toro and Macao it is <b>$75 per adult</b>; from Cap Cana and Uvero Alto, <b>$85 (Uvero Alto: $90) with a minimum of 4 people</b>.',
  'From Punta Cana, Bávaro and Cabeza de Toro it is <b>$75 per adult</b>; from Macao, Cap Cana and Uvero Alto, <b>$85 (Uvero Alto: $90; Cap Cana minimum 4 people)</b>.'),
 ('Desde Punta Cana, Bávaro, Cabeza de Toro y Macao son <b>$75 por adulto</b>; desde Cap Cana y Uvero Alto, <b>$85 (Uvero Alto: $90) (mínimo 4 en Cap Cana, desde 2 en Uvero Alto)</b>.',
  'Desde Punta Cana, Bávaro y Cabeza de Toro son <b>$75 por adulto</b>; desde Macao, Cap Cana y Uvero Alto, <b>$85 (Uvero Alto: $90) (mínimo 4 en Cap Cana, desde 2 en Macao y Uvero Alto)</b>.'),
 ('$75 pro Erwachsenem ab Bávaro, Cabeza de Toro, Macao und Punta Cana und $85 (Uvero Alto: $90) (Cap Cana mindestens 4, Uvero Alto ab 2) ab Cap Cana und Uvero Alto',
  '$75 pro Erwachsenem ab Bávaro, Cabeza de Toro und Punta Cana und $85 (Uvero Alto: $90) (Cap Cana mindestens 4, Macao und Uvero Alto ab 2) ab Macao, Cap Cana und Uvero Alto'),
 ('$75 par adulte depuis Bávaro, Cabeza de Toro, Macao et Punta Cana, et $85 (Uvero Alto: $90) (Cap Cana minimum 4 ; Uvero Alto dès 2) depuis Cap Cana et Uvero Alto',
  '$75 par adulte depuis Bávaro, Cabeza de Toro et Punta Cana, et $85 (Uvero Alto: $90) (Cap Cana minimum 4 ; Macao et Uvero Alto dès 2) depuis Macao, Cap Cana et Uvero Alto'),
 ('$75 per adulto da Bávaro, Cabeza de Toro, Macao e Punta Cana, e $85 (Uvero Alto: $90) (Cap Cana minimo 4; Uvero Alto da 2) da Cap Cana e Uvero Alto',
  '$75 per adulto da Bávaro, Cabeza de Toro e Punta Cana, e $85 (Uvero Alto: $90) (Cap Cana minimo 4; Macao e Uvero Alto da 2) da Macao, Cap Cana e Uvero Alto'),
 ('$75 za osobę dorosłą z Bávaro, Cabeza de Toro, Macao i Punta Cana oraz $85 (Uvero Alto: $90) (Cap Cana minimum 4, Uvero Alto od 2) z Cap Cana i Uvero Alto',
  '$75 za osobę dorosłą z Bávaro, Cabeza de Toro i Punta Cana oraz $85 (Uvero Alto: $90) (Cap Cana minimum 4, Macao i Uvero Alto od 2) z Macao, Cap Cana i Uvero Alto'),
 ('$75 por adulto saindo de Bávaro, Cabeza de Toro, Macao e Punta Cana, e $85 (Uvero Alto: $90) (Cap Cana mínimo 4; Uvero Alto a partir de 2) saindo de Cap Cana e Uvero Alto',
  '$75 por adulto saindo de Bávaro, Cabeza de Toro e Punta Cana, e $85 (Uvero Alto: $90) (Cap Cana mínimo 4; Macao e Uvero Alto a partir de 2) saindo de Macao, Cap Cana e Uvero Alto'),
 ('$37.50 from Punta Cana, Bávaro, Cabeza de Toro and Macao, and $42.50 (Uvero Alto: $52.50) from Cap Cana and Uvero Alto.',
  '$37.50 from Punta Cana, Bávaro and Cabeza de Toro, and $42.50 (Uvero Alto: $52.50) from Macao, Cap Cana and Uvero Alto.'),
 ('$37.50 desde Punta Cana, Bávaro, Cabeza de Toro y Macao, y $42.50 (Uvero Alto: $52.50) desde Cap Cana y Uvero Alto.',
  '$37.50 desde Punta Cana, Bávaro y Cabeza de Toro, y $42.50 (Uvero Alto: $52.50) desde Macao, Cap Cana y Uvero Alto.'),
 ('From Cap Cana and Uvero Alto they are $85 per adult minimum 4 in Cap Cana, from 2 in Uvero Alto.',
  'From Macao, Cap Cana and Uvero Alto they are $85 per adult minimum 4 in Cap Cana, from 2 in Macao and Uvero Alto.'),
 ('Desde Cap Cana y Uvero Alto cuestan $85 por adulto mínimo 4 en Cap Cana, desde 2 en Uvero Alto.',
  'Desde Macao, Cap Cana y Uvero Alto cuestan $85 por adulto mínimo 4 en Cap Cana, desde 2 en Macao y Uvero Alto.'),
 ('Ab Cap Cana und Uvero Alto kosten sie $85 pro Erwachsenem mindestens 4 in Cap Cana, ab 2 in Uvero Alto.',
  'Ab Macao, Cap Cana und Uvero Alto kosten sie $85 pro Erwachsenem mindestens 4 in Cap Cana, ab 2 in Macao und Uvero Alto.'),
 ('Depuis Cap Cana et Uvero Alto, elles coûtent $85 par adulte minimum 4 à Cap Cana, dès 2 à Uvero Alto.',
  'Depuis Macao, Cap Cana et Uvero Alto, elles coûtent $85 par adulte minimum 4 à Cap Cana, dès 2 à Macao et Uvero Alto.'),
 ('Da Cap Cana e Uvero Alto costano $85 per adulto minimo 4 a Cap Cana, da 2 a Uvero Alto.',
  'Da Macao, Cap Cana e Uvero Alto costano $85 per adulto minimo 4 a Cap Cana, da 2 a Macao e Uvero Alto.'),
 ('Z Cap Cana i Uvero Alto kosztują $85 za osobę dorosłą minimum 4 w Cap Cana, od 2 w Uvero Alto.',
  'Z Macao, Cap Cana i Uvero Alto kosztują $85 za osobę dorosłą minimum 4 w Cap Cana, od 2 w Macao i Uvero Alto.'),
 ('Saindo de Cap Cana e Uvero Alto custam $85 por adulto mínimo 4 em Cap Cana, a partir de 2 em Uvero Alto.',
  'Saindo de Macao, Cap Cana e Uvero Alto custam $85 por adulto mínimo 4 em Cap Cana, a partir de 2 em Macao e Uvero Alto.'),
]

def run(check):
    bad = []
    for f in sorted(glob.glob(os.path.join(ROOT, '**/*.html'), recursive=True)):
        n = os.path.relpath(f, ROOT)
        if re.search(HORSE, n) or n.startswith('flight') or 'hard-rock' in n: continue  # 26-dic: Hard Rock = precio normal
        s = open(f, encoding='utf-8').read(); t = s
        if macao_page(n): t = fix_page(t)
        for rx, rp in ROWS: t = rx.sub(lambda m: m.group(0) if 'Hard Rock' in t[t.rfind('<tr', 0, m.start()):m.start()] else m.expand(rp), t)
        for a, b in TXT: t = t.replace(a, b)
        if t != s:
            if check: bad.append(n)
            else: open(f, 'w', encoding='utf-8').write(t)
    if check:
        if bad: print('MAL: Macao aún a $75 en', len(bad), 'págs:', bad[:10]); sys.exit(1)
        print('OK Macao $85 (Saona/Catalina/Sto Dgo)')
    else: print('hecho')

run('--check' in sys.argv)
