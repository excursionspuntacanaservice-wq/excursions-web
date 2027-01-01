#!/usr/bin/env python3
"""1-ene-2027: Santo Domingo (EN, ES) y Saona VIP (EN, ES) por hotel exacto.

Dato: las páginas por hotel son las que suben en ChatGPT (18 % -> 36 % de sus llegadas) y estas dos excursiones se venden y no tenían ninguna.
Horas y punto: SOLO de la tabla "todas las excursiones" del hotel (tours-from-<hotel>.html), que es la del formulario; hotel sin hora fija no tiene página.
Precios: santo-domingo.html y saona-vip.html (Uvero Alto: Santo Domingo $85, VIP $135). Cap Cana y Macao: la VIP va por WhatsApp, sin página.
Medir 8-ene: citas de ChatGPT con hotel (base 0); 22-ene: impresiones y clics en Search Console (base 0).
Uso: python3 tools/sd_vip_hotel_01ene.py [--check]   (y después festivos_catalina_sd_vip_24dic.py)"""
import html, json, pathlib, re, sys
from urllib.parse import quote
R = pathlib.Path(__file__).resolve().parent.parent
D = 'https://excursionspuntacana.net/'
TOURS = ('sd', 'vip')
HOTELS = ['lopesan-serenity-bay', 'lopesan-costa-bavaro', 'lopesan-caoba-lagoon', 'barcelo-bavaro-palace', 'barcelo-bavaro-beach', 'majestic-colonial', 'majestic-elegance', 'majestic-mirage',
          'riu-republica', 'riu-palace-bavaro', 'riu-palace-punta-cana', 'riu-palace-macao', 'riu-bambu', 'riu-naiboa', 'occidental-caribe', 'occidental-punta-cana', 'royalton-bavaro', 'royalton-punta-cana',
          'royalton-splash-punta-cana', 'royalton-chic-punta-cana', 'catalonia-bavaro', 'serenade-punta-cana', 'sunscape-coco-punta-cana', 'hard-rock-punta-cana', 'dreams-macao', 'dreams-royal-beach',
          'bahia-principe', 'grand-palladium', 'iberostar-dominicana', 'iberostar-punta-cana', 'iberostar-selection-bavaro', 'impressive-punta-cana', 'melia-caribe-beach', 'bavaro-princess', 'punta-cana-princess',
          'caribe-deluxe-princess', 'ocean-blue-and-sand', 'vik-arena-blanca', 'vista-sol-punta-cana', 'whala-bavaro', 'live-aqua-punta-cana', 'excellence-punta-cana', 'excellence-el-carmen',
          'breathless-punta-cana', 'the-westin-puntacana', 'club-med-punta-cana']
SIN_VIP = {'dreams-macao'}
T = {'sd': {'langs': ('en', 'es'), 'slug': 'santo-domingo.html', 'foto': 'santo-domingo.html', 'precio': {'en': 'santo-domingo-tour-price.html', 'es': 'tour-santo-domingo-precio.html', 'fr': 'santo-domingo-tour-price.html'},
            'out': {'en': 'santo-domingo-tour-from-{}.html', 'es': 'es/tour-santo-domingo-desde-{}.html', 'fr': 'fr/santo-domingo-tour-from-{}.html'}},
     'vip': {'langs': ('en', 'es'), 'slug': 'saona-vip.html', 'foto': 'saona-vip.html', 'precio': {'en': 'saona-island-tours-compared.html', 'es': 'isla-saona-comparar-excursiones.html'},
             'out': {'en': 'saona-vip-from-{}.html', 'es': 'es/saona-vip-desde-{}.html'}}}
ZPAG = {'en': 'tours-from-{}.html', 'es': 'es/excursiones-desde-{}.html', 'fr': 'fr/tours-from-{}.html'}
SAONA = {'en': 'saona-island-from-{}.html', 'es': 'isla-saona-desde-{}.html', 'fr': 'saona-island-from-{}.html'}
SHELL = {'en': 'dune-buggy-from-bavaro-hotels.html', 'es': 'es/buggy-desde-hoteles-de-bavaro.html', 'fr': 'fr/dune-buggy-from-bavaro-hotels.html'}
A, Z = '<!--sv01-->', '<!--/sv01-->'
LLH, LLE = '## Santo Domingo y Saona VIP por hotel / Santo Domingo and Saona VIP by hotel\n', '<!-- fin santo domingo y vip por hotel -->\n'
e = lambda x: html.escape(x, quote=True)
read = lambda f: (R / f).read_text(encoding='utf-8')
limpia = lambda s: re.sub(re.escape(A) + '.*?' + re.escape(Z), '', s, flags=re.S)
mins = lambda t: int(re.match(r'(\d+)', t)[1]) * 60 + int(re.search(r'(?::| h )(\d\d)', t)[1])

def usd(n, l):
    s = f'{n:.2f}' if n % 1 else str(int(n))
    return s.replace('.', ',') + ' $' if l == 'fr' else '$' + s

def row(g, l):
    """(nombre, hora, punto, es zona de $85) de la tabla de excursiones del hotel"""
    s = read(ZPAG[l].format(g)); c = re.search(r'art-crumb.*?</nav>', s, re.S).group(0)
    n = html.unescape(re.findall(r'<span>([^<]+)</span>', c)[-1]).strip()
    m = re.search(r'<a href="santo-domingo\.html">[^<]*</a></td><td>(\d+(?::| h )\d\d(?: AM)?)(?: · ([^<]+))?</td><td>([^<]+)</td>', s)
    if not m: sys.exit(f'MAL: {g} {l} sin hora fija')
    return n, m[1], html.unescape(m[2] or ''), '85' in m[3]

def cerca(g, l, t):
    """los 4 hoteles de la lista con recogida más parecida (misma vuelta del transporte)"""
    a = mins(row(g, 'en')[1]); far = row(g, 'en')[3]
    c = [(abs(mins(row(x, 'en')[1]) - a), i, x) for i, x in enumerate(HOTELS) if x != g and row(x, 'en')[3] == far and not (t == 'vip' and x in SIN_VIP)]
    return [(T[t]['out'][l].format(x).split('/')[-1], row(x, l)[0], row(x, l)[1]) for _, _, x in sorted(c)[:4]]

def texts_sd(g, l):
    h, a, pt, far = row(g, l); p = 85 if far else 75; k = p / 2; u = lambda n: usd(n, l)
    P, K, fam, dos, cu = u(p), u(k), u(2 * p + 2 * k), u(2 * p), u(4 * p)
    if l == 'en':
        donde = f' ({pt})' if pt else ''
        x = dict(title=f'Santo Domingo tour from {h}: pickup {a}, {P}', desc=f'Santo Domingo day trip with pickup at {h} around {a}: {P} per adult, {K} kids 5–8. Los Tres Ojos, Colonial Zone, guide and lunch.', tour='Santo Domingo tour', kick='Santo Domingo · hotel pickup', h1=f'Santo Domingo tour from {h}: pickup time, price and how the day goes',
            intro=f'Excursions Punta Cana picks you up at <b>{e(h)}</b>{e(donde)} at about <b>{a}</b> and brings you back around 6:00–6:30 PM. It costs <b>{P} per adult</b> and <b>{K} for kids 5–8</b>; ages 0–4 go free. Hotel pickup, transport, guide and a Dominican lunch are included. A family of 2 adults and 2 kids aged 5–8 pays <b>{fam} in total</b>.' + (' From this area it runs from 2 people.' if far else '') + ' Free cancellation up to 24 hours before.',
            t1=f'Your day from {h}', th=('Time', 'What happens'), tr=[(f'About {a}', f'Pickup at {h}' + (f', {pt}' if pt else '') + '. The transport waits 10 minutes'), ('On the road', 'About 1 h 45 min with a guide in your language who explains Dominican culture'), ('First stop', 'Los Tres Ojos: you see the cave and its inscriptions. No swimming'), ('Midday', 'Colonial Zone with the guide: Catedral Primada, Alcázar de Colón and museums. Dominican lunch included'), ('Afternoon', 'More of the Colonial Zone and free time to shop or rest'), ('6:00–6:30 PM', f'Back at {h}, depending on traffic')], n1='We confirm your exact time and pickup point on WhatsApp the day before.',
            t2='What you pay', gh=('Group', 'Total'), gr=[('2 adults', dos), ('2 adults + 2 kids 5–8', fam), ('4 adults', cu)], n2='One final price in US dollars by card on Stripe. Nothing to pay at pickup. Ages 9 and up pay the adult price.',
            t3='Which day to choose', n3='It runs every day. On Mondays it is a panoramic tour, so if you want to go inside the museums choose any other day. You walk a good part of the day: wear comfortable shoes and bring sunscreen and a cap.',
            faq=[(f'What time is the Santo Domingo tour pickup at {h}?', f'Around {a}' + (f', {pt}' if pt else '') + '. We confirm the exact time on WhatsApp the day before.'), (f'How much is the Santo Domingo tour from {h}?', f'{P} per adult, {K} for kids 5 to 8 and free for ages 0 to 4. Hotel pickup, transport, guide and lunch are included.'),
                 (f'How long is the drive from {h} to Santo Domingo?', 'About 1 h 45 min each way, with a guide on board. You are back at the hotel around 6:00 to 6:30 PM.'), ('Does it visit Los Tres Ojos?', 'Yes, it is the first stop. You see the cave, its inscriptions and the monuments; there is no swimming.'),
                 ('Can I book for tomorrow?', 'Yes. Book online until 10:00 PM Punta Cana time the day before. You get your ticket by email right after paying and your exact pickup time on WhatsApp.'), ('Can I cancel?', 'Yes, free cancellation up to 24 hours before, with a full refund.')],
            links=[('santo-domingo-tour-dates.html', 'Every date the Santo Domingo tour runs'), ('santo-domingo-tour-price.html', 'Santo Domingo tour price by area')], cta=f'Book Santo Domingo · {P}', msg=f'Hi! I want to do the Santo Domingo tour from {h}. Date and people: ', fh='Ready for Santo Domingo?')
    else:
        x = dict(title=f'Tour a Santo Domingo desde {h}: {a}, {P}', desc=f'Excursión a Santo Domingo con recogida en {h} a eso de las {a}: {P} por adulto, {K} niños 5–8. Los Tres Ojos, Zona Colonial, guía y almuerzo.', tour='Tour a Santo Domingo', kick='Santo Domingo · recogida en el hotel', h1=f'Tour a Santo Domingo desde {h}: hora de recogida, precio y cómo es el día',
            intro=f'Excursions Punta Cana te recoge en <b>{e(h)}</b>{e(" (" + pt + ")" if pt else "")} a eso de las <b>{a}</b> y te deja de vuelta entre 6:00 y 6:30 PM. Cuesta <b>{P} por adulto</b> y <b>{K} por niño de 5 a 8 años</b>; de 0 a 4 van gratis. Incluye recogida en el hotel, transporte, guía y almuerzo dominicano. Una familia de 2 adultos y 2 niños de 5 a 8 paga <b>{fam} en total</b>.' + (' Desde esta zona sale a partir de 2 personas.' if far else '') + ' Cancelas gratis hasta 24 horas antes.',
            t1=f'Tu día saliendo de {h}', th=('Hora', 'Qué pasa'), tr=[(f'A eso de las {a}', f'Recogida en {h}' + (f', {pt}' if pt else '') + '. El transporte espera 10 minutos'), ('En camino', 'Cerca de 1 h 45 min con un guía en tu idioma que explica la cultura dominicana'), ('Primera parada', 'Los Tres Ojos: ves la cueva y sus inscripciones. No es para bañarse'), ('Mediodía', 'Zona Colonial con el guía: Catedral Primada, Alcázar de Colón y museos. Almuerzo dominicano incluido'), ('Tarde', 'Más Zona Colonial y tiempo libre para comprar o descansar'), ('6:00–6:30 PM', f'De vuelta en {h}, según el tráfico')], n1='La hora exacta y el punto de recogida se confirman por WhatsApp el día antes.',
            t2='Cuánto pagas', gh=('Grupo', 'Total'), gr=[('2 adultos', dos), ('2 adultos + 2 niños de 5 a 8', fam), ('4 adultos', cu)], n2='Un solo precio final en dólares, con tarjeta en Stripe. Nada que pagar en la recogida. Desde los 9 años se paga precio de adulto.',
            t3='Qué día te conviene', n3='Sale todos los días. Los lunes es un recorrido panorámico, así que si quieres entrar a los museos elige cualquier otro día. Se camina buena parte del día: lleva zapatos cómodos, protector solar y gorra.',
            faq=[(f'¿A qué hora recogen en {h} para Santo Domingo?', f'A eso de las {a}' + (f', {pt}' if pt else '') + '. La hora exacta se confirma por WhatsApp el día antes.'), (f'¿Cuánto cuesta el tour a Santo Domingo desde {h}?', f'{P} por adulto, {K} por niño de 5 a 8 años y gratis de 0 a 4. Incluye recogida, transporte, guía y almuerzo.'),
                 (f'¿Cuánto se tarda de {h} a Santo Domingo?', 'Cerca de 1 h 45 min por trayecto, con guía a bordo. Estás de vuelta en el hotel entre 6:00 y 6:30 PM.'), ('¿Incluye Los Tres Ojos?', 'Sí, es la primera parada. Ves la cueva, sus inscripciones y los monumentos; no es para bañarse.'),
                 ('¿Puedo reservar para mañana?', 'Sí. Reservas en línea hasta las 10:00 PM, hora de Punta Cana, del día antes. El ticket llega por correo apenas pagas y la hora exacta de recogida por WhatsApp.'), ('¿Puedo cancelar?', 'Sí, cancelación gratis hasta 24 horas antes, con reembolso completo.')],
            links=[('tour-santo-domingo-fechas.html', 'Todas las fechas en que sale'), ('tour-santo-domingo-precio.html', 'Precio del tour a Santo Domingo por zona')], cta=f'Reservar Santo Domingo · {P}', msg=f'¡Hola! Quiero el tour a Santo Domingo desde {h}. Fecha y personas: ', fh='¿Listo para Santo Domingo?')
    return dict(x, h=h, a=a, P=P)

def texts_vip(g, l):
    h, a, pt, far = row(g, l); uv = far; p, k = (135, 75) if uv else (120, 60); u = lambda n: usd(n, l); P, K, dos, fam = u(p), u(k), u(2 * p), u(2 * p + 2 * k)
    cl = ('$90 for 2–3 people, $85 from 4' if uv else '$75') if l == 'en' else ('$90 para 2–3 personas, $85 desde 4' if uv else '$75'); q = f' ({pt})' if pt else ''
    if l == 'en':
        x = dict(title=f'Small-group Saona VIP from {h}: {a}, {P}', desc=f'Saona Island VIP with pickup at {h} around {a}: speedboat all day, about 18 people, 4 beaches, lunch, beer and cocktails. {P} per adult.', tour='Saona VIP', kick='Saona Island VIP · small group', h1=f'Small-group Saona Island VIP from {h}: pickup time and price',
            intro=f'Excursions Punta Cana picks you up at <b>{e(h)}</b>{e(q)} at about <b>{a}</b> for Saona Island by <b>speedboat, in a group of about 18 people</b>, with <b>4 beaches</b> and the natural pool. It costs <b>{P} per adult</b> and <b>{K} for kids 5–8</b>; ages 0–4 go free. Lunch, beer, rum and cocktails are included. You are back at the hotel around 6:00 PM. Free cancellation up to 24 hours before.',
            t1=f'VIP or classic from {h}', th=('', 'Saona VIP', 'Classic Saona'), tr=[('Pickup', f'About {a}', f'About {a}'), ('Price per adult', P, cl), ('Boat', 'Speedboat all day', 'Catamaran out, motor catamaran back'), ('Group', 'About 18 people', 'Larger shared group'), ('Beaches', '4: La Palmilla, Catuano, El Toro and Mano Juan', '1'), ('Natural pool', 'Yes', 'Yes'), ('Drinks', 'Rum, beer, cocktails, juices and soft drinks', 'Rum, soft drinks and water')], n1='We confirm your exact time and pickup point on WhatsApp the day before. The transport waits 10 minutes.',
            t2='What you pay', gh=('Group', 'Total'), gr=[('2 adults', dos), ('2 adults + 2 kids 5–8', fam), ('4 adults', u(4 * p))], n2='One final price in US dollars by card on Stripe. Nothing to pay at pickup. Ages 9 and up pay the adult price.' + (' From Uvero Alto it runs from 2 people and the transport is included.' if uv else ''),
            t3='Who it suits', n3='Choose the VIP if you want less crowd, more beaches and time to swim at each stop. Choose the classic if you prefer to sail on a catamaran with music and pay less. Not included: piña colada and premium drinks. Bring a swimsuit, towel, sunscreen and a cap.',
            faq=[(f'What time is the Saona VIP pickup at {h}?', f'Around {a}{q}, the same schedule as the classic Saona. We confirm the exact time on WhatsApp the day before.'), (f'How much is the Saona VIP from {h}?', f'{P} per adult, {K} for kids 5 to 8 and free for ages 0 to 4. Hotel pickup, speedboat, 4 beaches, natural pool, lunch and drinks are included.'),
                 ('How many people go?', 'About 18 people on a speedboat, instead of a large shared catamaran.'), ('Can I book for tomorrow?', 'Yes. Book online until 10:00 PM Punta Cana time the day before. Your ticket arrives by email right after paying.'), ('Can I cancel?', 'Yes, free cancellation up to 24 hours before, with a full refund.')],
            links=[(SAONA[l].format(g), f'Classic Saona Island from {h}'), ('saona-island-tours-compared.html', 'Saona Island tours compared')], cta=f'Book Saona VIP · {P}', msg=f'Hi! I want the Saona VIP from {h}. Date and people: ', fh='Ready for 4 beaches in one day?')
    else:
        x = dict(title=f'Saona VIP en grupo pequeño desde {h}: {a}, {P}', desc=f'Isla Saona VIP con recogida en {h} a eso de las {a}: lancha rápida, unas 18 personas, 4 playas, almuerzo, cerveza y cócteles. {P} por adulto.', tour='Saona VIP', kick='Isla Saona VIP · grupo pequeño', h1=f'Isla Saona VIP en grupo pequeño desde {h}: hora de recogida y precio',
            intro=f'Excursions Punta Cana te recoge en <b>{e(h)}</b>{e(q)} a eso de las <b>{a}</b> para ir a Isla Saona en <b>lancha rápida, en un grupo de unas 18 personas</b>, con <b>4 playas</b> y la piscina natural. Cuesta <b>{P} por adulto</b> y <b>{K} por niño de 5 a 8 años</b>; de 0 a 4 van gratis. Incluye almuerzo, cerveza, ron y cócteles. Regresas al hotel a eso de las 6:00 PM. Cancelas gratis hasta 24 horas antes.',
            t1=f'VIP o clásica desde {h}', th=('', 'Saona VIP', 'Saona clásica'), tr=[('Recogida', f'A eso de las {a}', f'A eso de las {a}'), ('Precio por adulto', P, cl), ('Barco', 'Lancha rápida todo el día', 'Catamarán de ida, motomarán de vuelta'), ('Grupo', 'Unas 18 personas', 'Grupo compartido más grande'), ('Playas', '4: La Palmilla, Catuano, El Toro y Mano Juan', '1'), ('Piscina natural', 'Sí', 'Sí'), ('Bebidas', 'Ron, cerveza, cócteles, jugos y refrescos', 'Ron, refrescos y agua')], n1='La hora exacta y el punto de recogida se confirman por WhatsApp el día antes. El transporte espera 10 minutos.',
            t2='Cuánto pagas', gh=('Grupo', 'Total'), gr=[('2 adultos', dos), ('2 adultos + 2 niños de 5 a 8', fam), ('4 adultos', u(4 * p))], n2='Un solo precio final en dólares, con tarjeta en Stripe. Nada que pagar en la recogida. Desde los 9 años se paga precio de adulto.' + (' Desde Uvero Alto sale a partir de 2 personas, con el transporte incluido.' if uv else ''),
            t3='Para quién es', n3='Elige la VIP si quieres menos gente, más playas y tiempo para bañarte en cada parada. Elige la clásica si prefieres navegar en catamarán con música y pagar menos. No incluye piña colada ni bebidas premium. Lleva traje de baño, toalla, protector solar y gorra.',
            faq=[(f'¿A qué hora recogen en {h} para la Saona VIP?', f'A eso de las {a}{q}, el mismo horario que la Saona clásica. La hora exacta se confirma por WhatsApp el día antes.'), (f'¿Cuánto cuesta la Saona VIP desde {h}?', f'{P} por adulto, {K} por niño de 5 a 8 años y gratis de 0 a 4. Incluye recogida, lancha rápida, 4 playas, piscina natural, almuerzo y bebidas.'),
                 ('¿Cuántas personas van?', 'Unas 18 personas en lancha rápida, en vez de un catamarán grande compartido.'), ('¿Puedo reservar para mañana?', 'Sí. Reservas en línea hasta las 10:00 PM, hora de Punta Cana, del día antes. El ticket llega por correo apenas pagas.'), ('¿Puedo cancelar?', 'Sí, cancelación gratis hasta 24 horas antes, con reembolso completo.')],
            links=[(SAONA[l].format(g), f'Isla Saona clásica desde {h}'), ('isla-saona-comparar-excursiones.html', 'Comparar excursiones a Isla Saona')], cta=f'Reservar Saona VIP · {P}', msg=f'¡Hola! Quiero la Saona VIP desde {h}. Fecha y personas: ', fh='¿Listo para 4 playas en un día?')
    return dict(x, h=h, a=a, P=P)

COM = {'en': dict(home='Home', fq='Frequently asked questions', more='More information', near='Same route, similar pickup time', all='All tours from ', upd='Times and prices checked on January 1, 2027.', fp='Pick your date and pay by card. Free cancellation up to 24 hours before.', wa='Ask on WhatsApp'),
       'es': dict(home='Inicio', fq='Preguntas frecuentes', more='Más información', near='En la misma ruta, a una hora parecida', all='Todas las excursiones desde ', upd='Horas y precios revisados el 1 de enero de 2027.', fp='Elige tu fecha y paga con tarjeta. Cancelas gratis hasta 24 horas antes.', wa='Preguntar por WhatsApp')}

def table(th, tr):
    return '<div class="art-tbl"><table><thead><tr>' + ''.join(f'<th scope="col">{e(q)}</th>' for q in th) + '</tr></thead><tbody>' + ''.join('<tr><th scope="row">' + e(r[0]) + '</th>' + ''.join(f'<td>{e(q)}</td>' for q in r[1:]) + '</tr>' for r in tr) + '</tbody></table></div>'

def page(t, g, l):
    x = dict(COM[l], **(texts_sd if t == 'sd' else texts_vip)(g, l)); h = x['h']
    if len(x['title']) > 70: x['title'] = x['title'].replace('Small-group ', '').replace(' en grupo pequeño', '').replace('Santo Domingo tour from', 'Santo Domingo from').replace('pickup ', '').replace('départ ', '')
    x['links'] = [q for q in x['links'] + [(ZPAG[l].format(g).split('/')[-1], x['all'] + h)] if (R / ('' if l == 'en' else l) / q[0]).exists()]
    fam = {k: T[t]['out'][k].format(g) for k in T[t]['langs']}; out = fam[l]; url = D + out; base = D + ('' if l == 'en' else l + '/'); slug = T[t]['slug']
    head, body = read(SHELL[l]).split('</head>', 1); pre, rest = body.split('<main', 1); post = rest.split('</main>', 1)[1]
    head = re.sub(r'<link rel="(?:canonical|alternate)"[^>]*>\s*|<meta property="og:(?:title|description|url)"[^>]*>\s*|<meta name="(?:description|twitter:title|twitter:description)"[^>]*>\s*', '', head)
    head = re.sub(r'<script type="application/ld\+json">.*?</script>\s*', '', head, flags=re.S)
    def swap(q):
        for k in ('es', 'fr', 'pt', 'de', 'it', 'pl'):  # el selector de idioma: a la misma página o, si no existe, a la del tour
            s = SHELL.get(k, f'{k}/dune-buggy-from-bavaro-hotels.html'); q = q.replace(s, fam.get(k) or (f'{k}/{slug}' if (R / k / slug).exists() else f'{k}/saona-island.html'))
        return q.replace(SHELL['en'], fam['en'])
    foto = re.search(r'<meta property="og:image" content="([^"]*)"', read(T[t]['foto'])).group(1)
    head = re.sub(r'(<meta (?:property="og:image"|name="twitter:image") content=")[^"]*', lambda m: m.group(1) + foto, head)
    head, pre, post = swap(head), swap(pre), swap(post)
    alt = ''.join(f'<link rel="alternate" hreflang="{k}" href="{D}{f}">' for k, f in fam.items()) + f'<link rel="alternate" hreflang="x-default" href="{D}{fam["en"]}">'
    ld = [{'@context': 'https://schema.org', '@type': 'FAQPage', 'inLanguage': l, 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': r}} for q, r in x['faq']]},
          {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': u} for i, (n, u) in enumerate([(x['home'], base), (x['tour'], base + slug), (h, url)])]}]
    head = re.sub(r'<title>.*?</title>', lambda m: f'<title>{e(x["title"])}</title><meta name="description" content="{e(x["desc"])}"><link rel="canonical" href="{url}">{alt}<meta property="og:title" content="{e(x["title"])}"><meta property="og:description" content="{e(x["desc"])}"><meta property="og:url" content="{url}">'
                  + ''.join('<script type="application/ld+json">' + json.dumps(q, ensure_ascii=False) + '</script>' for q in ld), head, count=1, flags=re.S)
    bk = f'{slug}?hotel={quote(h)}#bk-side'; wa = 'https://wa.me/18299621705?text=' + quote(x['msg']); par = lambda s: f'<p>{e(s)}</p>'; sec = lambda s, b: f'<h2>{e(s)}</h2>{b}'
    main = (f'<main id="main"><article class="art"><div class="wrap narrow"><nav class="art-crumb" aria-label="Breadcrumb"><a href="index.html">{x["home"]}</a><span aria-hidden="true">/</span><a href="{slug}">{x["tour"]}</a><span aria-hidden="true">/</span><span>{e(h)}</span></nav>'
        f'<p class="kick">{e(x["kick"])}</p><h1>{e(x["h1"])}</h1><p class="intro big">{x["intro"]}</p><p class="top-cta"><a class="btn btn-sea btn-lg" href="{bk}">{e(x["cta"])}</a></p>'
        + sec(x['t1'], table(x['th'], x['tr']) + par(x['n1'])) + sec(x['t2'], table(x['gh'], x['gr']) + par(x['n2'])) + sec(x['t3'], par(x['n3']))
        + sec(x['fq'], '<div class="faq">' + ''.join(f'<details><summary>{e(q)}</summary><p>{e(r)}</p></details>' for q, r in x['faq']) + '</div>')
        + sec(x['near'], '<p>' + ' · '.join(f'<a href="{f}">{e(n)}</a> {a}' for f, n, a in cerca(g, l, t)) + '</p>')
        + sec(x['more'], '<ul class="art-links">' + ''.join(f'<li><a href="{f}">{e(q)}</a></li>' for f, q in x['links']) + '</ul>') + f'<p class="art-upd">{e(x["upd"])}</p></div></article>'
        f'<section class="final"><div class="wrap final-in"><div><h2>{e(x["fh"])}</h2><p>{e(x["fp"])}</p></div><div class="final-b"><a class="btn btn-sea btn-lg hero-cta" href="{bk}">{e(x["cta"])}</a><a class="btn btn-wa btn-lg" href="{wa}" target="_blank" rel="noopener"><span>{e(x["wa"])}</span></a></div></div></section></main>')
    return out, head + '</head>' + pre + main + post, x

ENL = {('sd', 'en'): 'Santo Domingo tour from ', ('sd', 'es'): 'Tour a Santo Domingo desde ', ('sd', 'fr'): 'Excursion à Saint-Domingue depuis ', ('vip', 'en'): 'Small-group Saona VIP from ', ('vip', 'es'): 'Saona VIP en grupo pequeño desde '}

def want():
    w, P, ll, enl = {}, {}, '', {}
    for t in TOURS:
        for g in HOTELS:
            if t == 'vip' and g in SIN_VIP: continue
            for l in T[t]['langs']:
                o, s, x = page(t, g, l); w[o] = s; P[o] = x; enl.setdefault(ZPAG[l].format(g), []).append(f'<a href="{o.split("/")[-1]}">{ENL[t, l]}{e(x["h"])}</a>')
                enl.setdefault(('' if l == 'en' else l + '/') + T[t]['slug'], []).append((o.split('/')[-1], x['h'], x['a']))
                if l == 'en': ll += f'- {x["faq"][0][0]} {x["faq"][0][1]} {x["faq"][1][1]} {D}{o}\n'
    TT = {'en': 'Pickup at your hotel', 'es': 'Recogida en tu hotel', 'fr': 'Prise en charge à votre hôtel'}
    for f, xs in enl.items():
        q = limpia(read(f))
        if isinstance(xs[0], str):  # página del hotel
            i = q.index('</article>'); j = q.rindex('</div>', 0, i); w[f] = q[:j] + A + '<p>' + ' · '.join(xs) + '</p>' + Z + q[j:]
        else:  # página del tour: lista de hoteles con su hora, al final
            l = f.split('/')[0] if '/' in f else 'en'; j = q.index('</main>')
            w[f] = q[:j] + A + f'<section class="sec"><div class="wrap narrow"><h2>{TT[l]}</h2><p>' + ' · '.join(f'<a href="{o}">{e(n)}</a> {a}' for o, n, a in sorted(xs, key=lambda y: y[1])) + '</p></div></section>' + Z + q[j:]
    s = read('llms.txt')
    if LLH in s: w['llms.txt'] = s[:s.index(LLH)] + LLH + ll + LLE + s[s.index(LLE) + len(LLE):]
    else:
        n = '## Nado con delfines por hotel'  # el bloque de delfines va siempre el último
        if s.count(n) != 1: sys.exit('MAL: llms.txt sin ancla')
        w['llms.txt'] = s.replace(n, LLH + ll + LLE + '\n' + n)
    m = read('sitemap.xml')
    for f in P:
        if f'<loc>{D}{f}</loc>' in m: continue
        t = 'vip' if 'vip' in f else 'sd'; g = next(g for g in HOTELS if f in [T[t]['out'][k].format(g) for k in T[t]['langs']]); fam = {k: T[t]['out'][k].format(g) for k in T[t]['langs']}
        alt = ''.join(f'<xhtml:link rel="alternate" hreflang="{k}" href="{D}{q}"/>' for k, q in fam.items()) + f'<xhtml:link rel="alternate" hreflang="x-default" href="{D}{fam["en"]}"/>'
        m = m.replace('</urlset>', f'<url><loc>{D}{f}</loc><lastmod>2027-01-01</lastmod>{alt}</url>\n</urlset>')
    w['sitemap.xml'] = m
    for n in ('tools/indexables-lock.txt', 'tools/sitemap-lock.txt'):
        s = read(n); have = set(s.split('\n')); add = [f for f in P if f not in have]
        w[n] = s.rstrip('\n') + '\n' + '\n'.join(add) + '\n' if add else s
    return w, P

def main(check):
    bad = []; w, P = want(); body = lambda q: re.sub(r'<p class="fest" data-fest="24">.*?</p>', '', ''.join(re.findall('<title>.*?</title>', q)[:1]) + q.split('<main', 1)[-1].split('</main>')[0])  # esa línea la pone festivos_catalina_sd_vip_24dic.py
    for f, s in w.items():
        p = R / f; cur = p.read_text(encoding='utf-8') if p.exists() else ''
        if check and f not in P and f.endswith('.html'): ok = A in cur
        elif f in P: ok = bool(cur) and body(cur) == body(s) and 'noindex' not in cur.split('</head>')[0]
        else: ok = cur == s
        if not ok:
            if check: bad.append(f)
            else: p.write_text(s, encoding='utf-8')
    for f, x in P.items():
        if len(x['title']) > 70 or len(x['desc']) > 175: bad.append(f'{f}: largo {len(x["title"])}/{len(x["desc"])}')
        for q, _ in x['links']:
            if not (R / f).parent.joinpath(q).exists(): bad.append(f'{f}: enlace roto {q}')
        if re.search(r'\btips?\b|propina|pourboire|sells? out|se llena', re.sub(r'<[^>]+>', '', body(w[f])), re.I): bad.append(f + ': texto prohibido')
    if bad: print('MAL:', len(bad), bad[:20]); sys.exit(1)
    print(f'OK Santo Domingo y Saona VIP por hotel: {len(P)} páginas')
if __name__ == '__main__': main('--check' in sys.argv)
