#!/usr/bin/env python3
"""23-dic: Saona desde Uvero Alto cuesta $90 por adulto para 2–3 personas ($85 desde 4). El checkout ya lo cobra así.

La tabla "Hotel · Recogida Saona · Precio" de las páginas de zona y de cadena decía "$85 desde 2 personas" en 14 de
15 hoteles, y las páginas de dónde reservar, por país, con niños y Saona o Catalina decían "$85, desde 2 en Uvero".
Mira TODAS las filas, no solo la primera. En saona-island y las páginas de precio cambia SOLO la cifra (23-dic noche:
un precio que no coincide con el cobro pesa más que la medición): adulto $90 y niño $52.50 con 2–3 personas.
Uso: python3 tools/uvero_saona_90_tablas_23dic.py [--check]
"""
import pathlib, re, sys
R = pathlib.Path(__file__).resolve().parent.parent
CHECK = '--check' in sys.argv
LANGS = ['en', 'es', 'fr', 'de', 'pt', 'it', 'pl']
MAIN = re.compile(r'^(saona-island|saona-island-price|isla-saona-precio)\.html$')

# "desde 2 [en Macao y] Uvero Alto" -> con el $90 dicho
TWO = {
    'en': (r', from 2 in Uvero Alto', '; from Uvero Alto, $90 for 2 or 3 people'),
    'es': (r', desde 2 en Uvero Alto', '; desde Uvero Alto, $90 para 2 o 3 personas'),
    'fr': (r', dès 2 à Uvero Alto', ' ; depuis Uvero Alto, 90 $ pour 2 ou 3 personnes'),
    'de': (r', ab 2 in Uvero Alto', '; ab Uvero Alto 90 $ bei 2 oder 3 Personen'),
    'pt': (r', a partir de 2 em Uvero Alto', '; saindo de Uvero Alto, US$ 90 para 2 ou 3 pessoas'),
    'it': (r', da 2 a Uvero Alto', '; da Uvero Alto 90 $ per 2 o 3 persone'),
    'pl': (r', od 2 w Uvero Alto', '; z Uvero Alto 90 $ przy 2 lub 3 osobach'),
}
# Saona o Catalina: el $85 vale para Catalina; Saona desde Uvero con 2–3 = $90
BOTH = {
    'en': (r', from 2 in Macao and Uvero Alto', '; Saona from Uvero Alto is $90 for 2 or 3 people'),
    'es': (r', desde 2 en Macao y Uvero Alto', '; Saona desde Uvero Alto cuesta $90 para 2 o 3 personas'),
    'fr': (r', dès 2 à Macao et Uvero Alto', ' ; Saona depuis Uvero Alto coûte 90 $ pour 2 ou 3 personnes'),
    'de': (r', ab 2 in Macao und Uvero Alto', '; Saona ab Uvero Alto kostet 90 $ bei 2 oder 3 Personen'),
    'pt': (r', a partir de 2 em Macao e Uvero Alto', '; Saona saindo de Uvero Alto custa US$ 90 para 2 ou 3 pessoas'),
    'it': (r', da 2 a Macao e Uvero Alto', '; Saona da Uvero Alto costa 90 $ per 2 o 3 persone'),
    'pl': (r', od 2 w Macao i Uvero Alto', '; Saona z Uvero Alto kosztuje 90 $ przy 2 lub 3 osobach'),
}
# Con niños: "85 $ desde Cap Cana y Uvero Alto" sin decir el $90
KIDS = {
    'fr': (r'(85 \$ depuis Cap Cana et Uvero Alto)(?! \()', r'\1 (90 $ depuis Uvero Alto pour 2 ou 3 personnes)'),
    'de': (r'(85 \$ ab Cap Cana und Uvero Alto)(?! \()', r'\1 (90 $ ab Uvero Alto bei 2 oder 3 Personen)'),
    'pt': (r'(US\$ 85 de Cap Cana e Uvero Alto)(?! \()', r'\1 (US$ 90 de Uvero Alto para 2 ou 3 pessoas)'),
    'it': (r'(85 \$ da Cap Cana e Uvero Alto)(?! \()', r'\1 (90 $ da Uvero Alto per 2 o 3 persone)'),
    'pl': (r'(85 USD z Cap Cana i Uvero Alto)(?! \()', r'\1 (90 USD z Uvero Alto przy 2 lub 3 osobach)'),
}
TABLE = re.compile(r'<table.*?</table>', re.S)
TR = re.compile(r'<tr.*?</tr>', re.S)
FROM2 = re.compile(r'\$85(?=[^<]*· (?:from|desde|dès|à partir de|ab|a partir de|da|od) 2\b)')

# saona-island y páginas de precio: solo la cifra
NOTE = {  # nombre de la oferta de $85 / $42.50 en los datos para buscadores
    'en': '(from 4 people; Uvero Alto with 2 or 3 people: {})',
    'es': '(desde 4 personas; Uvero Alto con 2 o 3 personas: {})',
    'fr': '(dès 4 personnes ; Uvero Alto à 2 ou 3 personnes : {})',
    'de': '(ab 4 Personen; Uvero Alto bei 2 oder 3 Personen: {})',
    'pt': '(a partir de 4 pessoas; Uvero Alto com 2 ou 3 pessoas: {})',
    'it': '(da 4 persone; Uvero Alto con 2 o 3 persone: {})',
    'pl': '(od 4 osób; Uvero Alto przy 2 lub 3 osobach: {})',
}
OFFER = re.compile(r'("name": "[^"]*Uvero Alto) \([^"]*\)(", "price": "(85|42\.50)")')
UV_ROW = re.compile(r'(<th scope="row">Uvero Alto[^<]*</th><td>\$90[^<]*</td><td>)\$42\.50')
CC_ROW = re.compile(r'(<th scope="row">Cap Cana[^<]*</th><td>\$85[^<]*</td><td>)\$52\.50')

def fix_rows(s, lang):
    s = UV_ROW.sub(r'\1$52.50', s)
    s = CC_ROW.sub(r'\1$42.50', s)
    return OFFER.sub(lambda m: m.group(1) + ' ' + NOTE[lang].format('$90' if m.group(3) == '85' else '$52.50') + m.group(2), s)

def fix_main(s, lang):
    s = s.replace('Uvero Alto ($85, ', 'Uvero Alto ($90, ')
    s = re.sub(r'(\$85 \(Uvero Alto: \$90\)[^<"$]*\$42\.50)(?! \(Uvero)', r'\1 (Uvero Alto: $52.50)', s)
    s = s.replace('Cap Cana y Uvero Alto: $85, mínimo', 'Cap Cana y Uvero Alto: $85 (Uvero Alto: $90), mínimo')
    s = s.replace('Cap Cana et Uvero Alto : 85 $ adulte / 42,50 $ enfant', 'Cap Cana et Uvero Alto : 85 $ (Uvero Alto : 90 $) adulte / 42,50 $ (Uvero Alto : 52,50 $) enfant')
    s = s.replace('Cap Cana e Uvero Alto: US$ 85 adulto / US$ 42,50 criança', 'Cap Cana e Uvero Alto: US$ 85 (Uvero Alto: US$ 90) adulto / US$ 42,50 (Uvero Alto: US$ 52,50) criança')
    return fix_rows(s, lang)

def hotel_table(t):
    """Tabla de hoteles cuyo precio es el de Saona (la cabecera nombra Saona)."""
    head = TR.search(t)
    return bool(head and '<th' in head.group(0) and 'Saona' in head.group(0))

def fix(s, lang, name):
    s = TABLE.sub(lambda m: FROM2.sub('$90', m.group(0)) if hotel_table(m.group(0)) else m.group(0), s)
    if re.search(r'saona|where-to-book|donde-reservar', name):
        for d in (TWO, BOTH, KIDS):
            if lang in d: s = re.sub(d[lang][0], d[lang][1], s)
    return fix_rows(s, lang) if 'saona' in name and 'catalina' not in name else s

bad, n, rows = [], 0, 0
for lang in LANGS:
    for p in sorted((R if lang == 'en' else R / lang).glob('*.html')):
        main = MAIN.match(p.name)
        s = p.read_text(encoding='utf-8'); t = fix_main(s, lang) if main else fix(s, lang, p.name)
        if main and CHECK and ('$90' not in t or t.count('Uvero Alto (') < 2): bad.append(p.relative_to(R).as_posix() + ': falta el $90 de Uvero Alto')
        for tb in TABLE.findall(t):
            if hotel_table(tb): rows += len(re.findall(r'\$90[^<]*· ', tb))
        if t == s: continue
        n += 1
        if CHECK: bad.append(p.relative_to(R).as_posix() + ': Saona desde Uvero Alto con $85 para 2 personas')
        else: p.write_text(t, encoding='utf-8')
if CHECK and rows < 15 * len(LANGS): bad.append(f'solo {rows} filas de Uvero con $90 (se esperaban al menos {15 * len(LANGS)})')
if bad: print('\n'.join(bad[:40]), f'\nFALLA ({len(bad)})'); sys.exit(1)
print(f'OK Saona desde Uvero $90 en {rows} filas' if CHECK else f'páginas cambiadas: {n}, filas con $90: {rows}')
