#!/usr/bin/env python3
"""22-dic-2026 (Carlos por voz, confirmado): Saona clásica desde Macao (Dreams Macao; RIU Palace Macao y, desde el 26-dic, Hard Rock NO)
con 1 a 3 personas = $75 por adulto / $37.50 niño 5-8 (niño = SUPUESTO nuestro) + $60 de transporte por reserva
($30 ida + $30 vuelta). 4 o más = $85 / $42.50 sin transporte. Catalina, Santo Domingo y Saona VIP desde Macao sin cambio.
Mismo cálculo que el checkout (app.js mcTotal, Make 7556085 v7) y Sofía (pricing.js esMacao).
Uso: python3 tools/saona_macao_22dic.py [--check]"""
import re, glob, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = {
 'en': dict(P=r'per adult', TR='+ $60 transport per booking', F='(4+ people: $85)', K='(4+ people: $42.50)', S='$75 + $60 transport', R='1–3 people',
            N=' Saona from Macao with 1 to 3 people: $75 per adult + $60 transport per booking.'),
 'es': dict(P=r'por adulto', TR='+ $60 de transporte por reserva', F='(4 o más personas: $85)', K='(4 o más personas: $42.50)', S='$75 + $60 de transporte', R='1–3 personas',
            N=' Saona desde Macao con 1 a 3 personas: $75 por adulto + $60 de transporte por reserva.'),
 'fr': dict(P=r'par adulte', TR='+ $60 de transport par réservation', F='(4 personnes ou plus : $85)', K='(4 personnes ou plus : $42.50)', S='$75 + $60 de transport', R='1–3 personnes',
            N=' Saona depuis Macao de 1 à 3 personnes : $75 par adulte + $60 de transport par réservation.'),
 'pt': dict(P=r'por adulto', TR='+ $60 de transporte por reserva', F='(4 ou mais pessoas: $85)', K='(4 ou mais pessoas: $42.50)', S='$75 + $60 de transporte', R='1–3 pessoas',
            N=' Saona saindo de Macao com 1 a 3 pessoas: $75 por adulto + $60 de transporte por reserva.'),
 'de': dict(P=r'pro Erwachsenem', TR='+ $60 Transport pro Buchung', F='(ab 4 Personen: $85)', K='(ab 4 Personen: $42.50)', S='$75 + $60 Transport', R='1–3 Personen',
            N=' Saona ab Macao mit 1 bis 3 Personen: $75 pro Erwachsenem + $60 Transport pro Buchung.'),
 'it': dict(P=r'per adulto|a persona', TR='+ $60 di trasporto per prenotazione', F='(4 o più persone: $85)', K='(4 o più persone: $42.50)', S='$75 + $60 di trasporto', R='1–3 persone',
            N=' Saona da Macao con 1–3 persone: $75 per adulto + $60 di trasporto per prenotazione.'),
 'pl': dict(P=r'za osobę dorosłą|za osobę', TR='+ $60 za transport na rezerwację', F='(4 lub więcej osób: $85)', K='(4 lub więcej osób: $42.50)', S='$75 + $60 za transport', R='1–3 osoby',
            N=' Saona z Macao dla 1–3 osób: $75 za osobę dorosłą + $60 za transport na rezerwację.'),
}
ISL = re.compile(r'saona|catalina|santo.?domingo|domingo|buggy|snorkel|party|caballo|horse|cheval|pferd|cavall|cavalo|koń|konn', re.I)
DEDIC = re.compile(r'(saona|isla-saona).*dreams-macao')
HUB = re.compile(r'(tours-from|excursiones-desde)-(dreams-macao|macao-hotels|hoteles-de-macao)')
SENT = [  # frases generales (tools/macao_85_19dic.py TXT) que dicen "Macao $85 desde 2" para Saona y Catalina
 ('en', 'from Macao, Cap Cana and Uvero Alto, <b>$85 (Uvero Alto: $90; Cap Cana minimum 4 people)</b>.'),
 ('es', 'desde Macao, Cap Cana y Uvero Alto, <b>$85 (Uvero Alto: $90) (mínimo 4 en Cap Cana, desde 2 en Macao y Uvero Alto)</b>.'),
 ('de', '(Cap Cana mindestens 4, Macao und Uvero Alto ab 2) ab Macao, Cap Cana und Uvero Alto.'),
 ('fr', '(Cap Cana minimum 4 ; Macao et Uvero Alto dès 2) depuis Macao, Cap Cana et Uvero Alto.'),
 ('it', '(Cap Cana minimo 4; Macao e Uvero Alto da 2) da Macao, Cap Cana e Uvero Alto.'),
 ('pl', '(Cap Cana minimum 4, Macao i Uvero Alto od 2) z Macao, Cap Cana i Uvero Alto.'),
 ('pt', '(Cap Cana mínimo 4; Macao e Uvero Alto a partir de 2) saindo de Macao, Cap Cana e Uvero Alto.'),
 ('pt', 'Saindo de Macao, Cap Cana e Uvero Alto custam $85 por adulto mínimo 4 em Cap Cana, a partir de 2 em Macao e Uvero Alto.'),
 ('en', 'From Macao, Cap Cana and Uvero Alto they are $85 per adult minimum 4 in Cap Cana, from 2 in Macao and Uvero Alto.'),
 ('es', 'Desde Macao, Cap Cana y Uvero Alto cuestan $85 por adulto mínimo 4 en Cap Cana, desde 2 en Macao y Uvero Alto.'),
 ('de', 'Ab Macao, Cap Cana und Uvero Alto kosten sie $85 pro Erwachsenem mindestens 4 in Cap Cana, ab 2 in Macao und Uvero Alto.'),
 ('fr', 'Depuis Macao, Cap Cana et Uvero Alto, elles coûtent $85 par adulte minimum 4 à Cap Cana, dès 2 à Macao et Uvero Alto.'),
 ('it', 'Da Macao, Cap Cana e Uvero Alto costano $85 per adulto minimo 4 a Cap Cana, da 2 a Macao e Uvero Alto.'),
 ('pl', 'Z Macao, Cap Cana i Uvero Alto kosztują $85 za osobę dorosłą minimum 4 w Cap Cana, od 2 w Macao i Uvero Alto.'),
]
def lang(n): return n.split('/')[0] if '/' in n and n.split('/')[0] in L else 'en'

def is_saona(s, i, dedic):
    back = s[max(0, i - 600):i]
    hits = list(ISL.finditer(back))
    if not hits: return dedic
    return hits[-1].group(0).lower() == 'saona' and 'vip' not in back[hits[-1].start():].lower()

def fix_prices(s, d, dedic):
    out, last = [], 0
    for m in re.finditer(r'\$85(?![\d.])(\s+(?:' + d['P'] + r'))?|\$42\.50', s):
        if not is_saona(s, m.start(), dedic): continue
        pre = s[max(0, m.start() - 40):m.start()]
        if '$60' in s[m.end():m.end() + 90] or pre.endswith(d['F'][:-4]) or pre.endswith(d['K'][:-7]): continue  # ya aplicado
        if m.group(0) == '$42.50': rep = '$37.50 ' + d['K']
        elif m.group(1): rep = '$75' + m.group(1) + ' ' + d['TR'] + ' ' + d['F']
        else: rep = d['S'] + ' ' + d['F']
        out.append(s[last:m.start()]); out.append(rep); last = m.end()
    out.append(s[last:]); return ''.join(out)

def fix_rows(s, d):
    one = d['R']
    s = re.sub(r'(<th scope="row">Macao</th><td>)\$85(</td><td>)\$42\.50(</td>)', lambda m: f"{m.group(1)}$85 ({one}: {d['S']})" + f"{m.group(2)}$42.50 ({one}: $37.50){m.group(3)}", s)
    s = re.sub(r'(<th scope="row">Macao</th><td>[^<]*AM</td><td>)\$85(</td>)', lambda m: f"{m.group(1)}$85 ({one}: {d['S']}){m.group(2)}", s)
    s = re.sub(r'(<th scope="row">Macao</th><td>Hard Rock · \$75; Dreams Macao · )\$85(</td>)', lambda m: f"{m.group(1)}$85 ({one}: {d['S']}){m.group(2)}", s)
    return s

def apply(n, s):
    """Texto final de una página (ruta relativa n) con la regla; los generadores lo llaman al construir."""
    t = s; d = L[lang(n)]; base = os.path.basename(n)
    if DEDIC.search(base) and 'vip' not in base: t = fix_prices(t, d, True)
    elif HUB.search(base): t = fix_prices(t, d, False)
    if 'saona' in base and 'vip' not in base: t = fix_rows(t, d)
    for lg, a in SENT:
        if a in t and L[lg]['N'] not in t[t.index(a):t.index(a) + len(a) + 200]: t = t.replace(a, a + L[lg]['N'])
    return t

def lbl(out, p, lg):
    """Precio en las listas de hoteles: Macao = '$75 + $60 de transporte (4+: $85)'."""
    return (L[lg]['S'] + ' ' + L[lg]['F']) if is_mc(out) and p == '85' else '$' + p

def is_mc(n): return bool(DEDIC.search(os.path.basename(n)) or HUB.search(os.path.basename(n)))
def mc_row_ok(cell): return cell.startswith('$75') and '$60' in cell and '$85' in cell

def run(check):
    bad = []
    for f in sorted(glob.glob(os.path.join(ROOT, '**/*.html'), recursive=True)):
        n = os.path.relpath(f, ROOT)
        if n.startswith('flight') or 'hard-rock' in n: continue  # 26-dic: Hard Rock = precio normal
        s = open(f, encoding='utf-8').read(); t = apply(n, s)
        if t != s:
            if check: bad.append(n)
            else: open(f, 'w', encoding='utf-8').write(t)
    if check:
        if bad: print('MAL: Saona desde Macao sin la regla $75 + $60 (<4) en', len(bad), 'págs:', bad[:10]); sys.exit(1)
        print('OK Saona Macao $75 + $60 transporte (<4), 4+ $85')
    else: print('hecho')

if __name__ == '__main__': run('--check' in sys.argv)
