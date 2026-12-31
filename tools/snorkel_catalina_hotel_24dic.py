#!/usr/bin/env python3
"""24-dic: snorkel y Catalina por hotel exacto (EN + ES), como las páginas de Saona por hotel, que son las que traen clics.

Hipótesis: en Google las páginas de hotel salen en el puesto 7–14 y las de tour en el 40–60; con hotel + tour exacto entramos arriba.
Horas: de las tablas snorkeling-from-<zona>-hotels.html y catalina-island-from-<zona>-hotels.html; sin hora fija, falla.
Precios: PRECIOS-Y-REGLAS.md (snorkel $65 / $75 zona lejana; Catalina $75 / $85 zona lejana). Solo añade.
Medir 21-ene: impresiones y clics de estas páginas en Search Console, y citas de ChatGPT con hotel.
Uso: python3 tools/snorkel_catalina_hotel_24dic.py [--check]"""
import html, json, pathlib, re, sys
from urllib.parse import quote
R = pathlib.Path(__file__).resolve().parent.parent
D = 'https://excursionspuntacana.net/'
HOTELS = ['lopesan-serenity-bay', 'lopesan-costa-bavaro', 'barcelo-bavaro-palace', 'majestic-colonial', 'riu-republica', 'riu-palace-bavaro', 'occidental-caribe',
          'occidental-punta-cana', 'royalton-bavaro', 'catalonia-bavaro', 'hard-rock-punta-cana', 'dreams-macao', 'excellence-punta-cana',
          # 2ª tanda (24-dic, tarde)
          'barcelo-bavaro-beach', 'bahia-principe', 'dreams-royal-beach', 'grand-palladium', 'iberostar-dominicana', 'iberostar-punta-cana', 'iberostar-selection-bavaro', 'impressive-punta-cana', 'majestic-elegance',
          'majestic-mirage', 'melia-caribe-beach', 'riu-bambu', 'riu-palace-macao', 'riu-palace-punta-cana', 'royalton-punta-cana', 'royalton-splash-punta-cana', 'serenade-punta-cana', 'live-aqua-punta-cana']
ZONAS = ['bavaro', 'cabeza-de-toro', 'uvero-alto', 'macao']
LEJOS = {'uvero-alto', 'macao'}
TOUR = {'snk': {'slug': 'snorkeling-punta-cana.html', 'zona': {'en': 'snorkeling-from-{}-hotels.html', 'es': 'es/snorkel-desde-hoteles-de-{}.html'}, 'out': {'en': 'snorkeling-from-{}.html', 'es': 'es/snorkel-desde-{}.html'}},
        'cat': {'slug': 'catalina-island.html', 'zona': {'en': 'catalina-island-from-{}-hotels.html', 'es': 'es/isla-catalina-desde-hoteles-de-{}.html'}, 'out': {'en': 'catalina-island-from-{}.html', 'es': 'es/isla-catalina-desde-{}.html'}}}
ZPAG = {'en': 'tours-from-{}.html', 'es': 'excursiones-desde-{}.html'}
SAONA = {'en': 'saona-island-from-{}.html', 'es': 'isla-saona-desde-{}.html'}
e = lambda x: html.escape(x, quote=True)
read = lambda f: (R / f).read_text(encoding='utf-8')
usd = lambda n: '$' + (f'{n:.2f}' if n % 1 else str(int(n)))

def rows(t, l):
    """slug -> (nombre, zona, [horas], punto)"""
    d = {}
    for z in ZONAS:
        pat = r'<td><a href="' + ZPAG[l].replace('{}', '([a-z0-9-]+)') + r'">([^<]+)</a></td><td>(.*?)</td>'
        for s, n, x in re.findall(pat, read(TOUR[t]['zona'][l].format(z))):
            pt = html.unescape(x.split(' · ')[1]) if t == 'cat' and ' · ' in x else ''
            d[s] = (html.unescape(n), z, re.findall(r'(?:^|<br>)(\d+:\d\d [AP]M)', x), pt)
    return d

def texts(t, l, h, z, hs, pt, slug):
    far, en = z in LEJOS and slug != 'hard-rock-punta-cana', l == 'en'  # Hard Rock: precio normal (Carlos 26-dic)
    p = (75 if far else 65) if t == 'snk' else (85 if far else 75); k = p / 2 if t == 'cat' or far else 32.5
    P, K, dos, fam = usd(p), usd(k), usd(2 * p), usd(2 * p + 2 * k)
    zl = TOUR[t]['zona'][l].format(z).split('/')[-1]; otro = 'cat' if t == 'snk' else 'snk'
    links = [(TOUR[otro]['out'][l].format(slug).split('/')[-1], (f'Catalina Island from {h}' if en else f'Isla Catalina desde {h}') if t == 'snk' else (f'Snorkeling from {h}' if en else f'Snorkel desde {h}')),
             (SAONA[l].format(slug), f'Saona Island from {h}' if en else f'Isla Saona desde {h}'), (ZPAG[l].format(slug), f'All tours from {h}' if en else f'Todas las excursiones desde {h}'),
             (zl, 'Pickup time at nearby hotels' if en else 'Hora de recogida en hoteles cercanos')]
    fe = {'snk': ('snorkeling-punta-cana-dates.html', 'snorkel-punta-cana-fechas.html'), 'cat': ('catalina-island-dates.html', 'isla-catalina-fechas.html')}[t][0 if en else 1]
    links.insert(0, (fe, 'Every date this tour runs' if en else 'Todas las fechas en que sale'))
    links = [x for x in links if (R / ('' if en else 'es') / x[0]).exists() or x[0] == TOUR[otro]['out'][l].format(slug).split('/')[-1]]
    com = dict(far=far, P=P, links=links, home='Home' if en else 'Inicio', fq='Frequently asked questions' if en else 'Preguntas frecuentes', more='More information' if en else 'Más información',
               upd='Prices and times checked on December 24, 2026.' if en else 'Precios y horas revisados el 24 de diciembre de 2026.')
    can = ('Can I cancel?', 'Yes, free cancellation up to 24 hours before, with a full refund.') if en else ('¿Puedo cancelar?', 'Sí, cancelación gratis hasta 24 horas antes, con reembolso completo.')
    man = ('Can I book for tomorrow?', 'Yes. Book online until 10:00 PM Punta Cana time the day before. You get your ticket by email right after paying and your exact pickup time on WhatsApp.') if en else ('¿Puedo reservar para mañana?', 'Sí. Reservas en línea hasta las 10:00 PM, hora de Punta Cana, del día antes. El ticket llega por correo apenas pagas y la hora exacta de recogida por WhatsApp.')
    if t == 'snk':
        a, b = hs; art = 'la' if b.startswith('1:') else 'las'
        if en: com.update(title=f'Family snorkeling from {h}: {a} pickup, {P}', desc=f'Catamaran snorkeling with pickup at {h}: {P} per adult, {K} kids 2–12. Pickup about {a} or {b}. Gear and open bar included.',
            tour='Snorkeling', kick='Catamaran snorkeling · hotel pickup', h1=f'Snorkeling from {h}: pickup time and price', cta=f'Book snorkeling · {P}', msg=f'Hi! I want to go snorkeling from {h}. Date and people: ',
            intro=f'We pick you up at <b>{h}</b> at about <b>{a}</b> for the 12:00 PM family boat, or about <b>{b}</b> for the 3:00 PM adults-only boat. It costs <b>{P} per adult</b> and <b>{K} for kids 2–12</b>, with pickup, snorkel gear and open bar included. A family of 2 adults and 2 kids pays <b>{fam} in total</b>. Free cancellation up to 24 hours before.',
            t1=f'Pickup at {h}', th=('Boat', 'Who', 'Approx. pickup'), tr=[('12:00 PM', 'Families and adults', a), ('3:00 PM', 'Adults 18+ only', b)], n1='We confirm your exact time and pickup point on WhatsApp the day before. The transport waits 10 minutes.',
            t2='What you pay', n2='One final price in US dollars by card on Stripe. Nothing to pay at pickup.', t3='What you do',
            n3='About 3 hours. You sail from Bibijagua Beach in Bávaro on a catamaran with music. First stop, a reef where the crew helps everyone in the water, first-timers included. Second stop, a natural pool with waist-deep turquoise water. Open bar with beer, rum, sodas and water, plus fruit and snacks. Bring a swimsuit, towel and biodegradable sunscreen.',
            faq=[(f'What time is snorkeling pickup at {h}?', f'About {a} for the 12:00 PM family boat and about {b} for the 3:00 PM adults-only boat. We confirm the exact time the day before.'), (f'How much is snorkeling from {h}?', f'{P} per adult and {K} for kids 2 to 12; under 2 free. Hotel pickup, gear and open bar are included.'),
                 ('Can kids come?', 'Yes, on the 12:00 PM boat. The 3:00 PM boat is for adults 18 and older.'), man, can])
        else: com.update(title=f'Snorkel en familia desde {h}: {a}, {P}', desc=f'Snorkel en catamarán con recogida en {h}: {P} por adulto, {K} niños 2–12. Recogida {a} o {b}. Equipo y barra libre incluidos.',
            tour='Snorkel', kick='Snorkel en catamarán · recogida en el hotel', h1=f'Snorkel desde {h}: hora de recogida y precio', cta=f'Reservar snorkel · {P}', msg=f'¡Hola! Quiero hacer snorkel desde {h}. Fecha y personas: ',
            intro=f'Te recogemos en <b>{h}</b> a eso de las <b>{a}</b> para el barco familiar de las 12:00 PM, o a eso de {art} <b>{b}</b> para el de las 3:00 PM, solo adultos. Cuesta <b>{P} por adulto</b> y <b>{K} por niño de 2 a 12 años</b>, con recogida, equipo de snorkel y barra libre incluidos. Una familia de 2 adultos y 2 niños paga <b>{fam} en total</b>. Cancelas gratis hasta 24 horas antes.',
            t1=f'Recogida en {h}', th=('Barco', 'Para quién', 'Recogida aproximada'), tr=[('12:00 PM', 'Familias y adultos', a), ('3:00 PM', 'Solo mayores de 18', b)], n1='La hora exacta y el punto de recogida se confirman por WhatsApp el día antes. El transporte espera 10 minutos.',
            t2='Cuánto pagas', n2='Un solo precio final en dólares, con tarjeta en Stripe. Nada que pagar en la recogida.', t3='Qué haces',
            n3='Unas 3 horas. Sales de la playa Bibijagua, en Bávaro, en un catamarán con música. Primera parada, un arrecife donde la tripulación ayuda a todos en el agua, también si es tu primera vez. Segunda parada, una piscina natural con agua turquesa a la cintura. Barra libre con cerveza, ron, refrescos y agua, más frutas y picaderas. Lleva traje de baño, toalla y protector solar biodegradable.',
            faq=[(f'¿A qué hora recogen en {h} para el snorkel?', f'A eso de las {a} para el barco familiar de las 12:00 PM y de {art} {b} para el de las 3:00 PM, solo adultos. La hora exacta se confirma el día antes.'), (f'¿Cuánto cuesta el snorkel desde {h}?', f'{P} por adulto y {K} por niño de 2 a 12 años; menores de 2 gratis. Incluye recogida, equipo y barra libre.'),
                 ('¿Pueden ir niños?', 'Sí, en el barco de las 12:00 PM. El de las 3:00 PM es solo para mayores de 18.'), man, can])
    else:
        a = hs[0]; d2 = far
        if en: com.update(title=f'Catalina Island snorkeling tour from {h}: {a}, {P}', desc=f'Catalina Island snorkeling day trip with pickup at {h}: {P} per adult, {K} kids 5–8. Pickup about {a}. Lunch and open bar included. Free cancellation 24 h.',
            tour='Catalina Island', kick='Catalina Island · hotel pickup', h1=f'Catalina Island snorkeling tour from {h}: pickup time and price', cta=f'Book Catalina Island · {P}', msg=f'Hi! I want to go to Catalina Island from {h}. Date and people: ',
            intro=f'Excursions Punta Cana picks you up at <b>{h}</b> at about <b>{a}</b> for a full day at Catalina Island with a snorkeling stop at the reef. It costs <b>{P} per adult</b> and <b>{K} for kids 5–8</b>; ages 0–4 go free. Hotel pickup, the boat, lunch on the beach and open bar are included. A family of 2 adults and 2 kids aged 5–8 pays <b>{fam} in total</b>.' + (' From this area we run it from 2 people.' if d2 else '') + ' Free cancellation up to 24 hours before.',
            t1=f'Pickup at {h}', th=('Hotel', 'Approx. pickup', 'Back at the hotel'), tr=[(h, a + (f' · {pt}' if pt else ''), 'In the afternoon')], n1='We confirm your exact time and pickup point on WhatsApp the day before. The transport waits 10 minutes.',
            t2='What you pay', n2='One final price in US dollars by card on Stripe. Nothing to pay at pickup. Ages 9 and up pay the adult price.', t3='What you do',
            n3=f'Full day: pickup at about {a}, back at your hotel in the afternoon. A quieter island off La Romana, with calm clear water and a reef close to the beach. You go by boat with an open bar on board and have lunch on the beach. Bring a swimsuit, towel and sunscreen.',
            faq=[(f'What time is Catalina Island pickup at {h}?', f'About {a}. We confirm the exact time the day before on WhatsApp.'), (f'How much is Catalina Island from {h}?', f'{P} per adult, {K} for kids 5 to 8 and free for ages 0 to 4. Hotel pickup, boat, lunch and open bar are included.'),
                 (f'Which days does the Catalina Island tour run from {h}?', 'Every day of the week, for example January 2, 3, 4, 5, 6, 7, 8, 9 or 10, 2027. The only days without departures are December 25, 2026 and January 1, 2027.'),
                 ('Is Catalina or Saona better?', 'Catalina is quieter and has a reef close to the beach, so choose it for calm water and snorkeling. Saona has the natural pool with starfish and a longer beach.'), man, can])
        else: com.update(title=f'Isla Catalina con snorkel desde {h}: {a}, {P}', desc=f'Isla Catalina con recogida en {h}: {P} por adulto, {K} niños 5–8. Recogida a eso de las {a}. Almuerzo y open bar incluidos. Cancelas gratis 24 h.',
            tour='Isla Catalina', kick='Isla Catalina · recogida en el hotel', h1=f'Isla Catalina con snorkel desde {h}: hora de recogida y precio', cta=f'Reservar Isla Catalina · {P}', msg=f'¡Hola! Quiero ir a Isla Catalina desde {h}. Fecha y personas: ',
            intro=f'Excursions Punta Cana te recoge en <b>{h}</b> a eso de las <b>{a}</b> para un día completo en Isla Catalina con una parada para hacer snorkel en el arrecife. Cuesta <b>{P} por adulto</b> y <b>{K} por niño de 5 a 8 años</b>; de 0 a 4 van gratis. Incluye recogida en el hotel, barco, almuerzo en la playa y open bar. Una familia de 2 adultos y 2 niños de 5 a 8 paga <b>{fam} en total</b>.' + (' Desde esta zona sale a partir de 2 personas.' if d2 else '') + ' Cancelas gratis hasta 24 horas antes.',
            t1=f'Recogida en {h}', th=('Hotel', 'Recogida aproximada', 'Regreso al hotel'), tr=[(h, a + (f' · {pt}' if pt else ''), 'Por la tarde')], n1='La hora exacta y el punto de recogida se confirman por WhatsApp el día antes. El transporte espera 10 minutos.',
            t2='Cuánto pagas', n2='Un solo precio final en dólares, con tarjeta en Stripe. Nada que pagar en la recogida. Desde los 9 años se paga precio de adulto.', t3='Qué haces',
            n3=f'Día completo: recogida a eso de las {a}, regreso a tu hotel por la tarde. Una isla más tranquila, frente a La Romana, con agua clara y calmada y un arrecife cerca de la orilla. Vas en barco con open bar a bordo y almuerzas en la playa. Lleva traje de baño, toalla y protector solar.',
            faq=[(f'¿A qué hora recogen en {h} para Isla Catalina?', f'A eso de las {a}. La hora exacta se confirma el día antes por WhatsApp.'), (f'¿Cuánto cuesta Isla Catalina desde {h}?', f'{P} por adulto, {K} por niño de 5 a 8 años y gratis de 0 a 4. Incluye recogida, barco, almuerzo y open bar.'),
                 (f'¿Qué días sale el tour a Isla Catalina desde {h}?', 'Todos los días de la semana, por ejemplo el 2, 3, 4, 5, 6, 7, 8, 9 o 10 de enero de 2027. Solo no sale el 25 de diciembre de 2026 ni el 1 de enero de 2027.'),
                 ('¿Catalina o Saona?', 'Catalina es más tranquila y tiene un arrecife cerca de la orilla: elígela por el agua calmada y el snorkel. Saona tiene la piscina natural con estrellas de mar y una playa más larga.'), man, can])
    if len(com['title']) > 70: com['title'] = com['title'].replace('Family snorkeling', 'Snorkeling')
    if len(com['title']) > 70: com['title'] = com['title'].replace('Catalina Island snorkeling', 'Catalina snorkeling').replace('Isla Catalina con', 'Catalina con')
    if len(com['desc']) > 170: com['desc'] = com['desc'].replace(' Free cancellation 24 h.', '').replace(' Cancelas gratis 24 h.', '')
    ed = ('kids 2–12' if en else 'niños de 2 a 12') if t == 'snk' else ('kids 5–8' if en else 'niños de 5 a 8')
    com.update(gh=('Group', 'Total') if en else ('Grupo', 'Total'), gr=[('2 adults' if en else '2 adultos', dos), (f'2 adults + 2 {ed}' if en else f'2 adultos + 2 {ed}', fam), ('4 adults' if en else '4 adultos', usd(4 * p))])
    com.update(fh='Ready to go?' if en else '¿Listo para salir?', fp='Pick your date and pay by card. Free cancellation up to 24 hours before.' if en else 'Elige tu fecha y paga con tarjeta. Cancelas gratis hasta 24 horas antes.', wa='Ask on WhatsApp' if en else 'Preguntar por WhatsApp')
    return com

def table(th, tr):
    return '<div class="art-tbl"><table><thead><tr>' + ''.join(f'<th scope="col">{e(x)}</th>' for x in th) + '</tr></thead><tbody>' + ''.join('<tr><th scope="row">' + e(r[0]) + '</th>' + ''.join(f'<td>{e(x)}</td>' for x in r[1:]) + '</tr>' for r in tr) + '</tbody></table></div>'

A, Z = '<!--hx24-->', '<!--/hx24-->'
limpia = lambda s: re.sub(re.escape(A) + '.*?' + re.escape(Z), '', s, flags=re.S)

def page(t, l, slug, row):
    h, z, hs, pt = row; x = texts(t, l, h, z, hs, pt, slug); T = TOUR[t]; out = T['out'][l].format(slug); url = D + out
    fam = {k: T['out'][k].format(slug) for k in ('en', 'es')}; shell = {k: T['zona'][k].format('bavaro') for k in fam}
    head, body = limpia(read(shell[l])).split('</head>', 1); pre, rest = body.split('<main', 1); post = rest.split('</main>', 1)[1]
    head = re.sub(r'<link rel="(?:canonical|alternate)"[^>]*>\s*|<meta property="og:(?:title|description|url)"[^>]*>\s*|<meta name="description"[^>]*>\s*', '', head)
    head = re.sub(r'<script type="application/ld\+json">.*?</script>\s*', '', head, flags=re.S)
    def swap(q):
        for k in ('es', 'en'): q = q.replace(shell[k], fam[k])
        return q
    foto = re.search(r'<meta property="og:image" content="([^"]*)"', read(T['slug'])).group(1)  # la misma foto que la página del tour
    head = re.sub(r'(<meta (?:property="og:image"|name="twitter:image") content=")[^"]*', lambda m: m.group(1) + foto, head)
    head, pre, post = swap(head), swap(pre), swap(post)
    alt = ''.join(f'<link rel="alternate" hreflang="{k}" href="{D}{f}">' for k, f in fam.items()) + f'<link rel="alternate" hreflang="x-default" href="{D}{fam["en"]}">'
    base = D + ('' if l == 'en' else 'es/')
    ld = [{'@context': 'https://schema.org', '@type': 'FAQPage', 'inLanguage': l, 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': r}} for q, r in x['faq']]},
          {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': x['home'], 'item': base}, {'@type': 'ListItem', 'position': 2, 'name': x['tour'], 'item': base + T['slug']}, {'@type': 'ListItem', 'position': 3, 'name': h, 'item': url}]}]
    head = re.sub(r'<title>.*?</title>', lambda m: f'<title>{e(x["title"])}</title><meta name="description" content="{e(x["desc"])}"><link rel="canonical" href="{url}">{alt}<meta property="og:title" content="{e(x["title"])}"><meta property="og:description" content="{e(x["desc"])}"><meta property="og:url" content="{url}">'
                  + ''.join('<script type="application/ld+json">' + json.dumps(q, ensure_ascii=False) + '</script>' for q in ld), head, count=1, flags=re.S)
    book = f'{T["slug"]}?hotel={quote(h)}#bk-side'; wa = 'https://wa.me/18299621705?text=' + quote(x['msg'])
    main = (f'<main id="main"><article class="art"><div class="wrap narrow"><nav class="art-crumb" aria-label="Breadcrumb"><a href="index.html">{x["home"]}</a><span aria-hidden="true">/</span><a href="{T["slug"]}">{x["tour"]}</a><span aria-hidden="true">/</span><span>{e(h)}</span></nav>'
        f'<p class="kick">{e(x["kick"])}</p><h1>{e(x["h1"])}</h1><p class="intro big">{x["intro"]}</p><p class="top-cta"><a class="btn btn-sea btn-lg" href="{book}">{e(x["cta"])}</a></p>'
        f'<h2>{e(x["t1"])}</h2>{table(x["th"], x["tr"])}<p>{x["n1"]}</p><h2>{e(x["t2"])}</h2>{table(x["gh"], x["gr"])}<p>{x["n2"]}</p><h2>{e(x["t3"])}</h2><p>{x["n3"]}</p>'
        f'<h2>{e(x["fq"])}</h2><div class="faq">' + ''.join(f'<details><summary>{e(q)}</summary><p>{e(r)}</p></details>' for q, r in x['faq']) + '</div>'
        f'<h2>{e(x["more"])}</h2><ul class="art-links">' + ''.join(f'<li><a href="{f}">{e(q)}</a></li>' for f, q in x['links']) + f'</ul><p class="art-upd">{e(x["upd"])}</p></div></article>'
        f'<section class="final"><div class="wrap final-in"><div><h2>{e(x["fh"])}</h2><p>{e(x["fp"])}</p></div><div class="final-b"><a class="btn btn-sea btn-lg hero-cta" href="{book}">{e(x["cta"])}</a><a class="btn btn-wa btn-lg" href="{wa}" target="_blank" rel="noopener"><span>{e(x["wa"])}</span></a></div></div></section></main>')
    return out, head + '</head>' + pre + main + post, x

LLH, LLE = '## Snorkel e Isla Catalina por hotel / Snorkeling and Catalina Island by hotel\n', '<!-- fin snorkel y catalina por hotel -->\n'

def want():
    data = {(t, l): rows(t, l) for t in TOUR for l in ('en', 'es')}; w, T, enl, ll = {}, {}, {}, ''
    for t in TOUR:
        for s in HOTELS:
            en, es = data[t, 'en'].get(s), data[t, 'es'].get(s)
            if not en or len(en[2]) != (2 if t == 'snk' else 1): sys.exit(f'MAL: {s} sin hora fija de {t}')
            if not es or es[1:3] != en[1:3]: sys.exit(f'MAL: hora distinta EN/ES en {s} {t}')
            for l, r in (('en', en), ('es', es)):
                o, h, x = page(t, l, s, r); w[o] = h; T[o] = x; enl.setdefault((t, l, r[1]), []).append((o.split('/')[-1], r[0]))
                if l == 'en': ll += f'- {x["faq"][0][0]} {x["faq"][0][1]} {x["faq"][1][1]} {D}{o}\n'
    for (t, l, z), xs in enl.items():  # enlaces: la tabla de la zona y la página del tour en cada hotel
        f = TOUR[t]['zona'][l].format(z); s = limpia(read(f)); anc = '<h2>How pickup works</h2>' if l == 'en' else '<h2>Cómo es la recogida</h2>'
        if s.count(anc) != 1: sys.exit(f'MAL: {f} sin ancla')
        tit = 'Your hotel in detail' if l == 'en' else 'Tu hotel en detalle'
        w[f] = s.replace(anc, A + f'<h2>{tit}</h2><p>' + ' · '.join(f'<a href="{o}">{e(n)}</a>' for o, n in xs) + '</p>' + Z + anc)
    for s in HOTELS:
        for l in ('en', 'es'):
            f = ('' if l == 'en' else 'es/') + ZPAG[l].format(s); q = limpia(read(f)); n = data['snk', l][s][0]
            i = q.index('</article>') if '</article>' in q else q.index('</main>')
            j = q.rfind('</div>', 0, i) if '</article>' in q else i
            a, b = (TOUR[t]['out'][l].format(s).split('/')[-1] for t in ('snk', 'cat'))
            blk = f'<p><a href="{a}">Snorkeling from {e(n)}</a> · <a href="{b}">Catalina Island from {e(n)}</a></p>' if l == 'en' else f'<p><a href="{a}">Snorkel desde {e(n)}</a> · <a href="{b}">Isla Catalina desde {e(n)}</a></p>'
            w[f] = q[:j] + A + blk + Z + q[j:]
    s = read('llms.txt')
    if LLH in s: s = s[:s.index(LLH)] + s[s.index(LLE) + len(LLE):]
    n = '## Party boat por hotel / Party boat by hotel'
    if s.count(n) != 1: sys.exit('MAL: llms.txt sin ancla')
    w['llms.txt'] = s.replace(n, LLH + ll + LLE + n)
    m = read('sitemap.xml')
    for t in TOUR:
        for x in HOTELS:
            fam = {k: TOUR[t]['out'][k].format(x) for k in ('en', 'es')}
            for f in fam.values():
                if f'<loc>{D}{f}</loc>' not in m:
                    alt = ''.join(f'<xhtml:link rel="alternate" hreflang="{k}" href="{D}{g}"/>' for k, g in fam.items()) + f'<xhtml:link rel="alternate" hreflang="x-default" href="{D}{fam["en"]}"/>'
                    m = m.replace('</urlset>', f'<url><loc>{D}{f}</loc><lastmod>2026-12-24</lastmod>{alt}</url>\n</urlset>')
    w['sitemap.xml'] = m
    for n in ('tools/indexables-lock.txt', 'tools/sitemap-lock.txt'):
        s = read(n); have = set(s.split('\n')); add = [f for f in T if f not in have]
        w[n] = s.rstrip('\n') + '\n' + '\n'.join(add) + '\n' if add else s
    return w, T

def main(check):
    bad = []; w, T = want(); body = lambda x: re.sub(r'<p class="fest" data-fest="24">.*?</p>', '', ''.join(re.findall('<title>.*?</title>', x)[:1]) + x.split('<main', 1)[-1].split('</main>')[0])  # la línea de festivos la pone festivos_catalina_sd_vip_24dic.py
    for f, s in w.items():
        p = R / f; cur = p.read_text(encoding='utf-8') if p.exists() else ''
        if check and f not in T and f.endswith('.html'): ok = A in cur  # otra herramienta puede tocar el resto de la página
        elif f in T: ok = bool(cur) and body(cur) == body(s) and 'noindex' not in cur.split('</head>')[0]
        else: ok = cur == s
        if not ok:
            if check: bad.append(f)
            else: p.write_text(s, encoding='utf-8')
    for f, t in T.items():
        if len(t['title']) > 70 or len(t['desc']) > 170: bad.append(f'{f}: título o descripción larga {len(t["title"])}/{len(t["desc"])}')
        for g, _ in t['links']:
            if not (R / f).parent.joinpath(g).exists(): bad.append(f'{f}: enlace roto {g}')
        if re.search(r'\btips?\b|propina|sells? out|se llena', re.sub(r'<[^>]+>', '', body(w[f])), re.I): bad.append(f + ': texto prohibido')
    if bad: print('MAL:', bad); sys.exit(1)
    print(f'OK snorkel y Catalina por hotel exacto: {len(T)} páginas')
main('--check' in sys.argv)
