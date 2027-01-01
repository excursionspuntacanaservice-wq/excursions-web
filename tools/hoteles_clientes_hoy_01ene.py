#!/usr/bin/env python3
"""1-ene-2027: lo que buscan quienes ya compran y no tenía página.
1) Isla Saona desde Sol Caribe Suites y Hotel Cortecito Inn (EN, ES). Punto: Sol Caribe = entrada de Plaza Turquesa 7:45 AM (confirmado por el
   transporte el 1-ene); Cortecito Inn = entrada de Vista Sol 7:30 AM (tabla). Caminata medida en Google Maps el 1-ene (4 min/300 m y 8 min/600 m).
2) Nombre actual del hotel en su página (Iberostar Waves, Bahia Principe Escape Ambar, Grand Sirenis): es el MISMO edificio, así que no se duplica la página.
3) "Tours para hoy" (EN, ES): 58 % compra para 0–1 día. Dice la verdad: hoy solo por WhatsApp; Saona en línea hasta las 4 AM.
Medir 8-ene (sesiones de ChatGPT y Google en páginas de hotel EN, base 23 en 3 días). Correr antes que festivos_catalina_sd_vip_24dic.py.
Uso: python3 tools/hoteles_clientes_hoy_01ene.py [--check]"""
import html, importlib.util, json, pathlib, re, subprocess, sys
from urllib.parse import quote
R = pathlib.Path(__file__).resolve().parent.parent
_s = importlib.util.spec_from_file_location('ab', R / 'tools/airbnb_los_corales_19dic.py')
A = importlib.util.module_from_spec(_s); _s.loader.exec_module(A)
D = A.D
lee = lambda f: (R / f).read_text(encoding='utf-8')
def pon(f, s): (R / f).write_text(s, encoding='utf-8')
visible = lambda s: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s[s.index('<main'):s.index('</main>')])))

# nombre, slug, zona EN, zona ES, punto EN, punto ES, minutos, metros, hora
AL = [('Sol Caribe Suites', 'sol-caribe-suites', 'Los Corales, Bávaro', 'Los Corales, Bávaro', 'Plaza Turquesa', 'Plaza Turquesa', 4, 300, '7:45 AM', 'on Avenida Alemania', 'en la avenida Alemania'),
      ('Hotel Cortecito Inn', 'cortecito-inn', 'El Cortecito, Bávaro', 'El Cortecito, Bávaro', 'Vista Sol Punta Cana', 'Vista Sol Punta Cana', 8, 600, '7:30 AM', 'on Avenida Alemania', 'en la avenida Alemania')]

def conf(n, sl, z, ze, hp, hpe, mi, me, t, av, ave):
    en, es = f'saona-from-{sl}.html', f'es/isla-saona-desde-{sl}.html'
    return {'en': dict(src='saona-from-airbnb.html', out=en, lang='en', home='Home', saona='Saona Island',
        title=f'Saona Island from {n}: pickup {t}, {mi}-min walk, $75',
        desc=f'Saona Island pickup for {n}: around {t} at the {hp} entrance, {mi} minutes on foot. $75 per adult, free cancellation up to 24 h before.',
        crumb=n, kick=f'Saona Island · {n}', h1=f'Saona Island from {n}: pickup spot, time and price',
        intro=f'If you are staying at <b>{n}</b> ({z}), your pickup for Saona Island is at the <b>main entrance of {hp}</b>, {av}, about a <b>{mi}-minute walk ({me} m)</b> according to Google Maps. Be there by <b>{t}</b>; you are back around 6:00 PM. It costs <b>$75 per adult</b> and $37.50 for kids 5 to 8; ages 0 to 4 go free.',
        tmrw='<b>Going tomorrow?</b> Yes, $75 per adult. You can book and pay online until 4:00 AM Punta Cana time on the day of the tour. Your ticket arrives by email and WhatsApp right after you pay, and we confirm the exact time on WhatsApp the day before.',
        btn='Book Saona Island · $75', h2=f'Your pickup from {n}',
        rows=[('Where you stay', f'{n}, {z}'), ('Pickup spot', f'Main entrance of {hp}'), ('Walk', f'About {mi} minutes ({me} m), mostly flat'), ('Approx. pickup', t), ('Back', 'around 6:00 PM'), ('Price per adult', '$75'), ('Kids', 'Ages 5 to 8: $37.50 · 0 to 4: free'), ('Payment', 'Card, in US dollars, on Stripe. No cash.'), ('Cancellation', 'Free up to 24 hours before')],
        other_h='Why the bus does not stop at your door', other=f'The Saona bus stops at set pickup spots in {z}, not at every building. You get the exact spot with a map pin on WhatsApp. Staying somewhere else in the area? See <a href="saona-from-airbnb.html">Saona Island from an Airbnb or apartment</a>.',
        faq=[(f'Can I book Saona Island for tomorrow from {n}?', f'Yes, $75 per adult. You can book and pay online until 4:00 AM Punta Cana time on the day of the tour; pickup around {t} at the main entrance of {hp}. Your ticket arrives by email and WhatsApp right after you pay.'),
             (f'Where is the Saona Island pickup for {n}?', f'At the main entrance of {hp}, about {mi} minutes on foot ({me} m). We send the map pin and confirm the exact time on WhatsApp the day before.'),
             (f'What time is the pickup near {n}?', f'Around {t}. Please be there 10 minutes early.'),
             (f'How much is Saona Island from {n}?', '$75 per adult, $37.50 for kids 5 to 8 and free for ages 0 to 4. It includes transport, catamaran, natural pool, national park entrance, lunch and open bar with rum, soft drinks and water.')]),
     'es': dict(src='es/saona-desde-airbnb.html', out=es, lang='es', home='Inicio', saona='Isla Saona',
        title=f'Isla Saona desde {n}: recogida {t}, a {mi} min a pie, $75',
        desc=f'Recogida para Isla Saona desde {n}: {t} en la entrada de {hpe}, a {mi} min a pie. $75 por adulto, cancelación gratis hasta 24 h antes.',
        crumb=n, kick=f'Isla Saona · {n}', h1=f'Isla Saona desde {n}: punto de recogida, hora y precio',
        intro=f'Si te alojas en <b>{n}</b> ({ze}), tu recogida para Isla Saona es en la <b>entrada principal de {hpe}</b>, {ave}, a unos <b>{mi} minutos a pie ({me} m)</b> según Google Maps. Te recogemos a eso de las <b>{t}</b> y regresas hacia las 6:00 PM. Cuesta <b>$75 por adulto</b> y $37.50 por niño de 5 a 8 años; de 0 a 4 van gratis.',
        tmrw='<b>¿Vas mañana?</b> Sí, $75 por adulto. Puedes reservar y pagar en línea hasta las 4:00 AM (hora de Punta Cana) del mismo día del tour. El ticket llega por correo y WhatsApp al pagar, y el día antes te confirmamos la hora exacta por WhatsApp.',
        btn='Reservar Isla Saona · $75', h2=f'Tu recogida desde {n}',
        rows=[('Dónde te alojas', f'{n}, {ze}'), ('Punto de recogida', f'Entrada principal de {hpe}'), ('A pie', f'Unos {mi} minutos ({me} m), casi todo plano'), ('Recogida aproximada', t), ('Regreso', 'hacia las 6:00 PM'), ('Precio por adulto', '$75'), ('Niños', 'De 5 a 8 años: $37.50 · 0 a 4: gratis'), ('Pago', 'Tarjeta, en dólares, en Stripe. Sin efectivo.'), ('Cancelación', 'Gratis hasta 24 horas antes')],
        other_h='Por qué el bus no para en tu puerta', other=f'El bus de Saona para en puntos fijos de {ze}, no en cada edificio. Te mandamos el punto exacto con un pin de mapa por WhatsApp. ¿Te alojas en otro sitio cerca? Mira <a href="saona-desde-airbnb.html">Isla Saona desde un Airbnb o apartamento</a>.',
        faq=[(f'¿Puedo reservar Isla Saona para mañana desde {n}?', f'Sí, $75 por adulto. Puedes reservar y pagar en línea hasta las 4:00 AM (hora de Punta Cana) del mismo día del tour; la recogida es a eso de las {t} en la entrada principal de {hpe}. El ticket llega por correo y WhatsApp al pagar.'),
             (f'¿Dónde es la recogida para Isla Saona desde {n}?', f'En la entrada principal de {hpe}, a unos {mi} minutos a pie ({me} m). Te mandamos el pin del mapa y te confirmamos la hora exacta por WhatsApp el día antes.'),
             (f'¿A qué hora recogen cerca de {n}?', f'A eso de las {t}. Llega 10 minutos antes, por favor.'),
             (f'¿Cuánto cuesta Isla Saona desde {n}?', '$75 por adulto, $37.50 por niño de 5 a 8 años y gratis de 0 a 4. Incluye transporte, catamarán, piscina natural, entrada al parque nacional, almuerzo y barra libre de ron, refrescos y agua.')])}

# mismo hotel, otro nombre: (páginas, nombre de la página, nombre con el que reserva el cliente)
AKA = [('iberostar-punta-cana', 'iberostar-punta-cana', 'Iberostar Punta Cana', 'Iberostar Waves Punta Cana'), ('iberostar-dominicana', 'iberostar-dominicana', 'Iberostar Dominicana', 'Iberostar Waves Dominicana'),
       ('sirenis-punta-cana', 'sirenis-punta-cana', 'Sirenis Punta Cana', 'Grand Sirenis Punta Cana'), (None, 'bahia-principe-luxury-ambar', 'Bahia Principe Luxury Ambar', 'Bahia Principe Escape Ambar')]
def aka_files():
    for z, s, viejo, n in AKA:
        for f, l in ([(f'tours-from-{z}.html', 'en'), (f'es/excursiones-desde-{z}.html', 'es')] if z else []) + [(f'saona-island-from-{s}.html', 'en'), (f'es/isla-saona-desde-{s}.html', 'es')]:
            yield f, (f'<!--aka--><p class="aka"><b>Does your booking say {n}?</b> This is your hotel: {viejo} and {n} are the same resort, with the same pickup and the same price.</p><!--/aka-->' if l == 'en' else
                      f'<!--aka--><p class="aka"><b>¿Tu reserva dice {n}?</b> Este es tu hotel: {viejo} y {n} son el mismo resort, con la misma recogida y el mismo precio.</p><!--/aka-->')
def con_aka(f, b):
    s = re.sub(r'<!--aka-->.*?<!--/aka-->', '', lee(f), flags=re.S)
    i = s.index('</p>', s.index('class="tmrw"')) + 4
    return s[:i] + b + s[i:]

HOY = {'en': 'punta-cana-tours-today.html', 'es': 'es/excursiones-punta-cana-hoy.html'}
MAN = {'en': 'punta-cana-excursions-tomorrow.html', 'es': 'es/excursiones-punta-cana-manana.html'}
WA = {'en': 'https://wa.me/18299621705?text=' + quote('Hi! We want a tour for today. Our hotel is '), 'es': 'https://wa.me/18299621705?text=' + quote('¡Hola! Queremos una excursión para hoy. Nuestro hotel es ')}
H = {'en': dict(
  title='Punta Cana tours today: what you can still do and until what time', crumb='Tours for today', kick='Last minute · today', h1='Punta Cana tours today: what can still pick you up',
  desc='Same-day tours in Punta Cana: afternoon snorkeling $65, party boat $65 and buggy from $80, asked on WhatsApp before you pay. Saona Island books online until 4:00 AM of the same day.',
  intro='Yes, some tours can still pick you up today, but it depends on the time. <b>Before 4:00 AM</b> you can book <b>Saona Island</b> for today online. <b>In the morning</b>, the afternoon boats and the buggy are the realistic options, and we check them on <b>WhatsApp before you pay</b>. Full-day trips leave around 6 to 8 AM, so later than that, tomorrow is your day.',
  btn='Ask for a tour today on WhatsApp', h2='What time is it now in Punta Cana?', th=('If it is now', 'What you can still do today', 'How to book'),
  rows=[('Before 4:00 AM', '<a href="saona-island.html#bk-side">Saona Island</a>, full day, $75 per adult. Pickup 6:20 to 8:10 AM depending on your hotel', 'Online, until 4:00 AM'),
        ('Early morning', 'The tours that leave at noon or later: see the next table', 'WhatsApp'),
        ('Around noon', 'The 3:00 PM snorkeling boat (adults only), the 2:30 PM party boat and the 3:00 PM buggy', 'WhatsApp'),
        ('After 2:00 PM', 'Most pickups have already left. Book tonight for tomorrow', '<a href="punta-cana-excursions-tomorrow.html">Tours for tomorrow</a>')],
  h3='Tours that leave at noon or later', th2=('Tour', 'Departure', 'Pickup, Riu Bambu example', 'Price'),
  rows2=[('<a href="snorkeling-punta-cana.html">Catamaran snorkeling, family boat</a>', '12:00 PM', '10:55 AM', '$65 adult · ages 2–11 $32.50'),
         ('<a href="snorkeling-punta-cana.html">Catamaran snorkeling, adults only</a>', '3:00 PM', '1:55 PM', '$65'),
         ('<a href="party-boat.html">Party boat (18 and over)</a>', '2:30 PM', '1:25 PM', '$65'),
         ('<a href="buggy.html">Dune buggy or ATV in Macao</a>', '12:00 PM and 3:00 PM', '@B1 or @B2', '$80 single · $90 double')],
  nota='Your hotel may be earlier or later. Snorkeling and the party boat cost $75 from Uvero Alto, Macao and Cap Cana. Horseback riding and dolphins depend on the day: ask on WhatsApp.',
  h4='How a same-day booking works', p4='Send us your hotel, how many people and the ages of any kids. We ask the boat or the driver if they can still pick you up, and only then you get the payment link. You pay by card on Stripe and your ticket arrives by email and WhatsApp. If it cannot be done today, we tell you and offer tomorrow.',
  h5='What is too late for today', p5='Saona Island after 4:00 AM, Saona VIP, Catalina Island, Santo Domingo and Samaná: they leave early and take the whole day. You can book them tonight for tomorrow, online until 10:00 PM (Saona until 4:00 AM). Samaná does not run on Sundays and is booked on WhatsApp.',
  h6='One thing to know before you pay', p6='Free cancellation ends 24 hours before the tour. A tour for today is already inside those 24 hours, so once you pay it cannot be refunded or changed because of a change of plans.',
  fest='<b>January 1, 2027:</b> no tours today for New Year’s Day. Everything runs again from January 2.',
  more=[('punta-cana-excursions-tomorrow.html', 'Punta Cana excursions for tomorrow'), ('saona-tomorrow.html', 'Saona Island tomorrow'), ('saona-island-pickup-by-hotel.html', 'Pickup time by hotel'), ('punta-cana-excursion-prices.html', 'Prices of every tour')],
  faq=[('Can I book a tour in Punta Cana for today?', 'Sometimes. Saona Island can be booked online until 4:00 AM of the same day. For the noon and afternoon snorkeling boats, the 2:30 PM party boat or the buggy, write on WhatsApp +1 829 962 1705 and we check before you pay.'),
       ('What can I do in Punta Cana this afternoon?', 'Catamaran snorkeling at 3:00 PM (adults only), the party boat at 2:30 PM (18 and over) or a dune buggy at 3:00 PM, if we confirm your pickup on time.'),
       ('Does a same-day tour cost more?', 'No. It is the same price as any other day: snorkeling and party boat $65, buggy $80 single or $90 double.'),
       ('Can I still go to Saona Island today?', 'Only if it is before 4:00 AM. The bus leaves between 6:20 and 8:10 AM depending on your hotel. Later than that, book it for tomorrow.'),
       ('Can I get a refund on a tour for today?', 'No, because free cancellation ends 24 hours before. That is why we confirm your pickup before you pay.')],
  fh='Want to go today?', fp='Tell us your hotel and how many you are. We check the pickup before you pay.', b2='Book for tomorrow', upd='Times and prices checked on January 1, 2027.', mh='More information', fqh='Frequently asked questions'),
 'es': dict(
  title='Excursiones en Punta Cana hoy: qué puedes hacer y hasta qué hora', crumb='Excursiones para hoy', kick='Último momento · hoy', h1='Excursiones en Punta Cana hoy: qué te puede recoger todavía',
  desc='Excursiones para hoy en Punta Cana: snorkel de la tarde $65, Party Boat $65 y buggy desde $80, consultados por WhatsApp antes de pagar. Saona se reserva hasta las 4:00 AM del mismo día.',
  intro='Sí, algunos tours te pueden recoger hoy, pero depende de la hora. <b>Antes de las 4:00 AM</b> puedes reservar <b>Isla Saona</b> para hoy en línea. <b>Por la mañana</b>, lo realista son los barcos de la tarde y el buggy, y lo consultamos por <b>WhatsApp antes de que pagues</b>. Las excursiones de día completo salen entre las 6 y las 8 AM: si ya pasó esa hora, tu día es mañana.',
  btn='Preguntar por un tour para hoy', h2='¿Qué hora es ahora en Punta Cana?', th=('Si ahora es', 'Lo que todavía puedes hacer hoy', 'Cómo reservar'),
  rows=[('Antes de las 4:00 AM', '<a href="saona-island.html#bk-side">Isla Saona</a>, día completo, $75 por adulto. Recogida de 6:20 a 8:10 AM según tu hotel', 'En línea, hasta las 4:00 AM'),
        ('Temprano en la mañana', 'Todo lo que sale desde el mediodía: mira la tabla siguiente', 'WhatsApp'),
        ('Cerca del mediodía', 'El barco de snorkel de las 3:00 PM (solo adultos), el Party Boat de las 2:30 PM y el buggy de las 3:00 PM', 'WhatsApp'),
        ('Después de las 2:00 PM', 'Casi todas las recogidas ya salieron. Reserva esta noche para mañana', '<a href="excursiones-punta-cana-manana.html">Excursiones para mañana</a>')],
  h3='Tours que salen desde el mediodía', th2=('Excursión', 'Salida', 'Recogida, ejemplo Riu Bambu', 'Precio'),
  rows2=[('<a href="snorkeling-punta-cana.html">Snorkel en catamarán, barco familiar</a>', '12:00 PM', '10:55 AM', '$65 adulto · 2–11 años $32.50'),
         ('<a href="snorkeling-punta-cana.html">Snorkel en catamarán, solo adultos</a>', '3:00 PM', '1:55 PM', '$65'),
         ('<a href="party-boat.html">Party Boat (desde 18 años)</a>', '2:30 PM', '1:25 PM', '$65'),
         ('<a href="buggy.html">Buggy o ATV en Macao</a>', '12:00 PM y 3:00 PM', '@B1 o @B2', '$80 individual · $90 doble')],
  nota='Tu hotel puede ser antes o después. Snorkel y Party Boat cuestan $75 desde Uvero Alto, Macao y Cap Cana. El paseo a caballo y los delfines dependen del día: pregunta por WhatsApp.',
  h4='Cómo se reserva para el mismo día', p4='Mándanos tu hotel, cuántos son y la edad de los niños. Preguntamos al barco o al chofer si todavía te puede recoger, y solo entonces te llega el link de pago. Pagas con tarjeta en Stripe y el ticket llega por correo y WhatsApp. Si hoy no se puede, te lo decimos y te ofrecemos mañana.',
  h5='Lo que ya no da tiempo hoy', p5='Isla Saona después de las 4:00 AM, Saona VIP, Isla Catalina, Santo Domingo y Samaná: salen temprano y ocupan todo el día. Los reservas esta noche para mañana, en línea hasta las 10:00 PM (Saona hasta las 4:00 AM). Samaná no sale los domingos y se reserva por WhatsApp.',
  h6='Algo que debes saber antes de pagar', p6='La cancelación gratis termina 24 horas antes del tour. Un tour para hoy ya está dentro de esas 24 horas, así que una vez pagado no se devuelve ni se cambia por un cambio de planes.',
  fest='<b>1 de enero de 2027:</b> hoy no hay excursiones por Año Nuevo. Todo vuelve a salir desde el 2 de enero.',
  more=[('excursiones-punta-cana-manana.html', 'Excursiones en Punta Cana para mañana'), ('isla-saona-manana.html', 'Isla Saona mañana'), ('isla-saona-recogida-por-hotel.html', 'Hora de recogida por hotel'), ('precios-excursiones-punta-cana.html', 'Precios de todas las excursiones')],
  faq=[('¿Puedo reservar una excursión en Punta Cana para hoy?', 'A veces. Isla Saona se reserva en línea hasta las 4:00 AM del mismo día. Para los barcos de snorkel del mediodía y la tarde, el Party Boat de las 2:30 PM o el buggy, escribe al WhatsApp +1 829 962 1705 y lo consultamos antes de que pagues.'),
       ('¿Qué puedo hacer en Punta Cana esta tarde?', 'Snorkel en catamarán a las 3:00 PM (solo adultos), Party Boat a las 2:30 PM (desde 18 años) o buggy a las 3:00 PM, si confirmamos tu recogida a tiempo.'),
       ('¿Cuesta más reservar para el mismo día?', 'No. Es el mismo precio de cualquier día: snorkel y Party Boat $65, buggy $80 individual o $90 doble.'),
       ('¿Todavía puedo ir hoy a Isla Saona?', 'Solo si es antes de las 4:00 AM. El bus sale entre las 6:20 y las 8:10 AM según tu hotel. Si es más tarde, resérvala para mañana.'),
       ('¿Me devuelven el dinero de un tour para hoy?', 'No, porque la cancelación gratis termina 24 horas antes. Por eso confirmamos tu recogida antes de que pagues.')],
  fh='¿Quieres ir hoy?', fp='Dinos tu hotel y cuántos son. Consultamos la recogida antes de que pagues.', b2='Reservar para mañana', upd='Horas y precios revisados el 1 de enero de 2027.', mh='Más información', fqh='Preguntas frecuentes')}

def fila(tabla, k):  # hora publicada en app.js para el hotel del ejemplo
    a = lee('app.js'); i = a.index('\n    ' + tabla + ': [')
    return re.search(r"\['" + k + r"',([^\]]*)\]", a[i:])[1].replace("'", '').split(',')

def hoy(l):
    c = H[l]; s = lee(MAN[l]); f = HOY[l]; url = D + f; e = lambda x: html.escape(x, quote=True)
    head, body = s.split('</head>', 1)
    for a in ('en', 'es'): head = head.replace(MAN[a], HOY[a])
    head = re.sub(r'<title>[^<]*', lambda m: '<title>' + e(c['title']), head, count=1)
    head = re.sub(r'(<meta (?:name|property)="(?:og:|twitter:)?description" content=")[^"]*', lambda m: m[1] + e(c['desc']), head)
    head = re.sub(r'(<meta (?:name|property)="(?:og|twitter):title" content=")[^"]*', lambda m: m[1] + e(c['title']), head)
    m = re.search(r'(<script type="application/ld\+json">)(.*?)(</script>)', head, re.S); g = json.loads(m[2])['@graph']
    g = [x for x in g if x.get('@type') == 'TravelAgency'] + [
        {"@type": "FAQPage", "inLanguage": l, "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in c['faq']]},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": 'Home' if l == 'en' else 'Inicio', "item": D + ('' if l == 'en' else 'es/')}, {"@type": "ListItem", "position": 2, "name": c['crumb'], "item": url}]}]
    head = head[:m.start(2)] + json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False) + head[m.end(2):]
    b = fila('bg', 'riu bambu'); tb = lambda th, rs: '<div class="art-tbl"><table><thead><tr>' + ''.join(f'<th scope="col">{x}</th>' for x in th) + '</tr></thead><tbody>' + ''.join('<tr><th scope="row">' + r[0] + '</th>' + ''.join(f'<td>{x}</td>' for x in r[1:]) + '</tr>' for r in rs) + '</tbody></table></div>'
    r2 = [tuple(x.replace('@B1', b[1] + ' AM').replace('@B2', b[2] + ' PM') for x in r) for r in c['rows2']]
    wa = f'<a class="btn btn-wa btn-lg" style="color:#fff" href="{WA[l]}" target="_blank" rel="noopener"><span>{c["btn"]}</span></a>'
    main = (f'<main id="main"><article class="art"><div class="wrap narrow"><nav class="art-crumb" aria-label="Breadcrumb"><a href="index.html">{"Home" if l == "en" else "Inicio"}</a><span aria-hidden="true">/</span><span>{c["crumb"]}</span></nav>'
            f'<p class="kick">{c["kick"]}</p><h1>{c["h1"]}</h1><p class="intro big">{c["intro"]}</p><p class="top-cta">{wa}</p><p>{c["fest"]}</p>'
            f'<h2>{c["h2"]}</h2>{tb(c["th"], c["rows"])}<h2>{c["h3"]}</h2>{tb(c["th2"], r2)}<p>{c["nota"]}</p>'
            + ''.join(f'<h2>{c["h" + n]}</h2><p>{c["p" + n]}</p>' for n in '456')
            + f'<h2>{c["fqh"]}</h2><div class="faq">' + ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in c['faq']) + f'</div><h2>{c["mh"]}</h2><ul class="art-links">' + ''.join(f'<li><a href="{x}">{y}</a></li>' for x, y in c['more'])
            + f'</ul><p class="art-upd">{c["upd"]}</p></div></article><section class="final"><div class="wrap final-in"><div><h2>{c["fh"]}</h2><p>{c["fp"]}</p></div><div class="final-b"><a class="btn btn-sea btn-lg hero-cta" href="{MAN[l].split("/")[-1]}">{c["b2"]}</a>{wa}</div></div></section></main>')
    i, j = body.index('<main'), body.index('</main>') + 7
    pre, post = body[:i], body[j:]
    for a in ('en', 'es'): pre = pre.replace('/' + MAN[a], '/' + HOY[a])
    pre = re.sub(r'href="/[^"?]*\?lang=en" hreflang="en"', f'href="/{HOY["en"]}?lang=en" hreflang="en"', pre)
    return head + '</head>' + pre + main + post

def con_link(s, l):  # enlace junto al de "mañana" en las guías que ya lo tienen
    m, h = MAN[l].split('/')[-1], HOY[l].split('/')[-1]
    li = f'<li><a href="{h}">{H[l]["crumb"]}</a></li>'
    if l == 'en': li = li.replace('Tours for today', 'Punta Cana tours today')
    s = s.replace(li, '')
    return re.sub(r'(<li><a href="' + re.escape(m) + r'">[^<]*</a></li>)', lambda x: x[1] + li, s, count=1)

LLH, LLE = '## Excursiones para hoy, Sol Caribe Suites, Cortecito Inn y hoteles con otro nombre / Tours today and renamed hotels\n', '<!-- fin hoy y hoteles renombrados -->\n'
def bloque():
    o = [f'- Can I book a Punta Cana tour for today? {H["en"]["faq"][0][1]} {D}{HOY["en"]}', f'- ¿Puedo reservar una excursión para hoy? {H["es"]["faq"][0][1]} {D}{HOY["es"]}']
    for a in AL:
        for c in conf(*a).values(): o.append(f'- {c["faq"][1][0]} {c["faq"][1][1]} {c["faq"][2][1]} {c["faq"][3][1]} {D}{c["out"]}')
    for z, s, v, n in AKA: o.append(f'- {n} is the same resort as {v}: same pickup time and price. {D}saona-island-from-{s}.html')
    return LLH + '\n'.join(o) + '\n' + LLE + '\n'

NUEVAS = [c['out'] for a in AL for c in conf(*a).values()] + list(HOY.values())
SIN = ('saona-island-christmas-new-year.html', 'es/isla-saona-navidad-ano-nuevo.html')  # las regenera paginas_festivos_tour_desk_23dic.py
def guias(): return [(f, l) for l, pat in (('en', '*.html'), ('es', 'es/*.html')) for f in sorted(str(p.relative_to(R)) for p in R.glob(pat)) if f not in HOY.values() and f not in SIN and re.search(r'<li><a href="' + re.escape(MAN[l].split('/')[-1]) + '">', lee(f))]

def check():
    bad = []; sm, ll = lee('sitemap.xml'), lee('llms.txt')
    for f in NUEVAS:
        if not (R / f).exists(): bad.append(f + ' no existe'); continue
        s = lee(f); t = html.unescape(re.search('<title>([^<]*)', s)[1]); d = html.unescape(re.search('name="description" content="([^"]*)', s)[1])
        if len(t) > 75 or len(d) > 185: bad.append(f'{f}: título {len(t)} / descripción {len(d)}')
        if 'noindex' in s.split('</head>')[0] or f'canonical" href="{D}{f}"' not in s: bad.append(f + ' robots/canonical')
        if f'<loc>{D}{f}</loc>' not in sm or D + f not in ll: bad.append(f + ' fuera de sitemap o llms')
        for g in ('tools/indexables-lock.txt', 'tools/sitemap-lock.txt'):
            if f not in lee(g).splitlines(): bad.append(f'{f} fuera de {g}')
    for a in AL:
        for c in conf(*a).values():
            v = visible(lee(c['out']))
            for x in (a[8], f'{a[7]} m', '$75', '$37.50'):
                if x not in v: bad.append(f'{c["out"]} sin {x}')
    for l, f in HOY.items():
        if visible(lee(f)) != visible(hoy(l)): bad.append(f + ' distinto de su generador (o de la hora de app.js)')
    for f, b in aka_files():
        if b not in lee(f): bad.append(f + ' sin el nombre actual del hotel')
    for f, l in guias():
        if HOY[l].split('/')[-1] not in lee(f): bad.append(f + ' no enlaza la página de hoy')
    if bloque().strip() not in ll: bad.append('llms.txt')
    print('\n'.join(bad) or f'OK hoteles de clientes y tours para hoy: {len(NUEVAS)} páginas'); return bad

if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(1 if check() else 0)
    for a in AL:
        T = conf(*a); en, es = T['en']['out'], T['es']['out']
        for k, c in T.items():
            A.build(k, T, en, es); s = lee(c['out']).replace('2026-12-19', '2027-01-01'); i, j = s.index('<main'), s.index('</main>')
            m = re.sub(r'<p class="airbnb-(?:vc|zona)">.*?</p>', '', s[i:j]).replace('href="saona-island.html#bk-side"', f'href="saona-island.html?hotel={quote(a[0])}#bk-side"')
            m = m.replace('November 29, 2026', 'January 1, 2027').replace('29 de noviembre de 2026', '1 de enero de 2027')
            s = s[:i] + m + s[j:]
            pon(c['out'], s.replace('href="/es/saona-desde-airbnb.html"', f'href="/{es}"').replace('href="/saona-from-airbnb.html?lang=en"', f'href="/{en}?lang=en"'))
    for l, f in HOY.items(): pon(f, hoy(l))
    for f, b in aka_files(): pon(f, con_aka(f, b))
    for f, l in guias(): pon(f, con_link(lee(f), l))
    subprocess.run([sys.executable, str(R / 'tools/vip_junto_a_clasica_24dic.py')], check=True)
    for a, b in [(conf(*x)['en']['out'], conf(*x)['es']['out']) for x in AL] + [tuple(HOY.values())]:
        if f'<loc>{D}{a}</loc>' in lee('sitemap.xml'): continue
        A.sitemap(a, b); x = lee('sitemap.xml')
        for f in (a, b): x = x.replace(f'<loc>{D}{f}</loc><lastmod>2026-12-19', f'<loc>{D}{f}</loc><lastmod>2027-01-01')
        pon('sitemap.xml', x)
    for g in ('tools/indexables-lock.txt', 'tools/sitemap-lock.txt'):
        ls = lee(g).splitlines(); pon(g, '\n'.join(ls + [f for f in NUEVAS if f not in ls]) + '\n')
    s = lee('llms.txt'); n = '## Nado con delfines por hotel'
    s = re.sub(re.escape(LLH) + '.*?' + re.escape(LLE) + '\n', '', s, flags=re.S); assert s.count(n) == 1
    pon('llms.txt', s.replace(n, bloque() + n))
    sys.exit(1 if check() else 0)
