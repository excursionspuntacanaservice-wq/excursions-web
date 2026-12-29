#!/usr/bin/env python3
"""29-dic: las páginas "todas las excursiones desde <hotel>" muestran también los delfines y enlazan el Party Boat de ese hotel.

Dato: son el 36 % de las llegadas de ChatGPT (antes 18 %); la tabla tenía 7 tours y faltaban los delfines, y 46 hoteles × 2 idiomas no enlazaban su
página de Party Boat. Solo añade: fila de delfines en 7 idiomas ($120, igual que dolphin-explorer.html), delfines en la 1.ª pregunta y su schema, y en EN/ES
una línea bajo la tabla con el Party Boat del hotel. La hora de delfines sale de PK.dlf (app.js), la misma del formulario; si el hotel no está con su
propio nombre en esa tabla, se dice que se confirma por WhatsApp. Título y H1 no cambian. Medir 9-ene: llegadas de ChatGPT a estas páginas (base 20 de 56 en 3 días).
Uso: python3 tools/todos_los_tours_29dic.py [--check]"""
import html, json, pathlib, re, sys, unicodedata
R = pathlib.Path(__file__).resolve().parent.parent
APP = (R / 'app.js').read_text(encoding='utf-8')
PK = json.loads(re.search(r'PK\.dlf = (\[\[.*?\]\]);', APP).group(1))
# complejos con varias horas en la tabla: rango; hoteles que solo coinciden con el nombre de la cadena: sin hora
RANGO = {'bahia-principe': (('8:05', '8:10'), ('10:05', '10:10'), ('12:35', '12:40')), 'grand-palladium': (('7:50', '8:05'), ('9:50', '10:05'), ('12:20', '12:35'))}
SIN = {'iberostar-selection-bavaro', 'riu-palace-macao', 'royalton-splash-punta-cana', 'hideaway-at-royalton-punta-cana'}
L = {'en': dict(d='', g='tours-from-{}.html', n='Swimming with dolphins', s=('early', 'mid-morning', 'midday'), p='$120 per person · Dolphin Explorer', w='confirmed on WhatsApp', a='horseback riding and dune buggy. All', b='horseback riding, dune buggy and swimming with dolphins. All'),
     'es': dict(d='es/', g='excursiones-desde-{}.html', n='Nado con delfines', s=('temprano', 'media mañana', 'mediodía'), p='$120 por persona · Dolphin Explorer', w='se confirma por WhatsApp', a='paseo a caballo y buggy. Todas', b='paseo a caballo, buggy y nado con delfines. Todas'),
     'fr': dict(d='fr/', g='tours-from-{}.html', n='Nager avec les dauphins', s=('tôt', 'milieu de matinée', 'midi'), p='$120 par personne · Dolphin Explorer', w='confirmée sur WhatsApp', a='équitation et buggy. Toutes', b='équitation, buggy et nage avec les dauphins. Toutes'),
     'pt': dict(d='pt/', g='tours-from-{}.html', n='Nado com golfinhos', s=('cedo', 'meio da manhã', 'meio-dia'), p='$120 por pessoa · Dolphin Explorer', w='confirmado no WhatsApp', a='cavalgada e buggy. Todos', b='cavalgada, buggy e nado com golfinhos. Todos'),
     'de': dict(d='de/', g='tours-from-{}.html', n='Schwimmen mit Delfinen', s=('früh', 'vormittags', 'mittags'), p='$120 pro Person · Dolphin Explorer', w='Bestätigung per WhatsApp', a='Reiten und Buggy. Alle', b='Reiten, Buggy und Schwimmen mit Delfinen. Alle'),
     'it': dict(d='it/', g='tours-from-{}.html', n='Nuoto con i delfini', s=('presto', 'metà mattina', 'mezzogiorno'), p='$120 a persona · Dolphin Explorer', w='confermato su WhatsApp', a='equitazione e buggy. Tutte', b='equitazione, buggy e nuoto con i delfini. Tutte'),
     'pl': dict(d='pl/', g='tours-from-{}.html', n='Pływanie z delfinami', s=('wcześnie', 'przed południem', 'południe'), p='$120 za osobę · Dolphin Explorer', w='potwierdzamy na WhatsAppie', a='jazda konna i buggy. Wszystkie', b='jazda konna, buggy i pływanie z delfinami. Wszystkie')}
PB = {'en': ('party-boat-from-{}.html', 'Party boat with pickup at your exact hotel: '), 'es': ('party-boat-desde-{}.html', 'Party boat con recogida en tu hotel exacto: ')}
A, Z = '<!--pb29-->', '<!--/pb29-->'
txt = lambda x: re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', ' ', x))).strip()

def norm(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if not unicodedata.combining(c))
    return ' ' + re.sub('[^a-z0-9]+', ' ', s).strip() + ' '

def horas(slug):
    """las 3 salidas (rango o None) del hotel en la tabla del formulario"""
    if slug in SIN: return None
    if slug in RANGO: return RANGO[slug]
    h = norm(slug); c = [r for r in PK if f' {r[0]} ' in h]
    if not c: return None
    return tuple((x,) if x else None for x in max(c, key=lambda r: len(r[0]))[1:4])

def reloj(ts, i, l):
    pm = lambda t: t.startswith('12:') or t.startswith('1:')
    def u(t, suf=True):
        h, m = t.split(':'); H = int(h) + (12 if t.startswith('1:') else 0)
        return {'en': f'{t}' + (' PM' if pm(t) else ' AM') * suf, 'es': f'{t}' + (' PM' if pm(t) else ' AM') * suf, 'fr': f'{H} h {m}', 'pt': f'{H}h{m}', 'de': f'{H}:{m}' + ' Uhr' * suf}.get(l, f'{H}:{m}')
    return u(ts[0]) if len(ts) == 1 else u(ts[0], False) + '–' + u(ts[1])

def fila(slug, l):
    c = L[l]; hs = horas(slug)
    t = '<br>'.join(f'{reloj(x, i, l)} · {c["s"][i]}' for i, x in enumerate(hs) if x) if hs else c['w']
    return f'<tr><td><a href="dolphin-explorer.html">{c["n"]}</a></td><td>{t}</td><td>{c["p"]}</td></tr>'

def pagina(s, slug, l):
    c = L[l]
    s = re.sub(r'<tr><td><a href="dolphin-explorer\.html">.*?</tr>', '', s, flags=re.S)
    s = re.sub(re.escape(A) + '.*?' + re.escape(Z), '', s, flags=re.S)
    i = s.index('</tbody></table></div>', s.index('<div class="art-tbl">')); fin = i + len('</tbody></table></div>')
    extra = ''
    if l in PB and (R / c['d'] / PB[l][0].format(slug)).exists():
        m = re.search(r'<a href="party-boat\.html">Party boat</a></td><td>(.*?)</td><td>(\$\d+)', s[:i], re.S)
        t = re.findall(r'\d+:\d\d PM(?= · )', m.group(1)); f = PB[l][0].format(slug)
        n = re.search(r'<h1[^>]*>Party boat (?:from|desde) (.+?):', (R / c['d'] / f).read_text(encoding='utf-8')).group(1)
        extra = f'{A}<p class="hx-links"><b>{PB[l][1]}</b><a href="{f}">{n}</a>' + (f' · {t[-1]}' if t else '') + f' · {m.group(2)}</p>{Z}'
    s = s[:i] + fila(slug, l) + '</tbody></table></div>' + extra + s[fin:]
    return s.replace(c['a'], c['b'])

def main(check):
    bad, n, con = [], 0, 0
    for l, c in L.items():
        k = 0
        for f in sorted((R / c['d']).glob(c['g'].format('*'))):
            s = f.read_text(encoding='utf-8')
            if '<td><a href="party-boat.html">' not in s: continue  # páginas de zona o cadena: tabla de hoteles
            pre, post = c['g'].split('{}'); slug = f.name[len(pre):-len(post)]; w = pagina(s, slug, l); k += 1
            if w.count(c['b']) < 2: bad.append(f'{f.relative_to(R)}: la 1.ª pregunta no nombra los delfines (texto y schema)')
            con += '<!--pb29-->' in w
            if w != s:
                if check: bad.append(f'{f.relative_to(R)}: falta la fila de delfines o el enlace al Party Boat del hotel')
                else: f.write_text(w, encoding='utf-8')
        n += k
        if k < 77: bad.append(f'{l}: solo {k} páginas de hotel')
    if con < 92: bad.append(f'solo {con} enlaces al Party Boat del hotel')
    if bad: print('\n'.join(bad[:40])); sys.exit(1)
    print(f'OK todos los tours: {n} páginas de hotel con delfines, {con} con su Party Boat')
if __name__ == '__main__': main('--check' in sys.argv)
