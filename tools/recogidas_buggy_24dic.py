#!/usr/bin/env python3
"""Hora de recogida de BUGGY y ATV por hotel: UNA sola tabla para toda la web (tabla vigente: 17-dic-2026).
Antes del 24-dic la web usaba una tabla vieja (Dreams Royal Beach 8:10 en vez de 7:30): el cliente podía perder la recogida.
Escribe: app.js (PK.bg), buggy.html y atv.html (7 idiomas), páginas por zona, fila "buggy" de las páginas de hotel, rangos y "mañana".
Para cambiar una hora: editar H y correr sin argumentos. Con --check solo compara (CI).
"""
import glob, os, re, sys, unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
CHECK = '--check' in sys.argv
LANGS = ['en', 'es', 'fr', 'pt', 'de', 'it', 'pl']

# (nombre en la tabla de la web, hora del 1er turno, punto si no es el lobby, claves para reconocer el hotel). 2º y 3er turno = +3 h y +6 h.
H = [
 ('Dreams Flora', '7:20', '', ['dreams flora']),
 ('Dreams Palm Beach / Jewel Palm Beach', '7:25', '', ['dreams palm beach', 'jewel palm']),
 ('Sunscape Coco (Be Live)', '7:30', '', ['sunscape coco', 'be live']),
 ('Barkour Punta Cana', '7:35', '', ['barkour', 'bakur']),
 ('Serenade Punta Cana', '7:40', '', ['serenade']),
 ('Catalonia Bávaro / Royal', '8:00', '', ['catalonia bavaro', 'catalonia royal', 'catalonia punta cana', 'catalonia']),
 ('Whala Urban', '8:15', '', ['whala urban']),
 ('AC Hotel by Marriott', '8:30', '', ['ac marriott', 'ac hotel', 'ac punta cana']),
 ('Dreams Royal Beach', '7:30', '', ['dreams royal beach']),
 ('Secrets Royal Beach', '7:30', '', ['secrets royal']),
 ('Meliá Punta Cana Beach', '7:40', '', ['melia punta cana']),
 ('Meliá Caribe Beach', '7:45', '', ['melia caribe']),
 ('Paradisus Palma Real', '7:50', '', ['palma real']),
 ('ZEL Punta Cana', '7:50', '', ['zel punta cana', 'melia zel', 'zel']),
 ('Paradisus Grand Cana', '7:55', '', ['paradisus grand cana', 'paradisus gran cana', 'falcon']),
 ('Lopesan', '8:05', 'M', ['lopesan']),
 ('Barceló Bávaro Beach', '8:15', '', ['barcelo bavaro beach', 'barcelo beach']),
 ('Barceló Bávaro Palace', '8:20', 'M', ['barcelo bavaro palace', 'barcelo palace']),
 ('Stanza Mare', '7:25', '', ['stanza mare']),
 ('Whala Bávaro', '7:25', '', ['whala bavaro', 'whala beach']),
 ('Citrus (Los Corales)', '7:30', 'F', ['citrus']),
 ('Impressive Punta Cana', '7:35', '', ['impressive']),
 ('Green Coast', '7:45', '', ['green coast']),
 ('Vista Sol Punta Cana', '7:45', '', ['vista sol']),
 ('TRS Turquesa', '7:50', 'C', ['trs turquesa', 'trs turquoise']),
 ('Grand Palladium Palace', '7:50', 'C', ['palladium palace']),
 ('Grand Palladium Punta Cana', '7:50', 'C', ['palladium punta cana']),
 ('Grand Palladium Bávaro', '8:00', 'M', ['palladium bavaro']),
 ('Occidental Punta Cana', '8:15', 'M', ['occidental punta cana']),
 ('Bávaro Princess', '7:40', '', ['bavaro princess']),
 ('Paradisus Punta Cana', '7:45', '', ['paradisus punta cana']),
 ('Caribe Deluxe Princess', '7:50', '', ['caribe deluxe']),
 ('Karibo Punta Cana', '7:55', '', ['karibo']),
 ('Punta Cana Princess', '8:00', '', ['punta cana princess', 'princess punta cana']),
 ('Vik Arena Blanca', '8:05', '', ['vik arena', 'arena blanca']),
 ('Ocean Blue &amp; Sand', '8:10', '', ['ocean blue']),
 ('Iberostar Dominicana', '8:00', '', ['iberostar dominicana', 'iberostar waves dominicana']),
 ('Iberostar Punta Cana', '8:05', '', ['iberostar punta cana', 'iberostar waves punta cana']),
 ('Iberostar Selection Bávaro', '8:10', '', ['iberostar selection', 'iberostar bavaro']),
 ('JOIA Bávaro (Iberostar Grand)', '8:15', '', ['iberostar grand', 'iberostar joia', 'joia']),
 ('RIU Palace Punta Cana', '7:30', '', ['riu palace punta cana']),
 ('RIU Bambu', '7:35', '', ['riu bambu']),
 ('RIU Palace Macao', '7:40', '', ['riu palace macao', 'riu macao']),
 ('RIU Palace Bávaro', '7:50', '', ['riu palace bavaro']),
 ('Bahia Principe Fantasia', '8:00', '', ['bahia principe fantasia', 'bahia principe luxury fantasia', 'fantasia']),
 ('Bahia Principe Grand Punta Cana', '8:05', '', ['bahia principe punta cana', 'bahia principe grand punta cana', 'grand bahia principe punta cana']),
 ('Bahia Principe Grand Bávaro', '8:10', '', ['bahia principe bavaro', 'bahia principe grand bavaro', 'grand bahia principe bavaro']),
 ('Bahia Principe Grand Aquamarine', '8:15', '', ['bahia principe grand aquamarine', 'bahia principe aquamarine', 'bahia principe aqua marine', 'aquamarine', 'aqua marine']),
 ('RIU Republica', '8:00', '', ['riu republica']),
 ('Occidental Caribe', '8:10', '', ['occidental caribe']),
 ('Royalton Splash / Memories Splash', '8:20', '', ['royalton splash', 'memories splash', 'splash punta cana']),
 ('Royalton Punta Cana', '8:20', 'M', ['royalton punta cana']),
 ('Majestic Mirage', '8:25', '', ['majestic mirage']),
 ('Majestic Elegance', '8:25', '', ['majestic elegance']),
 ('Majestic Colonial', '8:30', '', ['majestic colonial']),
 ('Royalton Bávaro', '8:35', '', ['royalton bavaro']),
 ('Hard Rock', '8:40', 'G', ['hard rock']),
 ('Sivory Punta Cana', '7:35', '', ['sivory']),
 ('Zoëtry Agua', '7:40', '', ['zoetry']),
 ('W Punta Cana', '7:40', '', ['w punta cana']),
 ('Excellence Punta Cana', '7:40', '', ['excellence punta cana', 'excellence pc']),
 ('Playa Palmera', '7:45', 'M', ['playa palmera']),
 ('Grand Sirenis', '7:55', 'M', ['sirenis']),
 ('Excellence El Carmen', '8:05', '', ['excellence el carmen', 'excellence del carmen']),
 ('Finest Punta Cana', '8:05', '', ['finest']),
 ('Secrets Tides', '8:10', '', ['secrets tides']),
 ('Breathless Punta Cana', '8:15', '', ['breathless']),
 ('Dreams Onyx', '8:15', '', ['dreams onyx', 'now onyx']),
 ('Live Aqua', '8:20', '', ['live aqua']),
 ('Wyndham Alltra', '8:25', '', ['alltra']),
 ('Nickelodeon Punta Cana', '8:30', '', ['nickelodeon', 'sensatori']),
 ('Royalton CHIC', '8:30', '', ['royalton chic', 'chic punta cana']),
 ('Ocean El Faro', '8:40', '', ['el faro']),
 ('Dreams Macao', '9:00', '', ['dreams macao']),
 ('Eden Roc Cap Cana', '7:20', '', ['eden roc', 'eden rock']),
 ('Sanctuary Cap Cana', '7:25', '', ['sanctuary']),
 ('Dreams Cap Cana', '7:30', '', ['dreams cap cana']),
 ('Hyatt Ziva / Zilara Cap Cana', '7:35', '', ['hyatt ziva', 'hyatt zilara', 'ziva cap cana', 'zilara cap cana']),
 ('Secrets Cap Cana', '7:40', '', ['secrets cap cana']),
 ('TRS Cap Cana', '7:50', '', ['trs cap cana']),
 ('Tortuga Bay', '7:30', '', ['tortuga bay']),
 ('Club Med Punta Cana', '7:45', 'P', ['club med punta cana', 'club med']),
 ('The Westin Puntacana', '7:50', '', ['westin']),
 ('Four Points by Sheraton', '8:00', '', ['four points']),
]
# Hoteles que no están en la tabla: no se inventa la hora, se confirma por WhatsApp
SIN = ['club med miches', 'cap cana', 'catalonia dominicus', 'principe la romana', 'la romana', 'dominicus', 'bayahibe', 'iberostar hacienda']
# Si solo dicen el complejo (el buscador ofrece "Grand Palladium" y "Bahía Príncipe"): la hora más temprana del complejo
H_COMPLEJO = [('palladium', '7:50'), ('bahia principe', '8:00')]
# Páginas que juntan varios hoteles del mismo complejo: rango
GRUPO = {'grand-palladium': ('7:50', '8:00'), 'bahia-principe': ('8:00', '8:15')}

SPOT = {
 'M': dict(en='meeting point', es='meeting point', fr='point de rendez-vous', pt='ponto de encontro', de='Treffpunkt', it='punto d’incontro', pl='punkt zbiórki'),
 'C': dict(en='casino', es='casino', fr='casino', pt='cassino', de='Casino', it='casinò', pl='kasyno'),
 'G': dict(en='group lobby', es='lobby de grupos', fr='hall des groupes', pt='lobby de grupos', de='Gruppen-Lobby', it='lobby gruppi', pl='lobby dla grup'),
 'P': dict(en='main door', es='puerta principal', fr='porte principale', pt='porta principal', de='Haupteingang', it='ingresso principale', pl='wejście główne'),
 'F': dict(en='in front', es='en frente', fr='devant', pt='em frente', de='davor', it='davanti', pl='przed wejściem'),
}
SIN_TXT = dict(en='confirmed on WhatsApp', es='se confirma por WhatsApp', fr='confirmée sur WhatsApp', pt='confirmado no WhatsApp', de='Bestätigung per WhatsApp', it='confermato su WhatsApp', pl='potwierdzamy na WhatsAppie')
TOUR = dict(en='{} tour', es='tour {}', fr='excursion de {}', pt='passeio das {}', de='Tour um {}', it='tour delle {}', pl='wycieczka o {}')


def norm(s):
    s = unicodedata.normalize('NFD', s.lower())
    return ' ' + re.sub(r'[^a-z0-9]+', ' ', ''.join(c for c in s if not unicodedata.combining(c))).strip() + ' '


ROWS = [(k, h) for h in H for k in h[3]] + [(k, None) for k in SIN] + [(k, (k, t, '', [k])) for k, t in H_COMPLEJO]
assert len({k for k, _ in ROWS}) == len(ROWS), 'clave repetida'


def busca(nombre):
    """Misma regla que pickupTime() de app.js: gana la clave más larga."""
    n, best = norm(nombre), None
    for k, h in ROWS:
        if ' ' + k + ' ' in n and (best is None or len(k) > len(best[0])):
            best = (k, h)
    return best[1] if best else None


def mas(t, h):
    a, b = t.split(':')
    return (int(a) + h) * 60 + int(b)


def fmt(mins, l):
    h, m = divmod(mins, 60)
    if l in ('en', 'es'):
        return '%d:%02d %s' % ((h - 1) % 12 + 1, m, 'AM' if h < 12 else 'PM')
    return {'fr': '%d h %02d', 'pt': '%dh%02d', 'de': '%d:%02d Uhr'}.get(l, '%d:%02d') % (h, m)


def rango(a, b, l):
    x, y = fmt(a, l), fmt(b, l)
    if l in ('en', 'es', 'de'):
        s = x.split(' ')[1]
        if y.endswith(s):
            x = x.split(' ')[0]
    return x + '–' + y


def celda(ref, l):
    """ref = página o nombre del hotel → '7:30 AM · 9:00 AM tour<br>…' o 'confirmado por WhatsApp'."""
    slug = re.sub(r'^.*(tours-from-|excursiones-desde-)|\.html$', '', ref)
    if slug in GRUPO:
        a, b = GRUPO[slug]
        return '<br>'.join(rango(mas(a, d), mas(b, d), l) + ' · ' + TOUR[l].format(fmt((9 + d) * 60, l)) for d in (0, 3, 6))
    h = busca(slug)
    if not h:
        return SIN_TXT[l]
    return '<br>'.join(fmt(mas(h[1], d), l) + ' · ' + TOUR[l].format(fmt((9 + d) * 60, l)) for d in (0, 3, 6))


def js():
    out = []
    for k, h in ROWS:
        out.append("['%s',null]" % k if not h else "['%s',%s]" % (k, ','.join("'%s'" % fmt(mas(h[1], d), 'en').split(' ')[0] for d in (0, 3, 6))))
    return '    bg: [' + ','.join(out) + ']'


def tabla(l):
    def nom(h):
        return h[0] + (' <small>(%s)</small>' % SPOT[h[2]][l] if h[2] else '')
    rows = ''
    for h in H:
        rows += '<tr><th scope="row">' + nom(h) + '</th>' + ''.join('<td class="tm">%s</td>' % fmt(mas(h[1], d), 'en') for d in (0, 3, 6)) + '</tr>'
    return rows


PAR = r'((?: AM| Uhr)?(?:–| (?:and|y|a|et|e|e le|und) ))'
SEP = r'(:| h |h)'


def rangos(s, l):
    """'7:30–8:30' → '7:20–9:00' (primera y última hora de la tabla) en los tres turnos."""
    lo, hi = min(mas(h[1], 0) for h in H), max(mas(h[1], 0) for h in H)
    for d, viejos in ((0, [('7', '8')]), (3, [('10', '11')]), (6, [('1', '2'), ('13', '14')])):
        for a, b in viejos:
            h12 = a == '1'
            x, y = [(m // 60 - (12 if h12 else 0), m % 60) for m in (lo + d * 60, hi + d * 60)]

            def f(m):
                u, v = '%d%s%02d' % (x[0], m.group(1), x[1]), '%d%s%02d' % (y[0], m.group(3), y[1])
                cola = m.group(4)
                if d == 3 and cola == ' AM':
                    return u + ' AM' + m.group(2).replace(' AM', '') + v + ' PM'
                return u + m.group(2) + v + cola
            s = re.sub(r'(?<![\d:])' + a + SEP + '30' + PAR + b + SEP + r'30(?!\d)( AM|)', f, s)
    return s


ZONA = dict(en=('pickup is ', 'between {} and {}'), es=('la recogida es ', 'entre {} y {}'), fr=('la prise en charge a lieu ', 'entre {} et {}'), pt=('a busca é ', 'entre {} e {}'),
            de=('die Abholung ist ', 'zwischen {} und {}'), it=('il prelievo è ', 'tra le {} e le {}'), pl=('a odbiór jest ', 'między {} a {}'))


def zona(s, l, a, b):
    ini, t = ZONA[l]
    n, k = re.subn('(?<=' + ini + r')[^.<]*?(?=\.)', t.format(fmt(a, l), fmt(b, l)), s)
    assert k, 'sin frase de zona'
    return n


cambios = []


def pon(f, s, n):
    if n != s:
        cambios.append(f)
        if not CHECK:
            open(f, 'w', encoding='utf-8').write(n)


def lee(f):
    return open(f, encoding='utf-8').read()


def lang(f):
    return f.split('/')[0] if '/' in f else 'en'


def main():
    err = []
    s = lee('app.js')
    n, k = re.subn(r'^    bg: \[.*\]$', lambda m: js(), s, flags=re.M)
    if k != 1:
        err.append('app.js: no encuentro la línea bg')
    pon('app.js', s, n)

    for l in LANGS:
        d = '' if l == 'en' else l + '/'
        for t in ('buggy', 'atv'):
            f = d + t + '.html'
            s = lee(f)
            m = re.search(r'id="pickup".*?<tbody>(.*?)</tbody>', s, re.S)
            n = s[:m.start(1)] + tabla(l) + s[m.end(1):]
            n = rangos(n, l)
            # texto sobre la tabla: el mismo de Party Boat (Cap Cana ya tiene hora)
            intro = re.search(r'id="pickup".*?<p class="intro">(.*?)</p>', lee(d + 'party-boat.html'), re.S).group(1)
            n = re.sub(r'(id="pickup".*?<p class="intro">).*?(?=</p>)', lambda m: m.group(1) + intro, n, count=1, flags=re.S)
            pon(f, s, n)
        pat = 'es/buggy-desde-hoteles-de-*.html' if l == 'es' else d + 'dune-buggy-from-*-hotels.html'
        for f in sorted(glob.glob(pat)):
            s = lee(f)
            horas = []

            def fila(m):
                c = celda(m.group(2), l)
                slug = re.sub(r'^.*(tours-from-|excursiones-desde-)|\.html$', '', m.group(2))
                h = busca(slug)
                horas.extend([mas(x, 0) for x in GRUPO[slug]] if slug in GRUPO else [mas(h[1], 0)] if h else [])
                return m.group(1) + c + '</td></tr>'
            n = re.sub(r'(<tr><td><a href="([^"]+)">[^<]*</a></td><td>)(?:(?!</td>).)*</td></tr>', fila, s)
            if horas:
                n = zona(n, l, min(horas), max(horas))
            pon(f, s, n)
        for f in sorted(glob.glob(d + ('excursiones-desde-*.html' if l == 'es' else 'tours-from-*.html'))):
            s = lee(f)
            n = re.sub(r'(<tr><td><a href="buggy\.html">[^<]*</a></td><td>)(?:(?!</td>).)*(</td>)', lambda m: m.group(1) + celda(f, l) + m.group(2), s)
            pon(f, s, n)
        for f in [d + ('buggy-punta-cana-precio.html' if l == 'es' else 'dune-buggy-punta-cana-price.html')] + (['llms.txt'] if l == 'es' else []):
            s = lee(f)
            if f == 'llms.txt':
                pon(f, s, '\n'.join(rangos(x, l) if 'recogida 7:30–8:30 AM para el de las 9' in x else x for x in s.split('\n')))
            else:
                pon(f, s, rangos(s, l))
    return err


if __name__ == '__main__':
    e = main()
    print('\n'.join(e))
    print(('Fuera de la tabla: ' if CHECK else 'Cambiados: ') + str(len(cambios)))
    if CHECK and cambios:
        print('\n'.join(cambios[:20]))
    sys.exit(1 if e or (CHECK and cambios) else 0)
