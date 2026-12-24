#!/usr/bin/env python3
"""24-dic: Saona VIP ofrecida justo después del botón de la clásica en las páginas "Saona desde tu hotel" (EN, ES).

Solo hoteles de precio normal ($75, Bávaro y Punta Cana): ahí la VIP cuesta $120. Uvero Alto, Cap Cana y Macao no
(otro precio u otra forma de reservar). Datos de saona-vip.html: lancha todo el día, unas 18 personas, 4 playas,
cerveza y cócteles incluidos. No dice hora: la de la VIP la confirma el proveedor.
También: Party Boat y snorkel los primeros en "otro día libre" de la página de gracias (EN, ES).
Uso: python3 tools/vip_junto_a_clasica_24dic.py [--check]
"""
import pathlib, re, sys
R = pathlib.Path(__file__).resolve().parent.parent
CHECK = '--check' in sys.argv
T = {
    'en': ('Prefer a smaller group?', 'Saona Island VIP · $120 per adult', 'speedboat all day, about 18 people, 4 beaches instead of 1, beer and cocktails included.'),
    'es': ('¿Prefieres un grupo más pequeño?', 'Isla Saona VIP · $120 por adulto', 'lancha todo el día, unas 18 personas, 4 playas en vez de 1, con cerveza y cócteles incluidos.'),
}
SECOND = {
    'thanks.html': '<li data-2t="1"><a href="party-boat.html">Hip hop party boat</a> (adults 18+): catamaran, open bar and a swim, $65 per adult.</li>'
                   '<li data-2t="1"><a href="snorkeling-punta-cana.html">Snorkeling</a>: reef and natural pool in 3 hours, $65 per adult, $32.50 kids 2–12 (family boat at 12 PM).</li>',
    'es/thanks.html': '<li data-2t="1"><a href="party-boat.html">Party boat hip hop</a> (solo adultos 18+): catamarán, open bar y baño en el mar, $65 por adulto.</li>'
                      '<li data-2t="1"><a href="snorkeling-punta-cana.html">Snorkel</a>: arrecife y piscina natural en 3 horas, $65 por adulto, $32.50 niños de 2 a 12 (barco familiar a las 12 PM).</li>',
}
FAR = {'thanks.html': ' From Uvero Alto, Cap Cana and Macao the party boat and snorkeling are $75 per adult; snorkeling, $37.50 kids.',
       'es/thanks.html': ' Desde Uvero Alto, Cap Cana y Macao el party boat y el snorkel cuestan $75 por adulto; snorkel niños, $37.50.'}
OLD = re.compile(r'<!--vipalt-->.*?<!--/vipalt-->', re.S)
HOTEL = re.compile(r'href="saona-island\.html\?hotel=([^"#&]+)[^"]*#bk-side"')

def page(s, lang):
    s = OLD.sub('', s)
    row = re.search(r'<th scope="row">(?:Price per adult|Precio por adulto)</th><td>\$75</td>', s)
    h = HOTEL.search(s)
    if not (row and h and 'class="top-cta"' in s): return s, 0
    a, b, c = T[lang]
    block = (f'<!--vipalt--><p class="vip-alt">{a} <a href="saona-vip.html?hotel={h.group(1)}#bk-side"><b>{b}</b></a>: {c}</p><!--/vipalt-->')
    i = s.index('</p>', s.index('class="top-cta"')) + 4
    return s[:i] + block + s[i:], 1

def thanks(s, f):
    s = re.sub(r'<li data-2t="1">.*?</li>|<p data-2t="1">.*?</p>', '', s)
    k = s.index('<ul><li><a href="catalina-island.html">') + 4
    s = s[:k] + SECOND[f] + s[k:]
    e = s.index('</ul>', k) + 5
    return s[:e] + f'<p data-2t="1">{FAR[f].strip()}</p>' + s[e:]

files = [(p, 'en') for p in sorted(R.glob('saona-island-from-*.html'))] + [(R / 'saona-from-vista-cana.html', 'en')] + [(p, 'es') for p in sorted((R / 'es').glob('isla-saona-desde-*.html'))]
bad, n, ch = [], 0, 0
for p, lang in files:
    s = p.read_text(encoding='utf-8'); t, k = page(s, lang); n += k
    if t != s:
        ch += 1
        if CHECK: bad.append(p.relative_to(R).as_posix() + ': falta la VIP junto a la clásica (o sobra)')
        else: p.write_text(t, encoding='utf-8')
for f in SECOND:
    p = R / f; s = p.read_text(encoding='utf-8'); t = thanks(s, f)
    if t != s:
        ch += 1
        if CHECK: bad.append(f + ': falta Party Boat y snorkel primero')
        else: p.write_text(t, encoding='utf-8')
if CHECK and n < 80: bad.append(f'solo {n} páginas con la VIP')
if bad: print('\n'.join(bad[:30]), f'\nFALLA ({len(bad)})'); sys.exit(1)
print(f'OK VIP junto a la clásica en {n} páginas' + ('' if CHECK else f', cambiadas {ch}'))
