#!/usr/bin/env python3
"""19-dic (Carlos: "busca los Airbnb y hazlo así"): página "Saona desde un Airbnb en Los Corales" EN+ES.
Prueba ChatGPT 19-dic 1:25 AM RD "Airbnb en Los Corales + Saona mañana": no nos citó; ganó un operador que
dice "recogida en tu Airbnb de Los Corales". Punto VERIFICADO en Google Maps (memoria recogida-pagado-zona-2dic):
calle Aruba (Los Corales) → entrada de Whala!bávaro 450 m / 6 min a pie; Saona en Whala 7:50 AM (tabla de app.js).
También pone barrios en el título de la página general de Airbnb. Idempotente. --check = prueba en CI.
"""
import re, sys, json, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
D = 'https://excursionspuntacana.net/'
EN, ES = 'saona-from-airbnb-los-corales.html', 'es/isla-saona-desde-airbnb-los-corales.html'
T = {
 'en': dict(src='saona-from-airbnb.html', out=EN,
   title='Saona Island Tour from an Airbnb in Los Corales, Bávaro: Pickup 7:50 AM at Whala!bávaro, $75',
   desc='Staying in an Airbnb or apartment in Los Corales, Bávaro? Walk 6 minutes to the Whala!bávaro entrance, pickup around 7:50 AM, $75 per adult, pay by card, free cancellation up to 24 h.',
   crumb='From an Airbnb in Los Corales', kick='Saona Island · Airbnb in Los Corales',
   h1='Saona Island from an Airbnb in Los Corales: pickup spot, time and price',
   intro='If you are staying in an Airbnb, villa or apartment in <b>Los Corales</b> (Bávaro), your pickup spot for Saona Island is the <b>main entrance of the Whala!bávaro hotel</b>, about a <b>6-minute walk (450 m)</b> from Calle Aruba. Pickup is around <b>7:50 AM</b> and you are back around 6:00 PM. Price: <b>$75 per adult</b>, $37.50 for kids 5 to 8, ages 0 to 4 free. Pay by card on Stripe; free cancellation up to 24 hours before.',
   tmrw='<b>Going tomorrow?</b> Yes, $75 per adult. You can book and pay online until 4:00 AM Punta Cana time on the day of the tour. Your ticket arrives by email and WhatsApp right after you pay, and we confirm the exact time on WhatsApp the day before.',
   btn='Book Saona Island · $75', h2='Your pickup from Los Corales',
   rows=[('Where you stay','Airbnb, villa or apartment in Los Corales (Bávaro)'),('Pickup spot','Main entrance of Whala!bávaro hotel'),('Walk from Calle Aruba','About 6 minutes (450 m)'),('Approx. pickup','7:50 AM'),('Back','around 6:00 PM'),('Price per adult','$75'),('Kids','Ages 5 to 8: $37.50 · 0 to 4: free'),('Payment','Card, in US dollars, on Stripe. No cash.'),('Cancellation','Free up to 24 hours before')],
   other_h='Another street or neighborhood?', other='Send us your Airbnb pin on WhatsApp +1 (829) 962-1705 and we give you the nearest pickup spot on our route and the time before you pay. Same price: $75 per adult from Bávaro and Punta Cana. More: <a href="saona-from-airbnb.html">Saona Island from any Airbnb in Punta Cana or Bávaro</a>.',
   faq=[('Can I book Saona Island for tomorrow from an Airbnb in Los Corales?','Yes, $75 per adult. You can book and pay online until 4:00 AM Punta Cana time on the day of the tour; pickup around 7:50 AM at the main entrance of Whala!bávaro, a 6-minute walk from Calle Aruba. The ticket arrives by email and WhatsApp right after you pay.'),
        ('Can I do the Saona Island tour from an Airbnb in Los Corales?','Yes. Walk about 6 minutes (450 m) from Calle Aruba to the main entrance of the Whala!bávaro hotel; pickup is around 7:50 AM. $75 per adult, $37.50 kids 5 to 8, free under 5. Book online and pay by card on Stripe; free cancellation up to 24 hours before.'),
        ('Can I book Saona from Los Corales for tomorrow?','Yes, $75 per adult. You can book and pay online until 4:00 AM Punta Cana time on the day of the tour. The ticket arrives by email and WhatsApp right after you pay.'),
        ('Do I pay more because I am in an Airbnb?','No. The price depends on the area, not on the type of stay: $75 per adult from Los Corales and the rest of Bávaro.')],
   home='Home', saona='Saona Island', lang='en'),
 'es': dict(src='es/saona-desde-airbnb.html', out=ES,
   title='Isla Saona desde un Airbnb en Los Corales, Bávaro: recogida 7:50 AM en Whala!bávaro, $75',
   desc='¿Te alojas en un Airbnb o apartamento en Los Corales, Bávaro? Caminas 6 minutos a la entrada de Whala!bávaro, recogida hacia las 7:50 AM, $75 por adulto, pago con tarjeta, cancelación gratis hasta 24 h antes.',
   crumb='Desde un Airbnb en Los Corales', kick='Isla Saona · Airbnb en Los Corales',
   h1='Isla Saona desde un Airbnb en Los Corales: punto de recogida, hora y precio',
   intro='Si te alojas en un Airbnb, villa o apartamento en <b>Los Corales</b> (Bávaro), tu punto de recogida para Isla Saona es la <b>entrada principal del hotel Whala!bávaro</b>, a unos <b>6 minutos a pie (450 m)</b> desde la calle Aruba. La recogida es hacia las <b>7:50 AM</b> y regresas hacia las 6:00 PM. Precio: <b>$75 por adulto</b>, $37.50 niños de 5 a 8 años, gratis de 0 a 4. Pagas con tarjeta en Stripe; cancelación gratis hasta 24 horas antes.',
   tmrw='<b>¿Vas mañana?</b> Sí, $75 por adulto. Puedes reservar y pagar en línea hasta las 4:00 AM (hora de Punta Cana) del mismo día del tour. El ticket llega por correo y WhatsApp al pagar, y el día antes te confirmamos la hora exacta por WhatsApp.',
   btn='Reservar Isla Saona · $75', h2='Tu recogida desde Los Corales',
   rows=[('Dónde te alojas','Airbnb, villa o apartamento en Los Corales (Bávaro)'),('Punto de recogida','Entrada principal del hotel Whala!bávaro'),('A pie desde la calle Aruba','Unos 6 minutos (450 m)'),('Recogida aproximada','7:50 AM'),('Regreso','hacia las 6:00 PM'),('Precio por adulto','$75'),('Niños','De 5 a 8 años: $37.50 · 0 a 4: gratis'),('Pago','Tarjeta, en dólares, en Stripe. Sin efectivo.'),('Cancelación','Gratis hasta 24 horas antes')],
   other_h='¿Otra calle u otro barrio?', other='Mándanos el pin de tu Airbnb por WhatsApp +1 (829) 962-1705 y te damos el punto de recogida más cercano de nuestra ruta y la hora antes de pagar. Mismo precio: $75 por adulto desde Bávaro y Punta Cana. Más: <a href="saona-desde-airbnb.html">Isla Saona desde cualquier Airbnb en Punta Cana o Bávaro</a>.',
   faq=[('¿Puedo reservar Isla Saona para mañana desde un Airbnb en Los Corales?','Sí, $75 por adulto. Puedes reservar y pagar en línea hasta las 4:00 AM (hora de Punta Cana) del mismo día del tour; la recogida es hacia las 7:50 AM en la entrada principal de Whala!bávaro, a 6 minutos a pie de la calle Aruba. El ticket llega por correo y WhatsApp al pagar.'),
        ('¿Puedo ir a Isla Saona desde un Airbnb en Los Corales?','Sí. Caminas unos 6 minutos (450 m) desde la calle Aruba hasta la entrada principal del hotel Whala!bávaro; la recogida es hacia las 7:50 AM. $75 por adulto, $37.50 niños de 5 a 8, gratis menores de 5. Reservas en línea y pagas con tarjeta en Stripe; cancelación gratis hasta 24 horas antes.'),
        ('¿Puedo reservar Saona desde Los Corales para mañana?','Sí, $75 por adulto. Puedes reservar y pagar en línea hasta las 4:00 AM (hora de Punta Cana) del mismo día del tour. El ticket llega por correo y WhatsApp al pagar.'),
        ('¿Pago más por estar en un Airbnb?','No. El precio depende de la zona, no del tipo de alojamiento: $75 por adulto desde Los Corales y el resto de Bávaro.')],
   home='Inicio', saona='Isla Saona', lang='es'),
}
GEN = {'saona-from-airbnb.html': 'Saona Island Tour from an Airbnb in Punta Cana or Bávaro (Los Corales, El Cortecito, Cocotal, White Sands): Pickup and Price',
       'es/saona-desde-airbnb.html': 'Isla Saona desde un Airbnb en Punta Cana o Bávaro (Los Corales, El Cortecito, Cocotal, White Sands): recogida y precio'}
def esc(s): return s.replace('&','&amp;').replace('"','&quot;')
def build(k):
    c = T[k]; s = (R / c['src']).read_text(encoding='utf-8')
    head, body = s.split('</head>', 1)
    url = D + c['out']
    head = re.sub(r'<title>[^<]*</title>', '<title>' + c['title'].replace('&','&amp;') + '</title>', head, count=1)
    for a in ('name="description"', 'property="og:description"', 'name="twitter:description"'):
        head = re.sub(r'(<meta ' + a + r' content=")[^"]*', lambda m: m.group(1) + esc(c['desc']), head)
    for a in ('property="og:title"', 'name="twitter:title"'):
        head = re.sub(r'(<meta ' + a + r' content=")[^"]*', lambda m: m.group(1) + esc(c['title']), head)
    head = re.sub(r'<link rel="canonical" href="[^"]*"', f'<link rel="canonical" href="{url}"', head)
    head = re.sub(r'(<meta property="og:url" content=")[^"]*', lambda m: m.group(1) + url, head)
    head = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">', '', head)
    alts = f'<link rel="alternate" hreflang="en" href="{D}{EN}"><link rel="alternate" hreflang="es" href="{D}{ES}"><link rel="alternate" hreflang="x-default" href="{D}{EN}">'
    head = head.replace('<link rel="canonical"', alts + '<link rel="canonical"', 1)
    faq = {"@type": "FAQPage", "inLanguage": c['lang'], "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in c['faq']]}
    trip = {"@type": "TouristTrip", "name": c['h1'], "inLanguage": c['lang'], "url": url, "description": c['desc'],
            "provider": {"@type": "TravelAgency", "name": "Excursions Punta Cana", "legalName": "CASTILLO GLOBAL LLC", "telephone": "+18299621705", "url": D},
            "offers": {"@type": "Offer", "price": "75", "priceCurrency": "USD", "availability": "https://schema.org/InStock", "url": url, "validFrom": "2026-12-19"}}
    m = re.search(r'(<script type="application/ld\+json">)(.*?)(</script>)', head, re.S)
    data = json.loads(m.group(2)); g = data['@graph'] if '@graph' in data else [data]
    g = [x for x in g if x.get('@type') not in ('FAQPage', 'BreadcrumbList', 'TouristTrip', 'Article')] + [faq, trip]
    data = {"@context": "https://schema.org", "@graph": g}
    head = head[:m.start(2)] + json.dumps(data, ensure_ascii=False) + head[m.end(2):]
    # cuerpo: reemplazar desde <main ...> hasta "<h2>Pickup time and price by area"/"<h2>Hora..." (se conserva la tabla por zona y lo de abajo)
    i = body.index('<main id="main">'); j = body.index('<h2>', body.index('<h2>', body.index('<h2>', i) + 4) + 4)  # 3.er h2 = tabla por zona
    pre = '' if k == 'en' else ''
    rows = ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td></tr>' for a, b in c['rows'])
    lang_link = ('saona-island.html' if k == 'en' else 'saona-island.html')
    new = (f'<main id="main"><article class="art"><div class="wrap narrow"><nav class="art-crumb" aria-label="Breadcrumb"><a href="index.html">{c["home"]}</a><span aria-hidden="true">/</span><a href="{lang_link}">{c["saona"]}</a><span aria-hidden="true">/</span><span>{c["crumb"]}</span></nav>'
           f'<p class="kick">{c["kick"]}</p><h1>{c["h1"]}</h1><p class="intro big">{c["intro"]}</p><p class="tmrw">{c["tmrw"]}</p>'
           f'<p class="top-cta"><a class="btn btn-sea btn-lg" href="{lang_link}#bk-side">{c["btn"]}</a></p>'
           f'<h2>{c["h2"]}</h2><div class="art-tbl"><table><tbody>{rows}</tbody></table></div>'
           f'<h2>{c["other_h"]}</h2><p>{c["other"]}</p>')
    body = body[:i] + new + body[j:]
    # botón de idioma
    body = body.replace('href="../saona-from-airbnb.html" hreflang="en"', f'href="../{EN}" hreflang="en"').replace('href="es/saona-desde-airbnb.html" hreflang="es"', f'href="{ES}" hreflang="es"')
    import html as _h
    fq = '<div class="faq">' + ''.join(f'<details><summary>{_h.escape(q, quote=False)}</summary><p>{_h.escape(a, quote=False)}</p></details>' for q, a in c['faq']) + '</div>'
    body = re.sub(r'<div class="faq">.*?</div>', lambda m: fq, body, count=1, flags=re.S)
    out = (head + '</head>' + body).replace('.replace("/saona-from-airbnb.html"', '.replace("/' + EN + '"')
    (R / c['out']).write_text(out, encoding='utf-8')
def gen_titles():
    for f, t in GEN.items():
        p = R / f; s = p.read_text(encoding='utf-8')
        s = re.sub(r'<title>[^<]*</title>', '<title>' + t + '</title>', s, count=1)
        s = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + esc(t), s, count=1)
        link = ('<p class="airbnb-zona"><b>Los Corales:</b> pickup at the Whala!bávaro entrance, 6-minute walk, around 7:50 AM. <a href="saona-from-airbnb-los-corales.html">See details</a>.</p>' if not f.startswith('es/') else
                '<p class="airbnb-zona"><b>Los Corales:</b> recogida en la entrada de Whala!bávaro, a 6 minutos a pie, hacia las 7:50 AM. <a href="isla-saona-desde-airbnb-los-corales.html">Ver detalles</a>.</p>')
        if 'class="airbnb-zona"' not in s:
            i = s.index('</p>', s.index('class="top-cta"')) + 4
            s = s[:i] + link + s[i:]
        p.write_text(s, encoding='utf-8')
def sitemap():
    p = R / 'sitemap.xml'; s = p.read_text()
    for f in (EN, ES):
        if f'<loc>{D}{f}</loc>' not in s:
            alt = f'<xhtml:link rel="alternate" hreflang="en" href="{D}{EN}"/><xhtml:link rel="alternate" hreflang="es" href="{D}{ES}"/><xhtml:link rel="alternate" hreflang="x-default" href="{D}{EN}"/>'
            s = s.replace('</urlset>', f'<url><loc>{D}{f}</loc><lastmod>2026-12-19</lastmod>{alt}</url>\n</urlset>')
    p.write_text(s)
def check():
    bad = []
    for k, c in T.items():
        p = R / c['out']
        if not p.exists(): bad.append(c['out'] + ' no existe'); continue
        s = p.read_text(encoding='utf-8')
        for need in ('Whala!bávaro', '7:50 AM', '$75', '"TouristTrip"', '"FAQPage"', 'canonical" href="' + D + c['out']):
            if need not in s: bad.append(f"{c['out']} sin {need}")
        if 'noindex' in s.split('</head>')[0]: bad.append(c['out'] + ' noindex')
        if f'<loc>{D}{c["out"]}</loc>' not in (R / 'sitemap.xml').read_text(): bad.append(c['out'] + ' fuera del sitemap')
    print('\n'.join(bad) or 'OK Airbnb Los Corales EN+ES'); return bad
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(1 if check() else 0)
    build('en'); build('es'); gen_titles(); sitemap(); sys.exit(1 if check() else 0)
