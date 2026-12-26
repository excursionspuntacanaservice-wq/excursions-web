#!/usr/bin/env python3
"""24-dic: Party Boat por hotel exacto (EN + ES) para los 5 hoteles que más usan los grupos de universitarios, enlaces y llms.txt.

La hora sale de party-boat-from-bavaro-hotels.html (la tabla de Party Boat), nunca de la de Saona; si un hotel no estuviera ahí, falla.
Precio: $65 por persona, 30 o más desde $55 (PRECIOS-Y-REGLAS.md, público desde el 21-dic). Solo añade.
Medir 15-feb: leads de 8+ personas que nombren uno de estos hoteles.
25-dic: MAS = otros 41 hoteles, página para parejas y amigos (hora y precio en el título, como las de Saona por hotel). Precio $65; $75 desde Uvero Alto,
Macao y Cap Cana, igual que el cobro (app.js). La hora sale de la tabla de su zona; sin hora fija, falla. Medir 21-ene: impresiones y clics (base 0).
Uso: python3 tools/party_hotel_exacto_24dic.py [--check]"""
import html, json, pathlib, re, sys
from urllib.parse import quote
R = pathlib.Path(__file__).resolve().parent.parent
D = 'https://excursionspuntacana.net/'
SHELL = {'en': 'party-boat-from-bavaro-hotels.html', 'es': 'es/party-boat-desde-hoteles-de-bavaro.html'}
HOTELS = ['riu-republica', 'occidental-caribe', 'occidental-punta-cana', 'barcelo-bavaro-palace', 'majestic-colonial']
ZONAS = ['bavaro', 'cabeza-de-toro', 'punta-cana', 'cap-cana', 'macao', 'uvero-alto']
LEJOS = {'cap-cana', 'macao', 'uvero-alto'}
ZSH = {'en': 'party-boat-from-{}-hotels.html', 'es': 'es/party-boat-desde-hoteles-de-{}.html'}
MAS = ['bahia-principe', 'barcelo-bavaro-beach', 'bavaro-princess', 'caribe-deluxe-princess', 'dreams-royal-beach', 'grand-palladium', 'iberostar-dominicana', 'iberostar-selection-bavaro', 'impressive-punta-cana',
       'lopesan-caoba-lagoon', 'lopesan-costa-bavaro', 'lopesan-serenity-bay', 'majestic-elegance', 'majestic-mirage', 'melia-caribe-beach', 'ocean-blue-and-sand', 'paradisus-palma-real', 'punta-cana-princess',
       'riu-bambu', 'riu-naiboa', 'riu-palace-bavaro', 'riu-palace-macao', 'riu-palace-punta-cana', 'royalton-bavaro', 'royalton-punta-cana', 'royalton-splash-punta-cana', 'secrets-royal-beach', 'vista-sol-punta-cana', 'whala-bavaro',
       'catalonia-bavaro', 'serenade-punta-cana', 'hyatt-zilara-cap-cana', 'secrets-cap-cana', 'hard-rock-punta-cana', 'dreams-macao',
       'breathless-punta-cana', 'excellence-el-carmen', 'excellence-punta-cana', 'live-aqua-punta-cana', 'royalton-chic-punta-cana', 'wyndham-alltra-punta-cana']
OUT = {'en': 'party-boat-from-{}.html', 'es': 'es/party-boat-desde-{}.html'}
ZONE = {'en': 'tours-from-{}.html', 'es': 'excursiones-desde-{}.html'}
e = lambda x: html.escape(x, quote=True)
read = lambda f: (R / f).read_text(encoding='utf-8')

def rows(l, z='bavaro'):
    """slug -> (nombre, hora barco 11:30, hora barco 2:30)"""
    pat = r'<a href="' + ZONE[l].replace('{}', '([a-z0-9-]+)') + r'">([^<]+)</a></td><td>(\d+:\d\d [AP]M) · [^<]*<br>(\d+:\d\d [AP]M) · '
    return {s: (html.unescape(n), a, b) for s, n, a, b in re.findall(pat, read(ZSH[l].format(z)))}

def texts(l, h, a, b, slug):
    if l == 'en': return dict(
        title=f'Party boat from {h}: pickup and price',
        desc=f'Party boat with pickup at {h}: $65 per person, from $55 for groups of 30+. Pickup {a} or {b}. 18+. Free cancellation up to 24 h before.',
        crumb=h, kick='Party boat · hotel pickup', h1=f'Party boat from {h}: pickup time and group price', cta='Book the party boat · $65', grp='Group price on WhatsApp',
        msg=f'Hi! Party boat group from {h}: people / date: ',
        intro=f'The hip hop party boat picks you up at <b>{h}</b> at about <b>{b}</b> for the 2:30 PM boat, or <b>{a}</b> for the 11:30 AM boat. It costs <b>$65 per person</b>, and <b>from $55 per person for groups of 30 or more</b>. Open bar of local drinks, music and a swim stop. <b>18+ only</b>. Free cancellation up to 24 hours before.',
        t1=f'Pickup at {h}', th=('Boat', 'Days', 'Approx. pickup'), tr=[('2:30 PM', 'Every day (January 1: time confirmed on WhatsApp)', b), ('11:30 AM', 'Monday, Wednesday, Friday', a)], n1='We confirm the exact time and pickup point on WhatsApp the day before. The transport waits 10 minutes.',
        t2='What your group pays', gh=('Group', 'Total'), gr=[('2 people', '$130'), ('10 people', '$650'), ('20 people', '$1,300'), ('30 or more', 'From $55 per person')], n2='Friends in other resorts? We do one pickup per hotel. For 30 or more we set up a private page for your group: each person pays their own spot by card and the organizer sees who has booked. <a href="/group-demo.html">See an example page</a>.',
        t3='What is included', n3='Hotel pickup and drop-off, about 3 hours on the boat, open bar with Dominican rum, beer, soft drinks and water, hip hop, reggaeton and dembow, and a swim stop. Bring a photo ID, towel and sunscreen.',
        faq=[(f'How much is a party boat for a group of 40 from {h}?', f'From $55 per person for a group of 30 or more, with pickup at {h} and the open bar included. Send us the number of people and the date on WhatsApp and we reply with your group price.'),
             (f'What time is pickup at {h}?', f'About {b} for the 2:30 PM boat, every day (January 1: time confirmed on WhatsApp), and about {a} for the 11:30 AM boat on Mondays, Wednesdays and Fridays. The exact time is confirmed the day before.'),
             ('Can everyone pay their own spot?', 'Yes. For groups of 30 or more we make a private page where each person pays by card on Stripe, so nobody collects money.'),
             ('Do we need to be 21?', 'No. The party boat is for adults 18 and older. Everyone needs a photo ID.'),
             ('Can we cancel?', 'Yes, free cancellation up to 24 hours before, with a full refund.')],
        fq='Frequently asked questions', more='More information',
        links=[('punta-cana-reading-week-party-boat.html', 'Reading week 2027 party boat'), ('punta-cana-spring-break-party-boat.html', 'Spring break party boat'), ('punta-cana-party-boat-large-groups.html', 'Party boat for large groups'), (ZONE[l].format(slug), f'All tours from {h}'), ('party-boat-from-bavaro-hotels.html', 'Party boat pickup time at every Bávaro hotel')],
        upd='Prices and times checked on December 24, 2026.', home='Home', fh='Ready for the party boat?', fp='Pick your date and pay by card. For 30 or more, ask for your group price.')
    return dict(
        title=f'Party boat desde {h}: recogida y precio',
        desc=f'Party boat con recogida en {h}: $65 por persona, desde $55 en grupos de 30+. Recogida {a} o {b}. 18+. Cancelas gratis hasta 24 h antes.',
        crumb=h, kick='Party boat · recogida en el hotel', h1=f'Party boat desde {h}: hora de recogida y precio de grupo', cta='Reservar party boat · $65', grp='Precio de grupo por WhatsApp',
        msg=f'¡Hola! Grupo para el party boat desde {h}: personas / fecha: ',
        intro=f'El party boat te recoge en <b>{h}</b> a eso de la <b>{b}</b> para el barco de las 2:30 PM, o a las <b>{a}</b> para el de las 11:30 AM. Cuesta <b>$65 por persona</b>, y <b>desde $55 por persona en grupos de 30 o más</b>. Open bar de bebidas locales, música y parada para bañarse. <b>Solo mayores de 18</b>. Cancelas gratis hasta 24 horas antes.',
        t1=f'Recogida en {h}', th=('Barco', 'Días', 'Recogida aproximada'), tr=[('2:30 PM', 'Todos los días (el 1 de enero la hora se confirma por WhatsApp)', b), ('11:30 AM', 'Lunes, miércoles y viernes', a)], n1='La hora exacta y el punto de recogida se confirman por WhatsApp el día antes. El transporte espera 10 minutos.',
        t2='Cuánto paga tu grupo', gh=('Grupo', 'Total'), gr=[('2 personas', '$130'), ('10 personas', '$650'), ('20 personas', '$1,300'), ('30 o más', 'Desde $55 por persona')], n2='¿Amigos en otros hoteles? Hacemos una recogida por hotel. Para 30 o más preparamos una página privada del grupo: cada quien paga lo suyo con tarjeta y quien organiza ve quién ya reservó. <a href="/group-demo.html">Mira una página de ejemplo</a> (en inglés).',
        t3='Qué incluye', n3='Recogida y regreso al hotel, unas 3 horas en el barco, open bar con ron dominicano, cerveza, refrescos y agua, hip hop, reggaetón y dembow, y parada para bañarse. Lleva identificación con foto, toalla y protector solar.',
        faq=[(f'¿Cuánto cuesta un party boat para un grupo de 40 desde {h}?', f'Desde $55 por persona en grupos de 30 o más, con recogida en {h} y open bar incluidos. Escríbenos por WhatsApp cuántos son y la fecha y te damos el precio de tu grupo.'),
             (f'¿A qué hora recogen en {h}?', f'A eso de la {b} para el barco de las 2:30 PM, todos los días (el 1 de enero la hora se confirma por WhatsApp), y a las {a} para el de las 11:30 AM los lunes, miércoles y viernes. La hora exacta se confirma el día antes.'),
             ('¿Puede cada persona pagar lo suyo?', 'Sí. Para grupos de 30 o más hacemos una página privada donde cada persona paga con tarjeta en Stripe, así nadie tiene que recoger dinero.'),
             ('¿Hay que tener 21 años?', 'No. El party boat es para mayores de 18. Todos necesitan una identificación con foto.'),
             ('¿Podemos cancelar?', 'Sí, cancelación gratis hasta 24 horas antes, con reembolso completo.')],
        fq='Preguntas frecuentes', more='Más información',
        links=[('spring-break-party-boat-punta-cana.html', 'Party boat de spring break'), ('party-boat-grupos-grandes-punta-cana.html', 'Party boat para grupos grandes'), (ZONE[l].format(slug), f'Todas las excursiones desde {h}'), ('party-boat-desde-hoteles-de-bavaro.html', 'Hora de recogida del party boat en cada hotel de Bávaro')],
        upd='Precios y horas revisados el 24 de diciembre de 2026.', home='Inicio', fh='¿Listo para el party boat?', fp='Elige tu fecha y paga con tarjeta. Si son 30 o más, pide el precio de tu grupo.')

def texts2(l, h, a, b, slug, z):
    p = 75 if z in LEJOS and slug != 'hard-rock-punta-cana' else 65; en = l == 'en'; usd = lambda n: f'${n:,}'; P = usd(p); zp = ZSH[l].format(z).split('/')[-1]
    la = lambda x: 'la' if x.startswith('1:') else 'las'
    hay = lambda f: (R / ('' if en else 'es') / f).exists()
    otros = [(f'snorkeling-from-{slug}.html', f'Snorkeling from {h}'), (f'saona-island-from-{slug}.html', f'Saona Island from {h}')] if en else [(f'snorkel-desde-{slug}.html', f'Snorkel desde {h}'), (f'isla-saona-desde-{slug}.html', f'Isla Saona desde {h}')]
    c = dict(crumb=h, tr=[('2:30 PM', 'Every day (January 1: time confirmed on WhatsApp)' if en else 'Todos los días (el 1 de enero la hora se confirma por WhatsApp)', b), ('11:30 AM', 'Monday, Wednesday, Friday' if en else 'Lunes, miércoles y viernes', a)],
             gr=[(f'{n} people' if en else f'{n} personas', usd(p * n)) for n in (2, 4, 6, 10)], home='Home' if en else 'Inicio', fq='Frequently asked questions' if en else 'Preguntas frecuentes', more='More information' if en else 'Más información')
    if en: c.update(title=f'Party boat from {h}: {b} pickup, {P}', desc=f'Party boat with pickup at {h}: {P} per person, pickup about {b} or {a}. Open bar, music, swim stop. 18+. Free cancellation 24 h.',
        kick='Party boat · hotel pickup', h1=f'Party boat from {h}: pickup time and price', cta=f'Book the party boat · {P}', grp='Ask on WhatsApp', msg=f'Hi! Party boat from {h}. Date and people: ',
        intro=f'The hip hop party boat picks you up at <b>{h}</b> at about <b>{b}</b> for the 2:30 PM boat, or about <b>{a}</b> for the 11:30 AM boat. It costs <b>{P} per person</b> with hotel pickup and open bar included, so <b>two people pay {usd(2 * p)}</b>. <b>18+ only</b>. Free cancellation up to 24 hours before.',
        t1=f'Pickup at {h}', th=('Boat', 'Days', 'Approx. pickup'), n1='We confirm the exact time and pickup point on WhatsApp the day before. The transport waits 10 minutes.',
        t2='What you pay', gh=('Group', 'Total'), n2='One final price in US dollars by card on Stripe. Nothing to pay at pickup. Are you 30 or more? <a href="punta-cana-party-boat-large-groups.html">See how large groups work</a>.',
        t3='What is included', n3='Hotel pickup and drop-off, about 3 hours on the boat, open bar with Dominican rum, beer, soft drinks and water, hip hop, reggaeton and dembow, and a swim stop. Bring a photo ID, towel and sunscreen.',
        faq=[(f'What time is party boat pickup at {h}?', f'About {b} for the 2:30 PM boat, every day (January 1: time confirmed on WhatsApp), and about {a} for the 11:30 AM boat on Mondays, Wednesdays and Fridays. We confirm the exact time the day before.'),
             (f'How much is the party boat from {h}?', f'{P} per person. Hotel pickup, about 3 hours on the boat and the open bar are included. Two people pay {usd(2 * p)}.'),
             ('Can I book for tomorrow?', 'Yes. Book online until 10:00 PM Punta Cana time the day before. You get your ticket by email right after paying and your exact pickup time on WhatsApp.'),
             ('How old do I have to be?', 'The party boat is for adults 18 and older. Everyone needs a photo ID.'), ('Can I cancel?', 'Yes, free cancellation up to 24 hours before, with a full refund.')],
        links=[('party-boat-dates.html', 'Every date this boat runs')] + [x for x in otros if hay(x[0])] + [(ZONE[l].format(slug), f'All tours from {h}'), (zp, 'Pickup time at nearby hotels')],
        upd='Prices and times checked on December 25, 2026.', fh='Ready for the party boat?', fp='Pick your date and pay by card. Free cancellation up to 24 hours before.')
    else: c.update(title=f'Party boat desde {h}: recogida {b}, {P}', desc=f'Party boat con recogida en {h}: {P} por persona, recogida {b} o {a}. Open bar, música y baño. 18+. Cancelas gratis 24 h antes.',
        kick='Party boat · recogida en el hotel', h1=f'Party boat desde {h}: hora de recogida y precio', cta=f'Reservar party boat · {P}', grp='Preguntar por WhatsApp', msg=f'¡Hola! Party boat desde {h}. Fecha y personas: ',
        intro=f'El party boat te recoge en <b>{h}</b> a eso de {la(b)} <b>{b}</b> para el barco de las 2:30 PM, o a eso de {la(a)} <b>{a}</b> para el de las 11:30 AM. Cuesta <b>{P} por persona</b> con recogida y open bar incluidos, así que <b>dos personas pagan {usd(2 * p)}</b>. <b>Solo mayores de 18</b>. Cancelas gratis hasta 24 horas antes.',
        t1=f'Recogida en {h}', th=('Barco', 'Días', 'Recogida aproximada'), n1='La hora exacta y el punto de recogida se confirman por WhatsApp el día antes. El transporte espera 10 minutos.',
        t2='Cuánto pagas', gh=('Grupo', 'Total'), n2='Un solo precio final en dólares, con tarjeta en Stripe. Nada que pagar en la recogida. ¿Son 30 o más? <a href="party-boat-grupos-grandes-punta-cana.html">Mira cómo funciona para grupos grandes</a>.',
        t3='Qué incluye', n3='Recogida y regreso al hotel, unas 3 horas en el barco, open bar con ron dominicano, cerveza, refrescos y agua, hip hop, reggaetón y dembow, y parada para bañarse. Lleva identificación con foto, toalla y protector solar.',
        faq=[(f'¿A qué hora recogen en {h} para el party boat?', f'A eso de {la(b)} {b} para el barco de las 2:30 PM, todos los días (el 1 de enero la hora se confirma por WhatsApp), y a eso de {la(a)} {a} para el de las 11:30 AM los lunes, miércoles y viernes. La hora exacta se confirma el día antes.'),
             (f'¿Cuánto cuesta el party boat desde {h}?', f'{P} por persona. Incluye recogida en el hotel, unas 3 horas en el barco y open bar. Dos personas pagan {usd(2 * p)}.'),
             ('¿Puedo reservar para mañana?', 'Sí. Reservas en línea hasta las 10:00 PM, hora de Punta Cana, del día antes. El ticket llega por correo apenas pagas y la hora exacta de recogida por WhatsApp.'),
             ('¿Qué edad hay que tener?', 'El party boat es para mayores de 18. Todos necesitan una identificación con foto.'), ('¿Puedo cancelar?', 'Sí, cancelación gratis hasta 24 horas antes, con reembolso completo.')],
        links=[('party-boat-fechas.html', 'Todas las fechas en que sale')] + [x for x in otros if hay(x[0])] + [(ZONE[l].format(slug), f'Todas las excursiones desde {h}'), (zp, 'Hora de recogida en hoteles cercanos')],
        upd='Precios y horas revisados el 25 de diciembre de 2026.', fh='¿Listo para el party boat?', fp='Elige tu fecha y paga con tarjeta. Cancelas gratis hasta 24 horas antes.')
    if len(c['desc']) > 165: c['desc'] = c['desc'].replace(' Free cancellation 24 h.', '').replace(' Cancelas gratis 24 h antes.', '')
    return c

def table(th, tr):
    return '<div class="art-tbl"><table><thead><tr>' + ''.join(f'<th scope="col">{e(x)}</th>' for x in th) + '</tr></thead><tbody>' + ''.join('<tr><th scope="row">' + e(r[0]) + '</th>' + ''.join(f'<td>{e(x)}</td>' for x in r[1:]) + '</tr>' for r in tr) + '</tbody></table></div>'

def page(l, slug, data, z=None):
    h, a, b = data; t = texts2(l, h, a, b, slug, z) if z else texts(l, h, a, b, slug); out = OUT[l].format(slug); url = D + out
    fam = {k: OUT[k].format(slug) for k in OUT}
    s = read(SHELL[l])
    s = re.sub(r'<!--ph2[45]-->.*?<!--/ph2[45]-->', '', s, flags=re.S)
    head, body = s.split('</head>', 1); pre, rest = body.split('<main', 1); post = rest.split('</main>', 1)[1]
    head = re.sub(r'<link rel="(?:canonical|alternate)"[^>]*>\s*|<meta property="og:(?:title|description|url)"[^>]*>\s*|<meta name="description"[^>]*>\s*', '', head)
    head = re.sub(r'<script type="application/ld\+json">.*?</script>\s*', '', head, flags=re.S)
    def swap(x):
        for k in ('es', 'en'): x = x.replace(SHELL[k], fam[k])
        return x
    head, pre, post = swap(head), swap(pre), swap(post)
    alt = ''.join(f'<link rel="alternate" hreflang="{k}" href="{D}{f}">' for k, f in fam.items()) + f'<link rel="alternate" hreflang="x-default" href="{D}{fam["en"]}">'
    base = D + ('' if l == 'en' else 'es/')
    ld = [{'@context': 'https://schema.org', '@type': 'FAQPage', 'inLanguage': l, 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': x}} for q, x in t['faq']]},
          {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': t['home'], 'item': base}, {'@type': 'ListItem', 'position': 2, 'name': 'Party boat', 'item': base + 'party-boat.html'}, {'@type': 'ListItem', 'position': 3, 'name': h, 'item': url}]}]
    head = re.sub(r'<title>.*?</title>', lambda m: f'<title>{e(t["title"])}</title><meta name="description" content="{e(t["desc"])}"><link rel="canonical" href="{url}">{alt}<meta property="og:title" content="{e(t["title"])}"><meta property="og:description" content="{e(t["desc"])}"><meta property="og:url" content="{url}">'
                  + ''.join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False) + '</script>' for x in ld), head, count=1, flags=re.S)
    book = f'party-boat.html?hotel={quote(h)}#bk-side'; wa = 'https://wa.me/18299621705?text=' + quote(t['msg'])
    btn = f'<a class="btn btn-sea btn-lg" href="{book}">{e(t["cta"])}</a> <a class="btn btn-lg" href="{wa}" target="_blank" rel="noopener" data-ev="grp_wa_top">{e(t["grp"])}</a>'
    main = (f'<main id="main"><article class="art"><div class="wrap narrow"><nav class="art-crumb" aria-label="Breadcrumb"><a href="index.html">{t["home"]}</a><span aria-hidden="true">/</span><a href="party-boat.html">Party boat</a><span aria-hidden="true">/</span><span>{e(h)}</span></nav>'
        f'<p class="kick">{e(t["kick"])}</p><h1>{e(t["h1"])}</h1><p class="intro big">{t["intro"]}</p><p class="top-cta">{btn}</p>'
        f'<h2>{e(t["t1"])}</h2>{table(t["th"], t["tr"])}<p>{t["n1"]}</p><h2>{e(t["t2"])}</h2>{table(t["gh"], t["gr"])}<p>{t["n2"]}</p><h2>{e(t["t3"])}</h2><p>{t["n3"]}</p>'
        f'<h2>{e(t["fq"])}</h2><div class="faq">' + ''.join(f'<details><summary>{e(q)}</summary><p>{e(x)}</p></details>' for q, x in t['faq']) + '</div>'
        f'<h2>{e(t["more"])}</h2><ul class="art-links">' + ''.join(f'<li><a href="{f}">{e(x)}</a></li>' for f, x in t['links']) + f'</ul><p class="art-upd">{e(t["upd"])}</p></div></article>'
        f'<section class="final"><div class="wrap final-in"><div><h2>{e(t["fh"])}</h2><p>{e(t["fp"])}</p></div><div class="final-b"><a class="btn btn-sea btn-lg hero-cta" href="{book}">{e(t["cta"])}</a><a class="btn btn-wa btn-lg" href="{wa}" target="_blank" rel="noopener"><span>{e(t["grp"])}</span></a></div></div></section></main>')
    return out, head + '</head>' + pre + main + post, t

A, Z = '<!--ph24-->', '<!--/ph24-->'
LINKS = {  # página existente -> (idioma, ancla delante de la que va el bloque, título)
    'party-boat-from-bavaro-hotels.html': ('en', '<h2>How pickup works</h2>', 'Party boat for groups, by hotel'),
    'es/party-boat-desde-hoteles-de-bavaro.html': ('es', '<h2>Cómo es la recogida</h2>', 'Party boat para grupos, por hotel'),
    'punta-cana-reading-week-party-boat.html': ('en', '<h2>How it works for your group</h2>', 'Pickup time at your hotel'),
    'punta-cana-spring-break-party-boat.html': ('en', '<h2>How it works for your group</h2>', 'Pickup time at your hotel'),
    'es/spring-break-party-boat-punta-cana.html': ('es', None, 'Hora de recogida en tu hotel'),
}
B, Y = '<!--ph25-->', '<!--/ph25-->'
MH, ME = '## Hora y precio del Party boat por hotel / Party boat pickup time and price by hotel\n', '<!-- fin party boat hora por hotel -->\n'
LLH, LLE = '## Party boat por hotel / Party boat by hotel\n', '<!-- fin party boat por hotel -->\n'

def want():
    data = {l: rows(l) for l in OUT}; w, T = {}, {}
    for l in OUT:
        for s in HOTELS:
            if s not in data[l]: sys.exit(f'MAL: {s} sin hora de Party Boat en {SHELL[l]}')
            if data[l][s][1:] != data['en'][s][1:]: sys.exit(f'MAL: hora distinta EN/ES en {s}')
            o, h, t = page(l, s, data[l][s]); w[o] = h; T[o] = t
    mas, ml = {l: {} for l in OUT}, ''
    for z in ZONAS:
        dz = {l: rows(l, z) for l in OUT}
        for s in MAS:
            if s not in dz['en']: continue
            if s not in dz['es'] or dz['es'][s][1:] != dz['en'][s][1:]: sys.exit(f'MAL: hora distinta EN/ES en {s}')
            for l in OUT:
                o, h, t = page(l, s, dz[l][s], z); w[o] = h; T[o] = t; mas[l].setdefault(z, []).append((o.split('/')[-1], dz[l][s][0]))
                if l == 'en': ml += f'- {t["faq"][0][0]} {t["faq"][0][1]} {t["faq"][1][1]} {D}{o}\n'
    if sum(map(len, mas['en'].values())) != len(MAS): sys.exit(f'MAL: hoteles sin hora fija: {set(MAS) - {x[0][16:-5] for v in mas["en"].values() for x in v}}')
    for f, (l, anchor, title) in LINKS.items():
        s = re.sub(re.escape(A) + '.*?' + re.escape(Z), '', read(f), flags=re.S)
        if anchor is None: anchor = re.findall(r'<h2>[^<]*</h2>', s)[1]
        if s.count(anchor) != 1: sys.exit(f'MAL: {f} sin ancla')
        blk = f'<h2>{title}</h2><p>' + ' · '.join(f'<a href="{OUT[l].format(x).split("/")[-1]}">{e(data[l][x][0])}</a>' for x in HOTELS) + '</p>'
        w[f] = s.replace(anchor, A + blk + Z + anchor)
    for l in OUT:  # cada página de zona enlaza sus hoteles
        for z, xs in mas[l].items():
            f = ZSH[l].format(z); s = re.sub(re.escape(B) + '.*?' + re.escape(Y), '', w.get(f) or read(f), flags=re.S); k = s.rindex('</div></article>')
            w[f] = s[:k] + B + f'<h2>{"Party boat page for your hotel" if l == "en" else "Party boat: la página de tu hotel"}</h2><ul class="art-links">' + ''.join(f'<li><a href="{g}">{e(n)}</a></li>' for g, n in xs) + '</ul>' + Y + s[k:]
    s = read('llms.txt')
    if MH in s: s = s[:s.index(MH)] + s[s.index(ME) + len(ME):]
    if LLH in s: s = s[:s.index(LLH)] + s[s.index(LLE) + len(LLE):]
    ll = LLH + ''.join(f'- Party boat for a group of 40 from {data["en"][x][0]}: from 55 USD per person for 30 or more (65 USD per person for smaller groups), 18+, open bar of local drinks and hotel pickup included; pickup about {data["en"][x][2]} for the 2:30 PM boat. Each person can pay their own spot on a private group page: {D}{OUT["en"].format(x)}\n' for x in HOTELS) + LLE
    n = '## Fechas festivas 2026–27'
    if s.count(n) != 1: sys.exit('MAL: llms.txt sin ancla')
    w['llms.txt'] = s.replace(n, ll + MH + ml + ME + n)
    m = read('sitemap.xml')
    for x in HOTELS + MAS:
        fam = {k: OUT[k].format(x) for k in OUT}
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
    bad = []; w, T = want(); body = lambda x: x.split('<main', 1)[-1].split('</main>')[0]
    for f, s in w.items():
        p = R / f; cur = p.read_text(encoding='utf-8') if p.exists() else ''
        same = bool(cur) and body(cur) == body(s) and 'noindex' not in cur.split('</head>')[0] if f in T else cur == s
        if not same:
            if check: bad.append(f)
            else: p.write_text(s, encoding='utf-8')
    for f, t in T.items():
        if len(t['title']) > 70 or len(t['desc']) > 165: bad.append(f'{f}: título o descripción larga {len(t["title"])}/{len(t["desc"])}')
        for g, _ in t['links']:
            if not (R / f).parent.joinpath(g).exists(): bad.append(f'{f}: enlace roto {g}')
        if re.search(r'\btips?\b|propina|sells? out|se llena|\$50\b', re.sub(r'<[^>]+>', '', body(w[f])), re.I): bad.append(f + ': texto prohibido')
    if bad: print('MAL:', bad); sys.exit(1)
    print(f'OK Party Boat por hotel exacto: {len(T)} páginas')
main('--check' in sys.argv)
