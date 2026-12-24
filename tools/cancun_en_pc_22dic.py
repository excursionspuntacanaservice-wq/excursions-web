#!/usr/bin/env python3
"""Página de Cancún dentro de excursionspuntacana.net (EN + ES), 22-dic-2026.

Motivo: ChatGPT cita lo que Bing indexa. Bing tiene 398 páginas de este dominio y solo 9 de
excursionscancun.net (dominio nuevo, sin enlaces). Esta página responde aquí "catamarán a
Isla Mujeres desde Cancún" con los datos confirmados de la web de Cancún y manda a reservar allí.
Excepción a "cero cruces" aprobada por Carlos en tarjeta: la reserva, el WhatsApp y el correo
de esta página son SOLO los de Cancún (nada de Sofía ni formulario de Punta Cana).

Uso: python3 tools/cancun_en_pc_22dic.py          -> genera (idempotente)
     python3 tools/cancun_en_pc_22dic.py --check  -> falla si falta algo o hay cruce
"""
import html, json, pathlib, re, sys

R = pathlib.Path(__file__).resolve().parent.parent
D = 'https://excursionspuntacana.net/'
C = 'https://excursionscancun.net/'
WA_PC, WA_CUN = '18299621705', '13072426393'
EN = 'isla-mujeres-catamaran-from-cancun.html'
ES = 'es/catamaran-isla-mujeres-desde-cancun.html'
SHELL = {'en': 'saona-island-for-uk-travelers.html', 'es': 'es/buggy-desde-hoteles-de-macao.html'}

# Datos: llms.txt y títulos de excursionscancun.net al 24-dic-2026 (lista de recogidas de Cancún).
HOTELS = [('Hard Rock Hotel Cancún', '7:35 AM', 'hard-rock-hotel-cancun'),
          ('Riu Cancún', '7:50 AM', 'riu-cancun'),
          ('Hyatt Ziva Cancún', '7:50 AM', 'hyatt-ziva-cancun'),
          ('Moon Palace Cancún', '7:05 AM', 'moon-palace-cancun'),
          ('Secrets Playa Mujeres', '7:50 AM', 'secrets-playa-mujeres'),
          # 24-dic: más hoteles enlazados para que Bing descubra sus páginas de Cancún (9 de 1.859 indexadas; medir 2-ene)
          ('Planet Hollywood Cancún', '7:50 AM', 'planet-hollywood-cancun'),
          ('Riu Dunamar', '7:40 AM', 'riu-dunamar'),
          ('Atelier Playa Mujeres', '7:50 AM', 'atelier-playa-mujeres'),
          ('Moon Palace The Grand Cancún', '7:05 AM', 'moon-palace-the-grand-cancun'),
          ('Riu Palace Peninsula', '7:55 AM', 'riu-palace-peninsula'),
          ('Grand Palladium Costa Mujeres', '8:00 AM', 'grand-palladium-costa-mujeres'),
          ('Excellence Playa Mujeres', '7:45 AM', 'excellence-playa-mujeres'),
          ('Majestic Elegance Costa Mujeres', '7:50 AM', 'majestic-elegance-costa-mujeres'),
          ('Riu Palace Costa Mujeres', '7:40 AM', 'riu-palace-costa-mujeres'),
          ('Iberostar Selection Cancún', '7:30 AM', 'iberostar-selection-cancun'),
          ('Hyatt Zilara Cancún', '7:40 AM', 'hyatt-zilara-cancun'),
          ('Dreams Sands Cancún', '7:50 AM', 'dreams-sands-cancun'),
          ('Riu Palace Kukulcan', '7:40 AM', 'riu-palace-kukulcan'),
          ('Riu Palace Las Américas', '7:50 AM', 'riu-palace-las-americas'),
          ('Secrets The Vine Cancún', '7:35 AM', 'secrets-the-vine-cancun'),
          ('Royalton Suites Cancún', '7:45 AM', 'royalton-suites-cancun'),
          ('Club Med Cancún', '7:20 AM', 'club-med-cancun'),
          ('Grand Oasis Cancún', '7:35 AM', 'grand-oasis-cancun')]

T = {
 'en': dict(
  out=EN, other=ES, other_l='Español', cun='', home='index.html', pre='',
  title='Isla Mujeres Catamaran from Cancún: $99, Hotel Pickup, Dock Fee',
  desc='Isla Mujeres catamaran from Cancún: $99 per adult with hotel pickup and dock fee included, open bar, lunch and snorkel. 5 departures a day. Book online.',
  crumb='Cancún: Isla Mujeres catamaran', kick='Cancún, Mexico · our sister site',
  h1='Isla Mujeres catamaran from Cancún: $99 with hotel pickup and dock fee',
  intro='Going to Cancún too? The same team runs <b>Excursions Cancún</b>: a catamaran day to Isla Mujeres for <b>$99 per adult</b>, with hotel pickup and the dock fee already in the price. You book and pay on <a href="{C}">excursionscancun.net</a>.',
  cta='Book on excursionscancun.net · $99',
  h_price='Price', who='Who', price='Price',
  rows=[('Adult (12 and older)', '$99'), ('Kids 5 to 11', '$69'), ('Kids 0 to 4', 'Free')],
  price_p='Prices in US dollars, 100% prepaid online by card on Stripe. Nothing to pay at pickup. Example: 2 adults and a 7-year-old pay $267 in total.',
  h_inc='What’s included',
  inc='Hotel pickup and drop-off, catamaran to Isla Mujeres, bar on board, box lunch on board, a 25-minute snorkel stop with gear, 2.5 hours of free time on Isla Mujeres, bilingual host and the dock fee. Not included: entry to IXI Beach club ($5, optional) and photos.',
  h_dep='Departures and duration',
  dep='5 departures a day: 8:30 AM, 10:00 AM, 11:30 AM, 1:00 PM and 2:30 PM. Check in 30 minutes before. About 5 hours of tour, plus the hotel ride. Snorkeling is for ages 10 to 60.',
  h_pick='Pickup time by hotel (8:30 AM departure)', hotel='Hotel', pick='Pickup',
  pick_p='Pickup covers hotels and Airbnbs in Cancún, Playa Mujeres, Costa Mujeres, Puerto Morelos and Playa del Carmen. <a href="{C}isla-mujeres-pickup-by-hotel.html">See the pickup time for every hotel</a>.',
  hotel_url='isla-mujeres-catamaran-from-{s}.html',
  h_cmp='Compare the total before you book',
  cmp='Many Isla Mujeres catamarans charge the $20 dock fee apart and offer hotel transport only in a higher package. Here $99 per adult already includes both.',
  h_more='More information',
  links=[('', 'Isla Mujeres catamaran: photos and booking'), ('isla-mujeres-tour-price.html', 'Price'),
         ('isla-mujeres-pickup-by-hotel.html', 'Pickup time by hotel'),
         ('isla-mujeres-catamaran-departure-times.html', 'Departure times and which one to choose'),
         ('isla-mujeres-catamaran-tomorrow.html', 'Isla Mujeres catamaran tomorrow')],
  h_faq='Frequently asked questions',
  faq=[('How much is the Isla Mujeres catamaran from Cancún?', '$99 per adult (12 and older), $69 for kids 5 to 11, and kids 0 to 4 go free. Hotel pickup and the dock fee are included.'),
       ('Is the dock fee included?', 'Yes. The $99 already includes the dock fee and hotel pickup and drop-off.'),
       ('Can I book for tomorrow?', 'Yes. You can book online tonight for tomorrow on excursionscancun.net; the ticket arrives by email as soon as you pay.'),
       ('Can I cancel?', 'Yes, free cancellation up to 24 hours before, with a full refund.'),
       ('Where do I book and who do I contact?', 'On excursionscancun.net. Questions: WhatsApp +1 307 242 6393 or info@excursionscancun.net.')],
  upd='Prices, departures and pickup times checked on December 24, 2026 against excursionscancun.net.',
  f_h='Cancún on your list?', f_p='Book the Isla Mujeres catamaran on our Cancún site and cancel free up to 24 hours before.',
  wa='Ask on WhatsApp (Cancún)', wa_txt='Hi! I want to book the Isla Mujeres catamaran from Cancún.',
  llms='Isla Mujeres catamaran from Cancún (sister site excursionscancun.net): $99 with hotel pickup and dock fee'),
 'es': dict(
  out=ES, other=EN, other_l='English', cun='es/', home='index.html', pre='../',
  title='Catamarán a Isla Mujeres desde Cancún: $99 con recogida y muelle',
  desc='Catamarán a Isla Mujeres desde Cancún: $99 por adulto con recogida en hotel y muelle incluidos, barra libre, almuerzo y snorkel. 5 salidas al día.',
  crumb='Cancún: catamarán a Isla Mujeres', kick='Cancún, México · nuestra web hermana',
  h1='Catamarán a Isla Mujeres desde Cancún: $99 con recogida en hotel y muelle',
  intro='¿También vas a Cancún? El mismo equipo lleva <b>Excursions Cancún</b>: un día en catamarán a Isla Mujeres por <b>$99 por adulto</b>, con la recogida en el hotel y el muelle ya dentro del precio. Reservas y pagas en <a href="{C}es/">excursionscancun.net</a>.',
  cta='Reservar en excursionscancun.net · $99',
  h_price='Precio', who='Quién', price='Precio',
  rows=[('Adulto (12 años o más)', '$99'), ('Niños de 5 a 11', '$69'), ('Niños de 0 a 4', 'Gratis')],
  price_p='Precios en dólares, 100 % prepago en línea con tarjeta por Stripe. No se paga nada en la recogida. Ejemplo: 2 adultos y un niño de 7 años pagan $267 en total.',
  h_inc='Qué incluye',
  inc='Recogida y regreso al hotel, catamarán a Isla Mujeres, barra a bordo, box lunch a bordo, parada de snorkel de 25 minutos con equipo, 2 horas y media libres en Isla Mujeres, anfitrión bilingüe y el muelle. No incluye: entrada al club de playa IXI ($5, opcional) ni fotos.',
  h_dep='Salidas y duración',
  dep='5 salidas al día: 8:30 AM, 10:00 AM, 11:30 AM, 1:00 PM y 2:30 PM. Registro 30 minutos antes. Unas 5 horas de tour, más el traslado desde el hotel. El snorkel es para edades de 10 a 60 años.',
  h_pick='Hora de recogida por hotel (salida de 8:30 AM)', hotel='Hotel', pick='Recogida',
  pick_p='Recogemos en hoteles y Airbnb de Cancún, Playa Mujeres, Costa Mujeres, Puerto Morelos y Playa del Carmen. <a href="{C}es/recogida-isla-mujeres-por-hotel.html">Mira la hora de recogida de cada hotel</a>.',
  hotel_url='es/catamaran-isla-mujeres-desde-{s}.html',
  h_cmp='Compara el total antes de reservar',
  cmp='Muchos catamaranes a Isla Mujeres cobran aparte los $20 del muelle y solo dan transporte desde el hotel en un paquete más caro. Aquí los $99 por adulto ya incluyen las dos cosas.',
  h_more='Más información',
  links=[('es/', 'Catamarán a Isla Mujeres: fotos y reserva'), ('es/precio-tour-isla-mujeres.html', 'Precio'),
         ('es/recogida-isla-mujeres-por-hotel.html', 'Hora de recogida por hotel'),
         ('es/horarios-catamaran-isla-mujeres.html', 'Horarios de salida y cuál elegir'),
         ('es/catamaran-isla-mujeres-manana.html', 'Catamarán a Isla Mujeres mañana')],
  h_faq='Preguntas frecuentes',
  faq=[('¿Cuánto cuesta el catamarán a Isla Mujeres desde Cancún?', '$99 por adulto (12 años o más), $69 los niños de 5 a 11, y de 0 a 4 van gratis. La recogida en el hotel y el muelle están incluidos.'),
       ('¿El muelle está incluido?', 'Sí. Los $99 ya incluyen el muelle y la recogida y el regreso al hotel.'),
       ('¿Puedo reservar para mañana?', 'Sí. Puedes reservar en línea esta noche para mañana en excursionscancun.net; el ticket llega por correo en cuanto pagas.'),
       ('¿Puedo cancelar?', 'Sí, cancelación gratis hasta 24 horas antes, con reembolso completo.'),
       ('¿Dónde reservo y a quién escribo?', 'En excursionscancun.net. Dudas: WhatsApp +1 307 242 6393 o info@excursionscancun.net.')],
  upd='Precios, salidas y horas de recogida revisados el 24 de diciembre de 2026 con excursionscancun.net.',
  f_h='¿Cancún en tu lista?', f_p='Reserva el catamarán a Isla Mujeres en nuestra web de Cancún y cancela gratis hasta 24 horas antes.',
  wa='Preguntar por WhatsApp (Cancún)', wa_txt='¡Hola! Quiero reservar el catamarán a Isla Mujeres desde Cancún.',
  llms='Catamarán a Isla Mujeres desde Cancún (web hermana excursionscancun.net): $99 con recogida en hotel y muelle'),
}


def e(x):
    return html.escape(x, quote=True)


def build(lang):
    t = T[lang]
    s = (R / SHELL[lang]).read_text(encoding='utf-8')
    head, body = s.split('</head>', 1)
    url, alt = D + t['out'], D + t['other']
    en_u, es_u = D + EN, D + ES
    cun = C + t['cun']
    wa = f'https://wa.me/{WA_CUN}?text=' + re.sub(r'%20', '%20', __import__('urllib.parse').parse.quote(t['wa_txt']))
    ld = [{'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
              {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in t['faq']]},
          {'@context': 'https://schema.org', '@type': 'TouristTrip', 'name': t['h1'], 'description': t['desc'], 'url': url,
           'provider': {'@type': 'TravelAgency', 'name': 'Excursions Cancún', 'url': C},
           'offers': {'@type': 'Offer', 'price': '99', 'priceCurrency': 'USD', 'url': cun,
                      'availability': 'https://schema.org/InStock'}}]
    # --- head: título, descripción, canónica, hreflang y schema propios; el resto del cascarón se conserva
    head = re.sub(r'<title>.*?</title>', '<title>' + e(t['title']) + '</title>', head, flags=re.S)
    head = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="' + e(t['desc']) + '">', head)
    head = re.sub(r'<link rel="(canonical|alternate)"[^>]*>', '', head)
    head = re.sub(r'<script type="application/ld\+json">.*?</script>', '', head, flags=re.S)
    head = re.sub(r'<meta property="og:(title|description|url)"[^>]*>', '', head)
    links = (f'<link rel="canonical" href="{url}"><link rel="alternate" hreflang="en" href="{en_u}">'
             f'<link rel="alternate" hreflang="es" href="{es_u}"><link rel="alternate" hreflang="x-default" href="{en_u}">'
             f'<meta property="og:title" content="{e(t["title"])}"><meta property="og:description" content="{e(t["desc"])}">'
             f'<meta property="og:url" content="{url}">'
             + ''.join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False) + '</script>' for x in ld))
    head = head.replace('</title>', '</title>' + links, 1) if '<meta name="description"' not in head else \
        re.sub(r'(<meta name="description" content="[^"]*">)', lambda m: m.group(1) + links, head, count=1)
    # --- body: cabecera y pie del cascarón; contenido propio
    pre_main, rest = body.split('<main', 1)
    _, post_main = rest.split('</main>', 1)
    pre_main = re.sub(r'<a class="lang" href="[^"]*" hreflang="[a-z]{2}">[^<]*</a>',
                      f'<a class="lang" href="{t["pre"]}{t["other"]}" hreflang="{"es" if lang == "en" else "en"}">{t["other_l"]}</a>',
                      pre_main, count=1)
    rows = ''.join(f'<tr><th scope="row">{e(a)}</th><td>{e(b)}</td></tr>' for a, b in t['rows'])
    hrows = ''.join(f'<tr><th scope="row"><a href="{C}{t["hotel_url"].format(s=sl)}">{e(n)}</a></th><td>{h}</td></tr>'
                    for n, h, sl in HOTELS)
    more = ''.join(f'<li><a href="{C}{p}">{e(x)}</a></li>' for p, x in t['links'])
    faq = ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in t['faq'])
    main = (f'<main id="main"><article class="art"><div class="wrap narrow"><nav class="art-crumb" aria-label="Breadcrumb">'
            f'<a href="{t["home"]}">{"Home" if lang == "en" else "Inicio"}</a><span aria-hidden="true">/</span><span>{e(t["crumb"])}</span></nav>'
            f'<p class="kick">{e(t["kick"])}</p><h1>{e(t["h1"])}</h1><p class="intro big">{t["intro"].format(C=C)}</p>'
            f'<p class="top-cta"><a class="btn btn-sea btn-lg" href="{cun}">{e(t["cta"])}</a></p>'
            f'<h2>{e(t["h_price"])}</h2><div class="art-tbl"><table><thead><tr><th scope="col">{e(t["who"])}</th><th scope="col">{e(t["price"])}</th></tr></thead><tbody>{rows}</tbody></table></div><p>{e(t["price_p"])}</p>'
            f'<h2>{e(t["h_inc"])}</h2><p>{e(t["inc"])}</p>'
            f'<h2>{e(t["h_dep"])}</h2><p>{e(t["dep"])}</p>'
            f'<h2>{e(t["h_pick"])}</h2><div class="art-tbl"><table><thead><tr><th scope="col">{e(t["hotel"])}</th><th scope="col">{e(t["pick"])}</th></tr></thead><tbody>{hrows}</tbody></table></div><p>{t["pick_p"].format(C=C)}</p>'
            f'<h2>{e(t["h_cmp"])}</h2><p>{e(t["cmp"])}</p>'
            f'<h2>{e(t["h_more"])}</h2><ul class="art-links">{more}</ul>'
            f'<h2>{e(t["h_faq"])}</h2><div class="faq">{faq}</div><p class="art-upd">{e(t["upd"])}</p></div></article>'
            f'<section class="final"><div class="wrap final-in"><div><h2>{e(t["f_h"])}</h2><p>{e(t["f_p"])}</p></div>'
            f'<div class="final-b"><a class="btn btn-sea btn-lg hero-cta" href="{cun}">{e(t["cta"])}</a>'
            f'<a class="btn btn-wa btn-lg" href="{wa}" target="_blank" rel="noopener"><span>{e(t["wa"])}</span></a></div></div></section></main>')
    # cero cruces: fuera el WhatsApp de PC de la cabecera y el botón flotante, y el chat de Sofía PC
    pre_main = re.sub(r'<a class="btn btn-wa btn-sm"[^>]*>.*?</a>', '', pre_main, flags=re.S)
    post_main = re.sub(r'<a class="wa-fab".*?</a>', '', post_main, flags=re.S)
    post_main = re.sub(r'<script src="[^"]*sofia\.js[^"]*" defer></script>', '', post_main)
    # pie: selector de idiomas del cascarón apunta a otra página; se deja solo EN/ES de esta
    post_main = re.sub(r'<p class="ftr-legal"><a href="[^"]*" hreflang="en" lang="en">English</a>.*?</p>',
                       f'<p class="ftr-legal"><a href="/{EN}" hreflang="en" lang="en">English</a> · '
                       f'<a href="/{ES}" hreflang="es" lang="es">Español</a></p>', post_main, count=1, flags=re.S)
    out = head + '</head>' + pre_main + main + post_main
    if lang == 'es':  # la redirección es2en del cascarón debe apuntar a la versión EN de ESTA página
        out = re.sub(r'(return location\}\)\(\)\.replace\(")[^"]*(")', lambda m: m.group(1) + '/' + EN + m.group(2), out)
    (R / t['out']).write_text(out, encoding='utf-8')


# 24-dic: la página estaba huérfana; estas páginas generales la enlazan desde el pie (junto al enlace a la portada de Cancún)
LINKS = ['index.html', 'about-us.html', 'how-to-book-and-pay.html', 'saona-island-pickup-by-hotel.html', 'punta-cana-excursion-prices.html',
         'es/index.html', 'es/quienes-somos.html', 'es/como-reservar-y-pagar.html', 'es/isla-saona-recogida-por-hotel.html']
def link_tag(f):
    return (f' · <a data-cunhub="1" href="{ES[3:]}">Cancún: recogida por hotel</a>' if f.startswith('es/')
            else f' · <a data-cunhub="1" href="{EN}">Cancún: pickup time by hotel</a>')

def links():
    for f in LINKS:
        p = R / f; s = p.read_text(encoding='utf-8')
        if link_tag(f) in s: continue
        i = s.index('</a></p>', s.index('data-cancun="1"')) + 4
        p.write_text(s[:i] + link_tag(f) + s[i:], encoding='utf-8')


def sitemap():
    p = R / 'sitemap.xml'
    s = p.read_text()
    for f in (EN, ES):
        if f'<loc>{D}{f}</loc>' not in s:
            s = s.replace('</urlset>', f'<url><loc>{D}{f}</loc><lastmod>2026-12-22</lastmod></url>\n</urlset>')
    p.write_text(s)


def llms():
    p = R / 'llms.txt'
    s = p.read_text(encoding='utf-8')
    add = ''
    for lang, f in (('en', EN), ('es', ES)):
        if f'({D}{f})' not in s:
            add += f'- [{T[lang]["llms"]}]({D}{f})\n'
    if add:
        p.write_text(s.rstrip('\n') + '\n\n## Cancún (web hermana: excursionscancun.net)\n' + add, encoding='utf-8')


def check():
    bad = []
    sm = (R / 'sitemap.xml').read_text()
    ll = (R / 'llms.txt').read_text(encoding='utf-8')
    for lang in ('en', 'es'):
        t = T[lang]
        p = R / t['out']
        if not p.exists():
            bad.append(t['out'] + ' no existe')
            continue
        s = p.read_text(encoding='utf-8')
        main = s.split('<main', 1)[1].split('</main>', 1)[0]
        if 'noindex' in s.split('</head>')[0]: bad.append(t['out'] + ' con noindex')
        if f'<link rel="canonical" href="{D}{t["out"]}">' not in s: bad.append(t['out'] + ' sin canónica propia')
        if s.count('<h1>') != 1: bad.append(t['out'] + ' sin un único H1')
        for need in ('$99', '$69', C, WA_CUN, '8:30 AM', '2:30 PM'):
            if need not in main: bad.append(f'{t["out"]}: falta {need}')
        # cero cruces: en el contenido no puede haber reserva ni WhatsApp de Punta Cana
        for no in (WA_PC, 'bk-side', 'data-tour', '$75'):
            if no in main: bad.append(f'{t["out"]}: cruce con Punta Cana ({no})')
        if 'sofia.js' in s or 'wa-fab' in s.split('</main>')[1]: bad.append(t['out'] + ': chat o WhatsApp flotante de Punta Cana')
        if main.count(t['hotel_url'].split('{s}')[0]) < 20: bad.append(t['out'] + ': faltan enlaces a hoteles de Cancún')
        if re.search(r'propina|\btips?\b', main, re.I): bad.append(t['out'] + ': menciona propinas')
        if f'<loc>{D}{t["out"]}</loc>' not in sm: bad.append(t['out'] + ' fuera del sitemap')
        if f'({D}{t["out"]})' not in ll: bad.append(t['out'] + ' fuera de llms.txt')
    for f in LINKS:
        if link_tag(f) not in (R / f).read_text(encoding='utf-8'): bad.append(f + ': sin enlace a la página de Cancún')
    if bad:
        print('\n'.join(bad)); sys.exit(1)
    print('OK: página de Cancún (EN+ES) con datos y sin cruces')


if __name__ == '__main__':
    if '--check' in sys.argv:
        check()
    else:
        build('en'); build('es'); sitemap(); llms(); links(); check()
