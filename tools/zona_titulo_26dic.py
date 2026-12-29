#!/usr/bin/env python3
"""26-dic: el título de "todas las excursiones desde <hotel>" lleva precio y hora de su propia tabla.

Dato: desde los títulos de hotel con hora y precio (#340, 19-dic) ChatGPT nos cita en 9–12 de 20 preguntas diarias (antes 3–4).
Cambia <title>, og:title y twitter:title; H1 y texto igual. Sin hora fija en la tabla, el título no dice hora. Las páginas de cadena (tabla de hoteles,
sin precio de tours) no se tocan. También: desde Uvero Alto la Saona sale desde 2 personas (el párrafo "¿Vas mañana?" decía mínimo 4).
29-dic: también en FR, PT, DE, IT y PL (77 hoteles por idioma), con la hora escrita como en su tabla. Medir 12-ene (base: 1 llegada de ChatGPT en 3 días).
Medir 9-ene: llegadas de ChatGPT a estas páginas en Clarity (base 6 de 34 en 3 días) y clics en Search Console.
Uso: python3 tools/zona_titulo_26dic.py [--check]"""
import html, pathlib, re, sys
R = pathlib.Path(__file__).resolve().parent.parent
MAX = 65
L = {'en': dict(g='tours-from-*.html', h1=r'(?:Tours|Excursions) from (.+?)(?::|$)', pre='Tours from {}: ', hora=(', pickup {}', ' at {}'), tr='transport', rec=', hotel pickup', min4=' (min. 4)', saona='Saona Island',
                mal='From this area the minimum is 4 people.', bien='From this area it runs from 2 people.'),
     'es': dict(g='es/excursiones-desde-*.html', h1=r'Excursiones desde (.+?)(?::|$)', pre='Excursiones desde {}: ', hora=(', recogida {}', ' a las {}'), tr='transporte', rec=', recogida en hotel', min4=' (mín. 4)', saona='Isla Saona',
                mal='Desde esta zona el mínimo es 4 personas.', bien='Desde esta zona sale desde 2 personas.')}
def _x(d, h1, pre, hora, tr, rec, min4, saona, pb='party boat', pbk='Party boat', h=r'\d{1,2}:\d\d'): return dict(g=f'{d}/tours-from-*.html', h1=h1, pre=pre, hora=hora, tr=tr, rec=rec, min4=min4, saona=saona, pb=pb, pbk=pbk, h=h, mal=None)
L['fr'] = _x('fr', r'(.+?)(?: :|$)', '{} : ', (', prise en charge {}', ' à {}'), 'de transport', ', prise en charge à l’hôtel', ' (min. 4)', 'Île Saona', h=r'\d{1,2} h \d\d')
L['pt'] = _x('pt', r'(.+?)(?::|$)', '{}: ', (', busca {}', ' às {}'), 'de transporte', ', busca no hotel', ' (mín. 4)', 'Ilha Saona', h=r'\d{1,2}h\d\d')
L['de'] = _x('de', r'(.+?)(?::|$)', '{}: ', (', Abholung {}', ' um {}'), 'Transport', ', Abholung am Hotel', ' (mind. 4)', 'Insel Saona', 'Partyboot', 'Partyboot', r'\d{1,2}:\d\d Uhr')
L['it'] = _x('it', r'(.+?)(?::|$)', '{}: ', (', prelievo {}', ' alle {}'), 'di trasporto', ', prelievo in hotel', ' (min. 4)', 'Isola Saona')
L['pl'] = _x('pl', r'(.+?)(?::|$)', '{}: ', (', odbiór {}', ' o {}'), 'za transport', ', odbiór z hotelu', ' (min. 4)', 'Wyspa Saona')
LANGS = ['en', 'es', 'fr', 'pt', 'de', 'it', 'pl']
txt = lambda x: re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', ' ', x))).strip()

def titulo(s, l):
    """título hecho con la tabla de la página, o None si la página no tiene tabla de tours"""
    c = L[l]; m = s.split('<main', 1)[1]
    d = {}
    for r in re.findall(r'<tr>(.*?)</tr>', m, re.S):
        q = [txt(x) for x in re.findall(r'<t[dh][^>]*>(.*?)</t[dh]>', r, re.S)]
        if q: d.setdefault(q[0], q[1:])
    sa, pb = d.get(c['saona']), d.get(c.get('pbk', 'Party boat'))
    if not sa or not pb: return None
    h = re.match(c['h1'], txt(re.search(r'<h1[^>]*>(.*?)</h1>', m, re.S).group(1))).group(1)
    usd = lambda x: re.match(r'\$\d+', x).group(0)
    p = 'Saona ' + usd(sa[-1]) + (f' + $60 {c["tr"]}' if '+ $60' in sa[-1] else c['min4'] if re.search(r'm(?:[ií]n|ind)\. 4', sa[-1]) else '')
    b = f', {c.get("pb", "party boat")} ' + usd(pb[-1]); t = re.match(c.get('h', r'\d+:\d\d AM') + r'(?![–\d])', sa[0]); pre = c['pre'].format(h)
    if t: ops = [p + c['hora'][0].format(t.group(0)) + b, p + c['hora'][1].format(t.group(0)) + b, p + c['hora'][0].format(t.group(0)), p + c['hora'][1].format(t.group(0)), p]
    if t and '$60' in p: ops = [ops[0], ops[2], p]  # «transporte a las 6:50» se leería mal
    if not t: ops = [p + b + c['rec'], p + b, p + c['rec'], p]
    con = [pre + o for o in ops if t and t.group(0) in o]  # la hora pesa más que el largo: con hora se admite hasta 70
    return next((x for x in con if len(x) <= MAX), None) or next((x for x in con[::-1] if len(x) <= 70), None) or next((pre + o for o in ops if len(pre + o) <= MAX), pre + p)

def main(check):
    bad, n, dif = [], 0, set()
    for l in LANGS:
        c = L[l]
        for f in sorted(R.glob(c['g'])):
            s = f.read_text(encoding='utf-8'); t = titulo(s, l); w = s
            if t:
                n += 1; q = html.escape(t, quote=True); dif.add(t)
                if len(t) > 78: bad.append(f'{f.name}: título de {len(t)}')
                w = re.sub(r'<title>[^<]*</title>', lambda m: f'<title>{q}</title>', w, count=1)
                w = re.sub(r'(<meta (?:property="og:title"|name="twitter:title") content=")[^"]*', lambda m: m.group(1) + q, w)
                if c['mal'] and '2 pe' in w and c['mal'] in w and re.search(r'(from|desde) 2 pe', w.split('<main')[1]): w = w.replace(c['mal'], c['bien'])
            if w != s:
                if check: bad.append(f'{f.relative_to(R)}: el título no dice lo mismo que su tabla')
                else: f.write_text(w, encoding='utf-8')
    if n < 551 or len(dif) != n: bad.append(f'{n} páginas, {len(dif)} títulos distintos')
    if bad: print('\n'.join(bad)); sys.exit(1)
    print(f'OK títulos con precio y hora: {n} páginas')
main('--check' in sys.argv)
