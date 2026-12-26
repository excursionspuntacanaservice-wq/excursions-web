#!/usr/bin/env python3
"""19-dic: páginas "Isla Saona desde <HOTEL EXACTO>" EN + ES y TouristTrip/Offer en las páginas de zona.

Hallazgo 19-dic (ChatGPT y Perplexity, "Saona mañana con recogida en <hotel>"): gana quien tiene UNA URL por
hotel exacto con hotel + hora + precio en el título (Funjet …/desde/riu-republica, Dominican Tours "desde Barceló
Bávaro Palace", islasaonard "pickup directly at Hard Rock"). Nuestras páginas "Saona desde tu hotel" son por cadena.

Datos (nada inventado):
- Hora y punto: tabla PK.isl de app.js (la misma del formulario y de Sofía), con la misma regla de coincidencia
  que pickupTime(): la clave más larga contenida en el nombre del hotel. Punto: L = lobby, B = barrera (entrada),
  M = meeting point de excursiones; sin letra = "entrada o lobby, se confirma por WhatsApp" (texto de las páginas
  de cadena).
- Precio: ZONE85 de app.js (Macao = Dreams Macao, $85; Hard Rock normal desde el 26-dic / niño $42.50; resto $75 / $37.50).
  Un hotel de Uvero Alto (regla +$15 con 2–3 personas) NO se crea aquí.
- Nombre y zona: los de la página de zona tours-from-<slug> / excursiones-desde-<slug> del mismo hotel; la
  fila de Isla Saona de esa página debe tener la MISMA hora y precio (si no, --check falla).
Sin reseñas ni AggregateRating. Idempotente. Uso: python3 tools/saona_hotel_exacto_19dic.py [--check]
"""
import html, json, re, sys, pathlib, urllib.parse
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import saona_macao_22dic as SM  # 22-dic: Saona desde Macao 1–3 pers. = $75 + $60 de transporte
R = pathlib.Path(__file__).resolve().parent.parent
D = 'https://excursionspuntacana.net/'
MARK = 'data-hotel-exacto="1"'

# slug de la página de zona, slug de la página nueva (solo cambia si choca con una página de cadena), cadena
HOTELS = [
    ('riu-republica', 'riu-republica', 'riu'),
    ('riu-palace-bavaro', 'riu-palace-bavaro', 'riu'),
    ('barcelo-bavaro-palace', 'barcelo-bavaro-palace', 'barcelo'),
    ('hard-rock-punta-cana', 'hard-rock-punta-cana', 'hard-rock'),
    ('dreams-macao', 'dreams-macao', 'hard-rock'),  # no hay página de cadena Dreams Macao: la de Macao es la de Hard Rock
    ('majestic-colonial', 'majestic-colonial', 'majestic'),
    ('occidental-caribe', 'occidental-caribe-bavaro', 'occidental-caribe'),  # saona-island-from-occidental-caribe ya existe (cadena)
    ('royalton-bavaro', 'royalton-bavaro', 'royalton'),
    ('lopesan-costa-bavaro', 'lopesan-costa-bavaro', None),  # no hay página de cadena Lopesan
    ('melia-caribe-beach', 'melia-caribe-beach', 'melia'),
]
# 21-dic: resto de hoteles con hora FIJA en la tabla y la misma hora/precio en su página de zona.
# Fuera a propósito: Cap Cana (mínimo 4 personas), Uvero Alto (precio por nº de personas), Grand Palladium
# (el punto de la tabla y el de su página de zona no coinciden) y los de hora "aprox. 7:05 – 8:00".
HOTELS_21 = [
    ('barcelo-bavaro-beach', 'barcelo-bavaro-beach', 'barcelo'),
    ('bavaro-princess', 'bavaro-princess', 'princess'),
    ('caribe-deluxe-princess', 'caribe-deluxe-princess', 'princess'),
    ('punta-cana-princess', 'punta-cana-princess', 'princess'),
    ('be-live-collection', 'be-live-collection', None),
    ('catalonia-bavaro', 'catalonia-bavaro', 'catalonia'),
    ('catalonia-royal-bavaro', 'catalonia-royal-bavaro', 'catalonia'),
    ('club-med-punta-cana', 'club-med-punta-cana', None),
    ('dreams-palm-beach', 'dreams-palm-beach', None),
    ('four-points-punta-cana', 'four-points-punta-cana', None),
    ('iberostar-dominicana', 'iberostar-dominicana', 'iberostar'),
    ('iberostar-punta-cana', 'iberostar-punta-cana', 'iberostar'),
    ('iberostar-selection-bavaro', 'iberostar-selection-bavaro', 'iberostar'),
    ('impressive-punta-cana', 'impressive-punta-cana', 'impressive'),
    ('lopesan-caoba-lagoon', 'lopesan-caoba-lagoon', None),
    ('lopesan-punta-cana', 'lopesan-punta-cana', None),
    ('lopesan-serenity-bay', 'lopesan-serenity-bay', None),
    ('lopesan-splash-cove', 'lopesan-splash-cove', None),
    ('majestic-elegance', 'majestic-elegance', 'majestic'),
    ('majestic-mirage', 'majestic-mirage', 'majestic'),
    ('natura-park', 'natura-park', None),
    ('occidental-punta-cana', 'occidental-punta-cana', None),
    ('ocean-blue-and-sand', 'ocean-blue-and-sand', 'ocean-blue'),
    ('radisson-blu-punta-cana', 'radisson-blu-punta-cana', None),
    ('riu-bambu', 'riu-bambu', 'riu'),
    ('riu-naiboa', 'riu-naiboa', 'riu'),
    ('riu-palace-macao', 'riu-palace-macao', 'riu'),
    ('riu-palace-punta-cana', 'riu-palace-punta-cana', 'riu'),
    ('royalton-punta-cana', 'royalton-punta-cana', 'royalton'),
    ('royalton-splash-punta-cana', 'royalton-splash-punta-cana', 'royalton'),
    ('serenade-punta-cana', 'serenade-punta-cana', None),
    ('sunscape-coco-punta-cana', 'sunscape-coco-punta-cana', None),
    ('the-westin-puntacana', 'the-westin-puntacana', None),
    ('tortuga-bay', 'tortuga-bay', None),
    ('vik-arena-blanca', 'vik-arena-blanca', None),
    ('vista-sol-punta-cana', 'vista-sol-punta-cana', None),
    ('whala-bavaro', 'whala-bavaro', None),
]
# 21-dic (2.ª tanda): Uvero Alto ($90 / niño $52.50, desde 2 personas; el $85 de 4+ no se escribe: check_uvero_15_17dic.py) y
# Cap Cana ($85 / $42.50, mínimo 4 personas), con la hora FIJA de la tabla. Regla de PRECIOS-Y-REGLAS.md §1 y app.js
# (UVERO, CAPC, zMin). Fuera: los de hora "aprox." (Secrets Tides, Wyndham Alltra) y los que ya tienen página propia
# con ese slug (Dreams Onyx, Secrets Cap Cana). Royalton Splash es Bávaro $75 (Carlos, 25-dic).
HOTELS_UVCC = [
    ('breathless-punta-cana', 'breathless-punta-cana', None),
    ('dreams-punta-cana', 'dreams-punta-cana', None),
    ('excellence-el-carmen', 'excellence-el-carmen', 'excellence'),
    ('excellence-punta-cana', 'excellence-punta-cana', 'excellence'),
    ('finest-punta-cana', 'finest-punta-cana', None),
    ('live-aqua-punta-cana', 'live-aqua-punta-cana', None),
    ('nickelodeon-punta-cana', 'nickelodeon-punta-cana', None),
    ('ocean-el-faro', 'ocean-el-faro', None),
    ('royalton-chic-punta-cana', 'royalton-chic-punta-cana', None),
    ('sirenis-punta-cana', 'sirenis-punta-cana', None),
    ('sivory-punta-cana', 'sivory-punta-cana', None),
    ('zoetry-agua', 'zoetry-agua', None),
    ('ancora-punta-cana', 'ancora-punta-cana', None),
    ('eden-roc-cap-cana', 'eden-roc-cap-cana', None),
    ('hyatt-zilara-cap-cana', 'hyatt-zilara-cap-cana', 'hyatt-cap-cana'),
    ('hyatt-ziva-cap-cana', 'hyatt-ziva-cap-cana', 'hyatt-cap-cana'),
    ('margaritaville-island-reserve-cap-cana', 'margaritaville-island-reserve-cap-cana', None),
    ('sanctuary-cap-cana', 'sanctuary-cap-cana', None),
    ('trs-cap-cana', 'trs-cap-cana', None),
]
# 24-dic: hoteles del complejo Bahia Principe. Comparten página de zona y fila de la tabla (misma hora y mismo punto), pero el cliente busca el nombre de SU hotel.
MISMO_COMPLEJO = {
    'bahia-principe-grand-bavaro': 'Bahia Principe Grand Bavaro',
    'bahia-principe-grand-punta-cana': 'Bahia Principe Grand Punta Cana',
    'bahia-principe-fantasia': 'Bahia Principe Fantasia Punta Cana',
    'bahia-principe-luxury-ambar': 'Bahia Principe Luxury Ambar',
    'bahia-principe-luxury-esmeralda': 'Bahia Principe Luxury Esmeralda',
    'bahia-principe-grand-aquamarine': 'Bahia Principe Grand Aquamarine',
}
HOTELS_24 = [('bahia-principe', p, 'bahia-principe') for p in MISMO_COMPLEJO]
NEW21 = {h[0] for h in HOTELS_21} | {h[0] for h in HOTELS_UVCC}
HOTELS = HOTELS + HOTELS_21 + HOTELS_UVCC + HOTELS_24
EN_TPL, ES_TPL = 'saona-island-from-riu.html', 'es/isla-saona-desde-riu.html'

APP = (R / 'app.js').read_text(encoding='utf-8')

def norm(s):
    import unicodedata
    s = unicodedata.normalize('NFD', str(s).lower())
    s = ''.join(c for c in s if not unicodedata.combining(c))
    return ' ' + re.sub(r'[^a-z0-9]+', ' ', s).strip() + ' '

def isl_rows():
    a = APP.index('isl: ['); b = APP.index('pb: [', a)
    return re.findall(r"\['([^']+)','([^']+)'(?:,'([A-Z])')?\]", APP[a:b])

def js_rx(name):
    m = re.search(r'var ' + name + r'(?:_RX)? = /(.+?)/;', APP)
    return re.compile(m.group(1))

ZONE85, UVERO = js_rx('ZONE85'), js_rx('UVERO')

def pickup(hotel):
    h = norm(hotel); best = None
    for k, t, c in isl_rows():
        if ' ' + k + ' ' in h and (not best or len(k) > len(best[0])): best = (k, t, c)
    return best

def price(hotel):
    h = norm(hotel)
    if re.search(r' hard ?rock ', h): return ('75', '37.50', None)  # Carlos 26-dic: Hard Rock dentro de la zona, precio normal
    if CAPC.search(h): return ('85', '42.50', 'cc')  # Cap Cana: mínimo 4 personas
    if UVERO.search(h) and not re.search(r' (macao|hard rock) ', h): return ('90', '52.50', 'uv')  # Uvero: 2–3 pers. $90; 4+ $85
    if ZONE85.search(h) and not re.search(r' riu (palace )?macao ', h): return ('85', '42.50', None)
    return ('75', '37.50', None)

CAPC = js_rx('CAPC')

SA = re.compile(r'<td><a href="saona-island\.html">([^<]*)</a></td><td>([^<]*)</td><td>([^<]*)</td>')

def zone_info(zslug):
    out = {}
    for lang, f in (('en', f'tours-from-{zslug}.html'), ('es', f'es/excursiones-desde-{zslug}.html')):
        s = (R / f).read_text(encoding='utf-8')
        crumb = html.unescape(re.search(r'<nav class="art-crumb"[^>]*>.*?<span>([^<]*)</span></nav>', s).group(1))
        kick = html.unescape(re.search(r'<p class="kick">([^<]*)</p>', s).group(1)).split('·')[-1].strip()
        row = SA.search(s)
        out[lang] = dict(file=f, name=crumb, area=kick, row=row.groups() if row else None)
    return out

SPOT_T = {'en': {'L': 'lobby', 'B': 'at the main gate', 'M': 'at the excursion meeting point'},
          'es': {'L': 'en el lobby', 'B': 'en la barrera (entrada)', 'M': 'en el meeting point de excursiones'}}
SPOT_F = {'en': {'L': 'the hotel lobby', 'B': 'the hotel barrier gate (main entrance)', 'M': "the hotel's excursion meeting point", None: 'the hotel entrance or lobby'},
          'es': {'L': 'el lobby del hotel', 'B': 'la barrera (entrada principal) del hotel', 'M': 'el meeting point de excursiones del hotel', None: 'la entrada o el lobby del hotel'}}

def conf(zslug, pslug, chain):
    z = zone_info(zslug)
    name, area_en, area_es = MISMO_COMPLEJO.get(pslug, z['en']['name']), z['en']['area'], z['es']['area']
    pk = pickup(name)
    pr = price(name)
    if not pk or not pr: return None
    key, t0, c = pk; c = c or None; t = t0 + ' AM'; p, k, var = pr
    en, es = f'saona-island-from-{pslug}.html', f'es/isla-saona-desde-{pslug}.html'
    q = urllib.parse.quote(name)
    st_en = (' ' + SPOT_T['en'][c]) if c else ''; st_es = (' ' + SPOT_T['es'][c]) if c else ''
    sf_en, sf_es = SPOT_F['en'][c], SPOT_F['es'][c]
    conf_spot_en = '' if c else ' We confirm the exact spot on WhatsApp the day before.'
    conf_spot_es = '' if c else ' El punto exacto te lo confirmamos por WhatsApp el día antes.'
    macao_en = ' (Macao area price)' if p == '85' and not var else ''
    macao_es = ' (precio de la zona de Macao)' if p == '85' and not var else ''
    d24 = pslug in MISMO_COMPLEJO; d21 = zslug in NEW21; dia = '24' if d24 else '21' if d21 else '19'
    base = dict(zslug=zslug, chain=chain, name=name, t=t, c=c, p=p, k=k, en=en, es=es, key=key, iso='2026-12-' + dia)
    E = dict(base, lang='en', out=en, tpl=EN_TPL, zone=f'tours-from-{zslug}.html',
        chainf=(f'saona-island-from-{chain}.html' if chain else None),
        title=f'Saona Island from {name}: pickup {t}{st_en}, ${p}',
        desc=f'Saona Island tour with pickup at {name} ({area_en}): around {t} at {sf_en}, ${p} per adult, ${k} kids 5 to 8, pay by card, free cancellation up to 24 h before.',
        crumb=name, kick=f'Saona Island · {name}',
        h1=f'Saona Island from {name}: pickup {t}{st_en}, ${p} per adult',
        intro=f'If you are staying at <b>{html.escape(name)}</b>, in {area_en}, we pick you up at <b>{sf_en}</b> around <b>{t}</b> for Saona Island and you are back around 6:00 PM. Price: <b>${p} per adult</b>{macao_en}, ${k} for kids 5 to 8, ages 0 to 4 free. <b>Free cancellation up to 24 hours before.</b>{conf_spot_en}',
        tmrw=f'<b>Going tomorrow?</b> Yes. You can book and pay online until 4:00 AM Punta Cana time on the day of the tour. Pickup at {html.escape(name)} around {t}, ${p} per adult; your ticket arrives by email and WhatsApp right after you pay, and we confirm the exact time on WhatsApp the day before.',
        btn=f'Book Saona Island · ${p}', btnhref=f'saona-island.html?hotel={q}#bk-side',
        h2=f'Your pickup at {html.escape(name)}',
        rows=[('Hotel', name), ('Area', area_en), ('Approx. pickup', t), ('Pickup spot', sf_en[0].upper() + sf_en[1:]),
              ('Back at the hotel', 'around 6:00 PM'), ('Price per adult', f'${p}'), ('Kids', f'Ages 5 to 8: ${k} · 0 to 4: free · 9 and up: adult price'),
              ('Payment', 'Card, in US dollars, on Stripe. No cash.'), ('Cancellation', 'Free up to 24 hours before')],
        how='<h2>How pickup works</h2><p>The bus waits 10 minutes at the pickup spot. We confirm your exact time on WhatsApp the day before the tour; the time on this page is the approximate one from our pickup table for this hotel.</p>'
            '<h2>What is included</h2><p>Hotel pickup and drop-off, catamaran out with music and open bar (Dominican rum, soft drinks and water), motor catamaran back, natural pool stop, national park entrance, Dominican buffet lunch and guide. Not included: tips, beer, piña colada or premium drinks.</p>',
        more=lambda chainf, zone: (f'<p>All tours with pickup at {html.escape(name)} (snorkeling, party boat, horseback, buggy): <a href="{zone}">tours from {html.escape(name)}</a>.'
              + (f' Other hotels of the same chain: <a href="{chainf}">Saona Island from your hotel</a>.' if chainf else '') +
              f' Another hotel? See the <a href="saona-island-pickup-by-hotel.html">pickup time for every hotel</a>. We are not affiliated with {html.escape(name)}; we are an independent agency that picks up at the hotel. <a href="about-us.html">About us</a>.</p>'),
        faq=[(f'Can I book Saona Island for tomorrow from {name}?', f'Yes. You can book and pay online until 4:00 AM Punta Cana time on the day of the tour. Pickup at {name} is around {t} at {sf_en}, ${p} per adult, free cancellation up to 24 hours before.'),
             (f'What time is Saona Island pickup at {name}?', f'Around {t}. The exact time is confirmed on WhatsApp the day before, and the bus waits 10 minutes.'),
             (f'Where is the pickup point at {name}?', f'At {sf_en}.' + conf_spot_en),
             (f'How much is Saona Island from {name}?', f'${p} per adult and ${k} per child aged 5 to 8; children 0 to 4 are free. It includes pickup, catamaran out, motor catamaran back, lunch and an open bar of rum, soft drinks and water.'),
             ('How do I pay and can I cancel?', 'You pay by card on a Stripe page, in US dollars. Cancellation is free up to 24 hours before, with a full refund.')],
        upd='Price and pickup time checked against our pickup table on December %s, 2026.' % dia,
        home='Home', saona='Saona Island', wa=f'Hi! I want to do Saona Island. My hotel is {name}')
    S = dict(base, lang='es', out=es, tpl=ES_TPL, zone=f'excursiones-desde-{zslug}.html',
        chainf=(f'isla-saona-desde-{chain}.html' if chain else None),
        title=f'Isla Saona desde {name}: recogida {t}{st_es}, ${p}',
        desc=f'Excursión a Isla Saona con recogida en {name} ({area_es}): hacia las {t} en {sf_es}, ${p} por adulto, ${k} niños de 5 a 8, pago con tarjeta, cancelación gratis hasta 24 h antes.',
        crumb=name, kick=f'Isla Saona · {name}',
        h1=f'Isla Saona desde {name}: recogida {t}{st_es}, ${p} por adulto',
        intro=f'Si te alojas en <b>{html.escape(name)}</b>, en {area_es}, te recogemos en <b>{sf_es}</b> hacia las <b>{t}</b> para Isla Saona y regresas hacia las 6:00 PM. Precio: <b>${p} por adulto</b>{macao_es}, ${k} niños de 5 a 8, gratis de 0 a 4. <b>Cancelación gratis hasta 24 horas antes.</b>{conf_spot_es}',
        tmrw=f'<b>¿Vas mañana?</b> Sí. Puedes reservar y pagar en línea hasta las 4:00 AM (hora de Punta Cana) del mismo día del tour. Recogida en {html.escape(name)} hacia las {t}, ${p} por adulto; el ticket llega por correo y WhatsApp al pagar y el día antes te confirmamos la hora exacta por WhatsApp.',
        btn=f'Reservar Isla Saona · ${p}', btnhref=f'saona-island.html?hotel={q}#bk-side',
        h2=f'Tu recogida en {html.escape(name)}',
        rows=[('Hotel', name), ('Zona', area_es), ('Recogida aproximada', t), ('Punto de recogida', sf_es[0].upper() + sf_es[1:]),
              ('Regreso al hotel', 'hacia las 6:00 PM'), ('Precio por adulto', f'${p}'), ('Niños', f'5 a 8 años: ${k} · 0 a 4: gratis · 9 o más: precio de adulto'),
              ('Pago', 'Tarjeta, en dólares, por Stripe. Sin efectivo.'), ('Cancelación', 'Gratis hasta 24 horas antes')],
        how='<h2>Cómo es la recogida</h2><p>El bus espera 10 minutos en el punto de recogida. La hora exacta te la confirmamos por WhatsApp el día antes del tour; la de esta página es la aproximada de nuestra tabla de recogidas para este hotel.</p>'
            '<h2>Qué incluye</h2><p>Recogida y regreso a tu hotel, catamarán de ida con música y open bar (ron dominicano, refrescos y agua), regreso en motomarán (catamarán con motor), parada en la piscina natural, entrada al parque nacional, almuerzo buffet dominicano y guía. No incluye propinas, cerveza, piña colada ni bebidas premium.</p>',
        more=lambda chainf, zone: (f'<p>Todas las excursiones con recogida en {html.escape(name)} (snorkel, party boat, caballos, buggy): <a href="{zone}">excursiones desde {html.escape(name)}</a>.'
              + (f' Otros hoteles de la misma cadena: <a href="{chainf}">Isla Saona desde tu hotel</a>.' if chainf else '') +
              f' ¿Otro hotel? Mira la <a href="isla-saona-recogida-por-hotel.html">hora de recogida de todos los hoteles</a>. No estamos afiliados a {html.escape(name)}; somos una agencia independiente que recoge en el hotel. <a href="quienes-somos.html">Quiénes somos</a>.</p>'),
        faq=[(f'¿Puedo reservar Isla Saona para mañana desde {name}?', f'Sí. Puedes reservar y pagar en línea hasta las 4:00 AM (hora de Punta Cana) del mismo día del tour. La recogida en {name} es hacia las {t} en {sf_es}, ${p} por adulto, cancelación gratis hasta 24 horas antes.'),
             (f'¿A qué hora me recogen en {name} para Isla Saona?', f'Hacia las {t}. La hora exacta se confirma por WhatsApp el día antes y el bus espera 10 minutos.'),
             (f'¿Dónde es el punto de recogida en {name}?', f'En {sf_es}.' + conf_spot_es),
             (f'¿Cuánto cuesta Isla Saona desde {name}?', f'${p} por adulto y ${k} por niño de 5 a 8 años; los niños de 0 a 4 no pagan. Incluye recogida, catamarán de ida, motomarán de vuelta, almuerzo y open bar de ron, refrescos y agua.'),
             ('¿Cómo se paga y se puede cancelar?', 'Se paga con tarjeta en una página de Stripe, en dólares. La cancelación es gratis hasta 24 horas antes, con reembolso completo.')],
        upd='Precio y hora de recogida revisados con nuestra tabla de recogidas el %s de diciembre de 2026.' % dia,
        home='Inicio', saona='Isla Saona', wa=f'¡Hola! Quiero ir a Isla Saona. Mi hotel es {name}')
    if var: variante(E, 'en', var); variante(S, 'es', var)
    if SM.is_mc(E['out']): E['title'] = SM.fix_prices(E['title'], SM.L['en'], True); S['title'] = SM.fix_prices(S['title'], SM.L['es'], True)
    return E, S, z

VAR = {
 ('uv', 'en'): dict(adult=('$90 per adult', '$90 per adult, from 2 people'), kid=[],
    title=', from 2 people', h1=', from 2 people', prow='$90', krow=None, mrow=('Minimum', '2 people'),
    why=' Uvero Alto is outside the regular bus route for Saona Island, so pickup is direct at your hotel and the tour runs from 2 people.',
    faq='$90 per adult and $52.50 per child aged 5 to 8, from 2 people; children 0 to 4 are free. It includes pickup, catamaran out, motor catamaran back, lunch and an open bar of rum, soft drinks and water.'),
 ('uv', 'es'): dict(adult=('$90 por adulto', '$90 por adulto, desde 2 personas'), kid=[],
    title=', desde 2 personas', h1=', desde 2 personas', prow='$90', krow=None, mrow=('Mínimo', '2 personas'),
    why=' Uvero Alto queda fuera de la ruta normal del bus de Isla Saona, por eso la recogida es directa en tu hotel y la excursión sale desde 2 personas.',
    faq='$90 por adulto y $52.50 por niño de 5 a 8 años, desde 2 personas; los niños de 0 a 4 no pagan. Incluye recogida, catamarán de ida, motomarán de vuelta, almuerzo y open bar de ron, refrescos y agua.'),
 ('cc', 'en'): dict(adult=('$85 per adult', '$85 per adult with a minimum of 4 people'), kid=[],
    title=', min. 4 people', h1=', minimum 4 people', prow='$85', krow=None, mrow=('Minimum', '4 people'),
    why=' Cap Cana is outside the regular bus route for Saona Island, so pickup is direct at your hotel and the tour runs from 4 people.',
    faq='$85 per adult and $42.50 per child aged 5 to 8, with a minimum of 4 people; children 0 to 4 are free. It includes pickup, catamaran out, motor catamaran back, lunch and an open bar of rum, soft drinks and water.'),
 ('cc', 'es'): dict(adult=('$85 por adulto', '$85 por adulto con un mínimo de 4 personas'), kid=[],
    title=', mín. 4 personas', h1=', mínimo 4 personas', prow='$85', krow=None, mrow=('Mínimo', '4 personas'),
    why=' Cap Cana queda fuera de la ruta normal del bus de Isla Saona, por eso la recogida es directa en tu hotel y la excursión sale desde 4 personas.',
    faq='$85 por adulto y $42.50 por niño de 5 a 8 años, con un mínimo de 4 personas; los niños de 0 a 4 no pagan. Incluye recogida, catamarán de ida, motomarán de vuelta, almuerzo y open bar de ron, refrescos y agua.'),
}
def variante(c, lang, var):
    """Uvero Alto / Cap Cana: mismo molde, con la regla de personas de PRECIOS-Y-REGLAS.md dicha en cada sitio donde sale el precio."""
    v = VAR[(var, lang)]; a, b = v['adult']
    def rw(x):
        x = x.replace(a, b)
        for k0, k1 in v['kid']: x = x.replace(k0, k1)
        return x
    c['var'] = var
    c['title'] += v['title']; c['h1'] += v['h1']
    for f in ('desc', 'tmrw'): c[f] = rw(c[f])
    c['intro'] = rw(c['intro']) + v['why']
    rows = []
    for th, td in c['rows']:
        if td == '$' + c['p']: td = v['prow']; rows.append((th, td)); rows.append(v['mrow']); continue
        if v['krow'] and '$' + c['k'] in td: td = v['krow']
        rows.append((th, td))
    c['rows'] = rows
    fq = [(q, rw(x)) for q, x in c['faq']]
    fq[3] = (fq[3][0], v['faq'])
    c['faq'] = fq

def esc(s): return html.escape(s, quote=True)

def trip(c, url, name, desc):
    return {"@type": "TouristTrip", "name": name, "inLanguage": c, "url": url, "description": desc,
            "touristType": "Saona Island day trip",
            "provider": {"@type": "TravelAgency", "name": "Excursions Punta Cana", "legalName": "CASTILLO GLOBAL LLC", "telephone": "+18299621705", "url": D}}

def offer(p, url, cat, iso="2026-12-19"):
    return {"@type": "Offer", "price": p, "priceCurrency": "USD", "availability": "https://schema.org/InStock", "url": url, "validFrom": iso, "category": cat}

def build(c):
    s = (R / c['tpl']).read_text(encoding='utf-8')
    head, body = s.split('</head>', 1)
    i = body.index('<main id="main">'); pre, rest = body[:i], body[i:]
    url = D + c['out']; en, es = c['en'], c['es']
    # enlaces de idioma y redirección por idioma del navegador: plantilla → página nueva
    for old, new in ((ES_TPL, es), (EN_TPL, en), (ES_TPL[3:], es[3:])):
        head = head.replace(old, new); pre = pre.replace(old, new)
    head = re.sub(r'<title>[^<]*</title>', '<title>' + esc(c['title']) + '</title>', head, count=1)
    for a in ('name="description"', 'property="og:description"', 'name="twitter:description"'):
        head = re.sub(r'(<meta ' + a + r' content=")[^"]*', lambda m: m.group(1) + esc(c['desc']), head)
    for a in ('property="og:title"', 'name="twitter:title"'):
        head = re.sub(r'(<meta ' + a + r' content=")[^"]*', lambda m: m.group(1) + esc(c['title']), head)
    head = re.sub(r'<link rel="canonical" href="[^"]*"', f'<link rel="canonical" href="{url}"', head)
    head = re.sub(r'(<meta property="og:url" content=")[^"]*', lambda m: m.group(1) + url, head)
    head = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">', '', head)
    alts = f'<link rel="alternate" hreflang="en" href="{D}{en}"><link rel="alternate" hreflang="es" href="{D}{es}"><link rel="alternate" hreflang="x-default" href="{D}{en}">'
    head = head.replace('<link rel="canonical"', alts + '<link rel="canonical"', 1)
    faq = {"@type": "FAQPage", "inLanguage": c['lang'], "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in c['faq']]}
    pref = '' if c['lang'] == 'en' else 'es/'
    crumbs = {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": c['home'], "item": D + pref + 'index.html'},
        {"@type": "ListItem", "position": 2, "name": c['saona'], "item": D + pref + 'saona-island.html'},
        {"@type": "ListItem", "position": 3, "name": c['crumb'], "item": url}]}
    tr = trip(c['lang'], url, c['h1'], c['desc'])
    tr["offers"] = offer(c['p'], url, 'per adult, hotel pickup included, free cancellation up to 24 h before', c['iso'])
    m = re.search(r'(<script type="application/ld\+json">)(.*?)(</script>)', head, re.S)
    data = json.loads(m.group(2)); g = data['@graph'] if '@graph' in data else [data]
    g = [x for x in g if x.get('@type') not in ('FAQPage', 'BreadcrumbList', 'TouristTrip', 'Article', 'AggregateRating')] + [faq, crumbs, tr]
    head = head[:m.start(2)] + json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False) + head[m.end(2):]
    rows = ''.join(f'<tr><th scope="row">{esc(a)}</th><td>{esc(b)}</td></tr>' for a, b in c['rows'])
    fq = '<div class="faq">' + ''.join(f'<details><summary>{html.escape(q, quote=False)}</summary><p>{html.escape(a, quote=False)}</p></details>' for q, a in c['faq']) + '</div>'
    faqh = 'Frequently asked questions' if c['lang'] == 'en' else 'Preguntas frecuentes'
    main = (f'<main id="main"><article class="art" {MARK}><div class="wrap narrow"><nav class="art-crumb" aria-label="Breadcrumb"><a href="index.html">{c["home"]}</a><span aria-hidden="true">/</span><a href="saona-island.html">{c["saona"]}</a><span aria-hidden="true">/</span><span>{esc(c["crumb"])}</span></nav>'
            f'<p class="kick">{esc(c["kick"])}</p><h1>{esc(c["h1"])}</h1><p class="intro big">{c["intro"]}</p>'
            f'<p class="tmrw">{c["tmrw"]}</p><p class="top-cta"><a class="btn btn-sea btn-lg" href="{c["btnhref"]}">{c["btn"]}</a></p>'
            f'<h2>{c["h2"]}</h2><div class="art-tbl"><table><tbody>{rows}</tbody></table></div>{c["how"]}'
            f'<p><a href="saona-island.html">{"See photos, itinerary and book Saona Island" if c["lang"] == "en" else "Ver fotos, itinerario y reservar Isla Saona"}</a></p>'
            f'{c["more"](c["chainf"], c["zone"])}<h2>{faqh}</h2>{fq}<p class="art-upd">{c["upd"]}</p></div></article>')
    j = rest.index('</article>') + len('</article>')
    tail = rest[j:]
    tail = re.sub(r'(class="btn btn-sea btn-lg hero-cta" href=")[^"]*(">[^<]*· )\$\d+', lambda m: m.group(1) + c['btnhref'] + m.group(2) + '$' + c['p'], tail, count=1)
    tail = re.sub(r'(https://wa\.me/18299621705\?text=)[^"]*', lambda m: m.group(1) + urllib.parse.quote(c['wa']), tail, count=1)
    out = head + '</head>' + pre + main + tail
    left = [x for x in (EN_TPL, ES_TPL[3:]) if x in out.split('<main')[0]]
    assert not left, (c['out'], left)
    out = SM.apply(c['out'], out)
    (R / c['out']).write_text(out, encoding='utf-8')

def link_block(c, other_cfgs):
    """Bloque de enlaces a la(s) página(s) de hotel exacto, para la página de cadena y la de zona."""
    items = []
    for x in other_cfgs:
        href = x['out'] if x['lang'] == 'en' else x['out'][3:]
        st = (' · ' + SPOT_T[x['lang']][x['c']]) if x['c'] else ''
        items.append(f'<a href="{href}">{esc(x["name"])}</a> · {x["t"]}{st} · ' + SM.lbl(x['out'], x['p'], x['lang']))
    lab = 'Saona Island with pickup at your exact hotel: ' if c == 'en' else 'Isla Saona con recogida en tu hotel exacto: '
    return '<!--hx--><p class="hx-links"><b>' + lab + '</b>' + ' | '.join(items) + '</p><!--/hx-->'

def put_block(f, block):
    p = R / f; s = p.read_text(encoding='utf-8')
    s = re.sub(r'<!--hx-->.*?<!--/hx-->', '', s, flags=re.S)
    i = s.index('</p>', s.index('class="top-cta"')) + 4
    s = s[:i] + block + s[i:]
    p.write_text(SM.apply(f, s), encoding='utf-8')

HUB = {'en': ('saona-island-pickup-by-hotel.html', '<h2>Hotel not on the list?</h2>', 'One page per hotel: pickup time, spot and price'),
       'es': ('es/isla-saona-recogida-por-hotel.html', '<h2>¿Tu hotel no está en la lista?</h2>', 'Una página por hotel: hora, punto y precio')}
def hub_block(lang, cfgs):
    """21-dic: el hub de recogidas enlaza TODAS las páginas de hotel exacto (antes solo las enlazaban zona y cadena)."""
    f, anchor, h2 = HUB[lang]
    p = R / f; s = p.read_text(encoding='utf-8')
    s = re.sub(r'<!--hxhub-->.*?<!--/hxhub-->', '', s, flags=re.S)
    items = []
    for x in sorted(cfgs, key=lambda x: norm(x['name'])):
        href = x['out'] if lang == 'en' else x['out'][3:]
        items.append(f'<a href="{href}">{esc(x["name"])}</a> · {x["t"]} · ' + SM.lbl(x['out'], x['p'], x['lang']))
    block = f'<!--hxhub--><h2>{h2}</h2><p class="hx-links">' + ' | '.join(items) + '</p><!--/hxhub-->'
    assert s.count(anchor) == 1, (f, anchor)
    p.write_text(s.replace(anchor, block + anchor), encoding='utf-8')

def sitemap(en, es, iso='2026-12-19'):
    p = R / 'sitemap.xml'; s = p.read_text(encoding='utf-8')
    for f in (en, es):
        if f'<loc>{D}{f}</loc>' not in s:
            alt = f'<xhtml:link rel="alternate" hreflang="en" href="{D}{en}"/><xhtml:link rel="alternate" hreflang="es" href="{D}{es}"/><xhtml:link rel="alternate" hreflang="x-default" href="{D}{en}"/>'
            s = s.replace('</urlset>', f'<url><loc>{D}{f}</loc><lastmod>{iso}</lastmod>{alt}</url>\n</urlset>')
    p.write_text(s, encoding='utf-8')

def locks(files):
    for n in ('indexables-lock.txt', 'sitemap-lock.txt'):
        p = R / 'tools' / n; s = p.read_text(encoding='utf-8'); have = set(s.split('\n'))
        add = [f for f in files if f not in have]
        if add: p.write_text(s.rstrip('\n') + '\n' + '\n'.join(add) + '\n', encoding='utf-8')

LLMS_H = '## Isla Saona por hotel exacto (hora, punto y precio) / Saona Island by exact hotel (pickup time, spot and price)'
def llms(cfgs):
    p = R / 'llms.txt'; s = p.read_text(encoding='utf-8')
    s = re.sub(r'\n' + re.escape(LLMS_H) + r'\n(?:- .*\n)*', '\n', s)
    lines = [f'- [{x["title"]}]({D}{x["out"]})' for x in cfgs]
    block = LLMS_H + '\n' + '\n'.join(lines) + '\n'
    k = s.index('## Isla Saona por hotel / Saona Island by hotel')
    s = s[:k] + block + '\n' + s[k:]
    p.write_text(s, encoding='utf-8')

# ---------- (2) TouristTrip + Offer en las páginas de zona (7 idiomas) ----------
def zone_pages():
    fs = sorted(R.glob('tours-from-*.html')) + sorted((R / 'es').glob('excursiones-desde-*.html'))
    for d in ('fr', 'de', 'pt', 'it', 'pl'): fs += sorted((R / d).glob('tours-from-*.html'))
    return fs

ANY_ROW = re.compile(r'<tr><td><a href="[^"]+">[^<]*</a></td>(?:<td>[^<]*</td>)*?<td>\$(\d+(?:\.\d+)?)[^<]*</td></tr>')
def zone_trip(s, rel):
    lang = (re.search(r'<html lang="([a-z]{2})', s) or [None, 'en'])[1]
    url = D + rel
    h1 = html.unescape(re.sub('<[^>]+>', '', re.search(r'<h1>(.*?)</h1>', s, re.S).group(1)))
    desc = html.unescape((re.search(r'<meta name="description" content="([^"]*)"', s) or [None, h1])[1])
    crumb = html.unescape(re.search(r'<nav class="art-crumb"[^>]*>.*?<span>([^<]*)</span></nav>', s).group(1))
    row = SA.search(s)
    if row:
        m = re.match(r'\$(\d+(?:\.\d+)?)', row.group(3).strip())
        if not m: return None
        t = trip(lang, url, f'{html.unescape(row.group(1))} – {crumb}', desc)
        t["offers"] = offer(m.group(1), url, 'per adult, hotel pickup included, free cancellation up to 24 h before')
        return t
    i = s.index('<tbody>', s.index('<main')); j = s.index('</tbody>', i)
    ps = sorted({float(x) for x in ANY_ROW.findall(s[i:j])})
    if not ps: return None
    t = trip(lang, url, h1, desc)
    fmt = lambda v: ('%g' % v)
    if len(ps) == 1: t["offers"] = offer(fmt(ps[0]), url, 'Saona Island, per adult, hotel pickup included')
    else: t["offers"] = {"@type": "AggregateOffer", "lowPrice": fmt(ps[0]), "highPrice": fmt(ps[-1]), "priceCurrency": "USD", "offerCount": len(ps), "url": url}
    return t

def zone_schema(check=False):
    bad, n = [], 0
    for f in zone_pages():
        rel = f.relative_to(R).as_posix(); s = f.read_text(encoding='utf-8')
        head, body = s.split('</head>', 1)
        if check:
            m = re.search(r'<script type="application/ld\+json">(.*?)</script>', head, re.S)
            g = json.loads(m.group(1)); g = g.get('@graph', [g])
            tt = [x for x in g if x.get('@type') == 'TouristTrip' and x.get('offers', {}).get('@type') in ('Offer', 'AggregateOffer')]
            if not tt: bad.append(rel + ' sin TouristTrip+Offer')
            if 'AggregateRating' in head: bad.append(rel + ' con AggregateRating')
            n += 1; continue
        if '"TouristTrip"' in head: continue
        t = zone_trip(s, rel)
        if not t: bad.append(rel + ' sin precio en la tabla'); continue
        m = re.search(r'(<script type="application/ld\+json">)(.*?)(</script>)', head, re.S)
        data = json.loads(m.group(2))
        if '@graph' in data: data['@graph'].append(t)
        else: data = {"@context": "https://schema.org", "@graph": [data, t]}
        head = head[:m.start(2)] + json.dumps(data, ensure_ascii=False) + head[m.end(2):]
        f.write_text(head + '</head>' + body, encoding='utf-8'); n += 1
    print(('zona revisadas' if check else 'zona con schema añadido'), n, 'fallos', len(bad))
    return bad

def all_cfgs():
    out, skipped = [], []
    for zslug, pslug, chain in HOTELS:
        r = conf(zslug, pslug, chain)
        if not r: skipped.append(zslug); continue
        out.append(r)
    return out, skipped

def check():
    bad = []
    cfgs, skipped = all_cfgs()
    for x in skipped: bad.append(x + ': hotel fuera de la tabla o de zona Uvero (no se crea)')
    sm = (R / 'sitemap.xml').read_text(encoding='utf-8'); ll = (R / 'llms.txt').read_text(encoding='utf-8')
    lock = set((R / 'tools/indexables-lock.txt').read_text().split()); slock = set((R / 'tools/sitemap-lock.txt').read_text().split())
    for E, S, z in cfgs:
        for c in (E, S):
            p = R / c['out']
            if not p.exists(): bad.append(c['out'] + ' no existe'); continue
            s = p.read_text(encoding='utf-8'); head = s.split('</head>')[0]
            tm = re.search(r'<title>([^<]*)</title>', head); title = html.unescape(tm.group(1)) if tm else ''
            # la prueba que pide Carlos: título con hora + precio, y que sean los de la tabla
            if not re.search(r'\d{1,2}:\d{2} AM', title) or not re.search(r'\$\d+', title): bad.append(c['out'] + ' título sin hora o sin precio: ' + title)
            if title != c['title']: bad.append(f"{c['out']} título distinto de la tabla: {title!r} != {c['title']!r}")
            if c['t'] not in title or '$' + c['p'] not in title: bad.append(c['out'] + ' hora/precio del título ≠ tabla')
            m = re.search(r'<script type="application/ld\+json">(.*?)</script>', head, re.S)
            g = json.loads(m.group(1)).get('@graph', [])
            tt = [x for x in g if x.get('@type') == 'TouristTrip']
            if not tt or tt[0].get('offers', {}).get('price') != c['p']: bad.append(c['out'] + ' sin TouristTrip/Offer con el precio')
            if 'AggregateRating' in s or '"Review"' in head: bad.append(c['out'] + ' con reseñas/AggregateRating')
            if 'noindex' in head: bad.append(c['out'] + ' noindex')
            if f'<loc>{D}{c["out"]}</loc>' not in sm: bad.append(c['out'] + ' fuera del sitemap')
            if f'({D}{c["out"]})' not in ll: bad.append(c['out'] + ' fuera de llms.txt')
            if c['out'] not in lock or c['out'] not in slock: bad.append(c['out'] + ' fuera de los lock')
            href = c['out'] if c['lang'] == 'en' else c['out'][3:]
            for src in filter(None, (z[c['lang']]['file'], ((('' if c['lang'] == 'en' else 'es/') + c['chainf']) if c['chainf'] else None))):
                if f'href="{href}"' not in (R / src).read_text(encoding='utf-8'): bad.append(f'{src} no enlaza {c["out"]}')
            if f'href="{href}"' not in (R / HUB[c['lang']][0]).read_text(encoding='utf-8'): bad.append(f"{HUB[c['lang']][0]} (hub) no enlaza {c['out']}")
            # coherencia con la fila de Isla Saona de la página de zona del mismo hotel
            row = z[c['lang']]['row']
            if not row or not row[1].startswith(c['t']) or not (row[2].startswith('$' + c['p']) or (SM.is_mc(c['out']) and SM.mc_row_ok(row[2]))): bad.append(f"{z[c['lang']]['file']}: fila Saona {row} ≠ {c['t']} ${c['p']}")
    if len(cfgs) < 65: bad.append('faltan hoteles exactos: %d < 65' % len(cfgs))
    bad += zone_schema(check=True)
    print('\n'.join(bad) or 'OK hotel exacto: %d páginas, títulos con hora y precio de la tabla' % (2 * len(cfgs)))
    return bad

def main():
    cfgs, skipped = all_cfgs()
    for x in skipped: print('FUERA (no está en la tabla o es Uvero):', x)
    files = []
    for E, S, z in cfgs:
        # --nuevos: no rehace las que ya existen (otros generadores les añadieron la VIP, las fechas y la familia)
        if '--nuevos' not in sys.argv or not (R / E['out']).exists(): build(E); build(S)
        sitemap(E['out'], S['out'], E['iso']); files += [E['out'], S['out']]
    locks(files)
    llms([c for E, S, z in cfgs for c in (E, S)])
    # enlaces desde la página de zona del mismo hotel y desde la página de cadena
    by_chain, by_zone = {}, {}
    for E, S, z in cfgs:
        by_zone.setdefault((z['en']['file'], z['es']['file']), []).append((E, S))
        if E['chain']: by_chain.setdefault(E['chain'], []).append((E, S))
    for (fe, fs), lst in by_zone.items():
        put_block(fe, link_block('en', [e for e, s in lst])); put_block(fs, link_block('es', [s for e, s in lst]))
    for ch, lst in by_chain.items():
        put_block(f'saona-island-from-{ch}.html', link_block('en', [e for e, s in lst]))
        put_block(f'es/isla-saona-desde-{ch}.html', link_block('es', [s for e, s in lst]))
    hub_block('en', [E for E, S, z in cfgs]); hub_block('es', [S for E, S, z in cfgs])
    zone_schema()
    for E, S, z in cfgs: print(E['out'], '|', E['title']); print(S['out'], '|', S['title'])

if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(1 if check() else 0)
    main(); sys.exit(1 if check() else 0)
