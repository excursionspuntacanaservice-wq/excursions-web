#!/usr/bin/env python3
"""23-dic (espía de competencia, corrida 3): página "reservar directo vs Viator/GetYourGuide/hotel"
para TODAS las excursiones (EN + ES). Hueco: "Punta Cana excursions book direct" lo gana un solo
operador con páginas "vs Viator"; nosotros 0. Solo hechos nuestros; precios = lista de
punta-cana-excursion-prices.html. Se genera a partir de where-to-book-saona-island (plantilla).
Uso: python3 tools/book_direct_23dic.py         (genera)
     python3 tools/book_direct_23dic.py --check (prueba anti-regreso)"""
import re, sys, json, pathlib, warnings
warnings.filterwarnings("ignore")
R = pathlib.Path(__file__).resolve().parent.parent
D = "https://excursionspuntacana.net"
EN_F, ES_F = "book-punta-cana-excursions-direct.html", "es/reservar-excursiones-punta-cana-directo.html"
EN_T = "Book Punta Cana excursions direct: vs Viator, GetYourGuide and hotel desk"
ES_T = "Reservar excursiones en Punta Cana directo: vs Viator, GetYourGuide y hotel"
EN_D = "Saona $75 direct vs about $120 at hotel desks. Hotel pickup included, free cancellation 24 h, card on Stripe. Prices of every tour."
ES_D = "Saona $75 directo vs unos $120 en el tour desk del hotel. Recogida en tu hotel incluida, cancelación gratis 24 h, tarjeta en Stripe. Precio de cada tour."

TOURS = [  # (EN nombre, ES nombre, página, precio EN, precio ES)
 ("Saona Island", "Isla Saona", "saona-island.html", "$75", "$75"),
 ("Saona VIP (4 beaches)", "Saona VIP (4 playas)", "saona-vip.html", "$120", "$120"),
 ("Catalina Island", "Isla Catalina", "catalina-island.html", "$75", "$75"),
 ("Santo Domingo city tour", "Tour de Santo Domingo", "santo-domingo.html", "$75", "$75"),
 ("Samaná and Cayo Levantado", "Samaná y Cayo Levantado", "samana.html", "$110", "$110"),
 ("Snorkeling catamaran", "Catamarán de snorkel", "snorkeling-punta-cana.html", "$65", "$65"),
 ("Horseback riding", "Paseo a caballo", "horseback-riding.html", "$75", "$75"),
 ("Hip hop party boat (18+)", "Hip hop party boat (18+)", "party-boat.html", "$65", "$65"),
 ("Dune buggy / ATV", "Buggy / ATV", "buggy.html", "$80 single · $90 double", "$80 individual · $90 doble"),
 ("Swim with dolphins", "Nado con delfines", "dolphin-explorer.html", "$120", "$120"),
]

EN = dict(
 lang="en", crumb=("Home", "Book direct"), kick="Punta Cana · compare",
 h1="Book Punta Cana excursions direct: vs Viator, GetYourGuide and the hotel tour desk",
 intro='You can book a Punta Cana excursion in three places: at your hotel tour desk, on a booking website (Viator, GetYourGuide, Civitatis) or direct with a local company. For Saona Island the hotel desk usually charges <b>around $120 per adult</b>; booking websites showed <b>$59 to $90</b> in November 2026; direct with us it is <b>$75</b> with hotel pickup. Below: what booking direct means with us, the price of every tour and what to ask before paying anyone.',
 cta=("See all tours", "index.html#tours"),
 h_cmp="Hotel desk, booking website or direct",
 cols=("Where", "Good", "Keep in mind"),
 rows=[("Hotel tour desk", "You book in person without leaving the hotel.", "Usually the most expensive option (Saona around $120 per adult)."),
       ("Booking websites (Viator, GetYourGuide, Civitatis)", "Many published reviews and many operators to compare in one place.", "A local company runs the tour. Check who it is, if pickup from your area is included, the pickup time and who helps you on the day."),
       ("Direct with a local company (us)", "One price with nobody in between, hotel pickup included and confirmed the day before, the same WhatsApp before, during and after the tour.", "We have fewer published reviews than the big websites. Ask us anything on WhatsApp before you pay.")],
 h_us="What booking direct means with us",
 us=["<b>Direct price.</b> We do not resell on booking platforms, so there is no reseller margin in your price.",
     "<b>Hotel pickup included</b> from Bávaro and Punta Cana hotels; we confirm your exact pickup time on WhatsApp the day before.",
     "<b>Free cancellation up to 24 hours before</b> with a full refund, plus one free date change.",
     "<b>Card payment on Stripe</b>, in US dollars, with Apple Pay and Google Pay where your phone supports them. We never ask for card numbers on WhatsApp.",
     "<b>Ticket by email and WhatsApp</b> right after paying.",
     "<b>Answers on WhatsApp in minutes</b>, in 7 languages, from the same team before and after you pay.",
     "<b>A registered US company:</b> CASTILLO GLOBAL LLC, dba Excursions Punta Cana."],
 h_pr="Direct price of every tour", pcols=("Tour", "Price per adult"),
 pnote='Prices with pickup from Bávaro and Punta Cana hotels. From Uvero Alto, Cap Cana and Macao some tours cost more; you see the exact total before paying. Kids and groups: <a href="punta-cana-excursion-prices.html">every tour in one table</a>.',
 h_q="5 questions to ask before paying for any excursion",
 q=["<b>Is pickup from my hotel included, and at what time?</b> With us, yes, and we confirm the exact time on WhatsApp the day before.",
    "<b>Is there any cash charge on the day?</b> Not with us: the full total is paid by card when you book.",
    "<b>What is the cancellation policy?</b> With us, free up to 24 hours before with a full refund, plus one free date change.",
    "<b>Who answers if something changes on the day?</b> With us, the same WhatsApp you booked on: +1 (829) 962-1705.",
    "<b>Which drinks are included?</b> It depends on the tour; each tour page lists what is and is not included."],
 h_how="How to book direct with us",
 how=['Choose your tour on the <a href="index.html#tours">tours page</a>, pick the date and group size, or message us on WhatsApp.',
      "Pay by card on Stripe's secure page, in US dollars.",
      "You get your ticket by email and WhatsApp, and we confirm your pickup the day before."],
 h_more="More guides",
 more=[("where-to-book-saona-island.html", "Where to book Saona Island: hotel, website or direct"), ("book-punta-cana-excursions-safely.html", "How to book Punta Cana excursions safely online"), ("punta-cana-excursion-prices.html", "Punta Cana excursion prices: every tour in one table"), ("punta-cana-excursions-tomorrow.html", "Punta Cana excursions for tomorrow"), ("how-to-book-and-pay.html", "How to book and pay"), ("about-us.html", "About us")],
 h_faq="Frequently asked questions",
 faq=[("Is it cheaper to book Punta Cana excursions direct?", "Usually yes. For Saona Island the hotel tour desk usually charges around $120 per adult; direct with us it is $75 with hotel pickup from Bávaro and Punta Cana."),
      ("Is it safe to book direct with a local company?", "With us you pay by card on a Stripe page, get your ticket by email and WhatsApp right away and can cancel free up to 24 hours before for a full refund. We do not take cash."),
      ("Can I change the date after booking?", "Yes. You can change your date once for free, and cancel free up to 24 hours before for a full refund."),
      ("Can I book for tomorrow?", "Online until 10:00 PM Punta Cana time the day before. After that, message us on WhatsApp."),
      ("Who is Excursions Punta Cana?", "A Punta Cana tour company that sells direct on its website and on WhatsApp. The legal name is CASTILLO GLOBAL LLC. Payments are processed by Stripe.")],
 upd="Prices and policies checked on December 23, 2026.",
 fin=("Prefer to book direct?", "See your total before you pay. Cancel free up to 24 h before.", "See all tours", "index.html#tours"),
 wa_txt="Hi%21%20I%20want%20to%20book%20an%20excursion%20direct%20with%20you.%20My%20hotel%20is%20",
 wa_lbl="Message us on WhatsApp",
)
ES = dict(
 lang="es", crumb=("Inicio", "Reservar directo"), kick="Punta Cana · comparar",
 h1="Reservar excursiones en Punta Cana directo: vs Viator, GetYourGuide y el tour desk del hotel",
 intro='Una excursión en Punta Cana se puede reservar en tres sitios: en el tour desk de tu hotel, en una web de reservas (Viator, GetYourGuide, Civitatis) o directo con una empresa local. Para Isla Saona el hotel suele cobrar <b>unos $120 por adulto</b>; las webs de reservas mostraban <b>de $59 a $90</b> en noviembre de 2026; directo con nosotros son <b>$75</b> con recogida en tu hotel. Abajo: qué significa reservar directo con nosotros, el precio de cada tour y qué preguntar antes de pagarle a nadie.',
 cta=("Ver todas las excursiones", "index.html#tours"),
 h_cmp="Hotel, web de reservas o directo",
 cols=("Dónde", "A favor", "Ten en cuenta"),
 rows=[("Tour desk del hotel", "Reservas en persona sin salir del hotel.", "Suele ser la opción más cara (Saona unos $120 por adulto)."),
       ("Webs de reservas (Viator, GetYourGuide, Civitatis)", "Muchas reseñas publicadas y muchas empresas para comparar en un solo sitio.", "El tour lo hace una empresa local. Mira cuál es, si la recogida en tu zona está incluida, a qué hora y quién te ayuda ese día."),
       ("Directo con una empresa local (nosotros)", "Un solo precio sin nadie en medio, recogida en tu hotel incluida y confirmada el día antes, y el mismo WhatsApp antes, durante y después.", "Tenemos menos reseñas publicadas que las webs grandes. Pregúntanos lo que quieras por WhatsApp antes de pagar.")],
 h_us="Qué significa reservar directo con nosotros",
 us=["<b>Precio directo.</b> No revendemos en plataformas de reservas, así que tu precio no lleva margen de revendedor.",
     "<b>Recogida en tu hotel incluida</b> desde hoteles de Bávaro y Punta Cana; te confirmamos la hora exacta por WhatsApp el día antes.",
     "<b>Cancelación gratis hasta 24 horas antes</b> con reembolso completo, y un cambio de fecha gratis.",
     "<b>Pago con tarjeta en Stripe</b>, en dólares, con Apple Pay y Google Pay si tu teléfono lo permite. Nunca pedimos números de tarjeta por WhatsApp.",
     "<b>Ticket por correo y WhatsApp</b> justo después de pagar.",
     "<b>Respuesta por WhatsApp en minutos</b>, en 7 idiomas, del mismo equipo antes y después de pagar.",
     "<b>Empresa registrada en EE. UU.:</b> CASTILLO GLOBAL LLC, dba Excursions Punta Cana."],
 h_pr="Precio directo de cada excursión", pcols=("Excursión", "Precio por adulto"),
 pnote='Precios con recogida en hoteles de Bávaro y Punta Cana. Desde Uvero Alto, Cap Cana y Macao algunos tours cuestan más; ves el total exacto antes de pagar. Niños y grupos: <a href="precios-excursiones-punta-cana.html">todos los tours en una tabla</a>.',
 h_q="5 preguntas antes de pagar cualquier excursión",
 q=["<b>¿Incluye recogida en mi hotel y a qué hora?</b> Con nosotros sí, y te confirmamos la hora exacta por WhatsApp el día antes.",
    "<b>¿Hay que pagar algo en efectivo ese día?</b> Con nosotros no: el total se paga con tarjeta al reservar.",
    "<b>¿Cuál es la política de cancelación?</b> Con nosotros, gratis hasta 24 horas antes con reembolso completo, y un cambio de fecha gratis.",
    "<b>¿Quién responde si algo cambia ese día?</b> Con nosotros, el mismo WhatsApp donde reservaste: +1 (829) 962-1705.",
    "<b>¿Qué bebidas incluye?</b> Depende del tour; cada página dice qué incluye y qué no."],
 h_how="Cómo reservar directo con nosotros",
 how=['Elige tu excursión en la <a href="index.html#tours">página de tours</a>, la fecha y cuántos van, o escríbenos por WhatsApp.',
      "Paga con tarjeta en la página segura de Stripe, en dólares.",
      "Recibes tu ticket por correo y WhatsApp, y te confirmamos la recogida el día antes."],
 h_more="Más guías",
 more=[("donde-reservar-isla-saona.html", "Dónde reservar Isla Saona: hotel, web o directo"), ("reservar-excursiones-punta-cana-seguro.html", "Cómo reservar excursiones en Punta Cana de forma segura"), ("precios-excursiones-punta-cana.html", "Precios de excursiones en Punta Cana: todos en una tabla"), ("como-reservar-y-pagar.html", "Cómo reservar y pagar"), ("quienes-somos.html", "Quiénes somos")],
 h_faq="Preguntas frecuentes",
 faq=[("¿Es más barato reservar las excursiones de Punta Cana directo?", "Normalmente sí. Para Isla Saona el tour desk del hotel suele cobrar unos $120 por adulto; directo con nosotros son $75 con recogida en hoteles de Bávaro y Punta Cana."),
      ("¿Es seguro reservar directo con una empresa local?", "Con nosotros pagas con tarjeta en una página de Stripe, recibes tu ticket por correo y WhatsApp al momento y puedes cancelar gratis hasta 24 horas antes con reembolso completo. No aceptamos efectivo."),
      ("¿Puedo cambiar la fecha después de reservar?", "Sí. Puedes cambiar la fecha una vez gratis y cancelar gratis hasta 24 horas antes con reembolso completo."),
      ("¿Puedo reservar para mañana?", "En línea hasta las 10:00 PM hora de Punta Cana del día antes. Después, escríbenos por WhatsApp."),
      ("¿Quién es Excursions Punta Cana?", "Una empresa de excursiones en Punta Cana que vende directo en su web y por WhatsApp. El nombre legal es CASTILLO GLOBAL LLC. Los pagos los procesa Stripe.")],
 upd="Precios y políticas revisados el 23 de diciembre de 2026.",
 fin=("¿Prefieres reservar directo?", "Ve el total antes de pagar. Cancelación gratis hasta 24 h antes.", "Ver todas las excursiones", "index.html#tours"),
 wa_txt="Hola%21%20Quiero%20reservar%20una%20excursi%C3%B3n%20directo%20con%20ustedes.%20Mi%20hotel%20es%20",
 wa_lbl="Escríbenos por WhatsApp",
)

def article(L, es):
    t = lambda x: x
    h = [f'<nav class="art-crumb" aria-label="Breadcrumb"><a href="index.html">{L["crumb"][0]}</a><span aria-hidden="true">/</span><span>{L["crumb"][1]}</span></nav>',
         f'<p class="kick">{L["kick"]}</p><h1>{L["h1"]}</h1><p class="intro big">{L["intro"]}</p>',
         f'<p class="top-cta"><a class="btn btn-sea btn-lg" href="{L["cta"][1]}">{L["cta"][0]}</a></p>',
         f'<h2>{L["h_cmp"]}</h2><div class="art-tbl"><table><thead><tr>' + ''.join(f'<th scope="col">{c}</th>' for c in L["cols"]) + '</tr></thead><tbody>' +
         ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td></tr>' for a, b, c in L["rows"]) + '</tbody></table></div>',
         f'<h2>{L["h_us"]}</h2><ul>' + ''.join(f'<li>{x}</li>' for x in L["us"]) + '</ul>',
         f'<h2>{L["h_pr"]}</h2><div class="art-tbl"><table><thead><tr><th scope="col">{L["pcols"][0]}</th><th scope="col">{L["pcols"][1]}</th></tr></thead><tbody>' +
         ''.join(f'<tr><th scope="row"><a href="{p}">{(n2 if es else n1)}</a></th><td>{(pe if es else pn)}</td></tr>' for n1, n2, p, pn, pe in TOURS) + f'</tbody></table></div><p>{L["pnote"]}</p>',
         f'<h2>{L["h_q"]}</h2><ol>' + ''.join(f'<li>{x}</li>' for x in L["q"]) + '</ol>',
         f'<h2>{L["h_how"]}</h2><ol>' + ''.join(f'<li>{x}</li>' for x in L["how"]) + '</ol>',
         f'<h2>{L["h_more"]}</h2><ul class="art-links">' + ''.join(f'<li><a href="{u}">{n}</a></li>' for u, n in L["more"]) + '</ul>',
         f'<h2>{L["h_faq"]}</h2><div class="faq">' + ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in L["faq"]) + '</div>',
         f'<p class="art-upd">{L["upd"]}</p>']
    return '<article class="art"><div class="wrap narrow">' + ''.join(h) + '</div></article>'

def final(L, tpl):
    a, b, c, u = L["fin"]
    i = tpl.find('<section class="final">'); j = tpl.find('</section>', i) + len('</section>')
    sec = tpl[i:j]
    sec = re.sub(r'<h2>[^<]*</h2><p>[^<]*</p>', f'<h2>{a}</h2><p>{b}</p>', sec, 1)
    sec = re.sub(r'<a class="btn btn-sea btn-lg hero-cta" href="[^"]*">[^<]*</a>', f'<a class="btn btn-sea btn-lg hero-cta" href="{u}">{c}</a>', sec, 1)
    sec = re.sub(r'wa\.me/18299621705\?text=[^"]*"', f'wa.me/18299621705?text={L["wa_txt"]}"', sec, 1)
    sec = re.sub(r'(</svg><span>)[^<]*(</span></a></div></div></section>)', lambda m: m.group(1) + L["wa_lbl"] + m.group(2), sec, 1)
    return tpl[:i] + sec + tpl[j:]

def ld(L, url, es):
    crumbs = [{"@type": "ListItem", "position": 1, "name": L["crumb"][0], "item": D + ("/es/index.html" if es else "/index.html")},
              {"@type": "ListItem", "position": 2, "name": L["crumb"][1], "item": url}]
    faq = [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in L["faq"]]
    return faq, crumbs

def build(src, L, url, en_url, es_url, title, desc, es):
    s = (R / src).read_text(encoding="utf-8")
    # redirección de idioma
    if es:
        s = s.replace('return location})().replace("/where-to-book-saona-island.html"', 'return location})().replace("/' + EN_F + '"')
    else:
        s = re.sub(r'var m=\{[^}]*\};', 'var m={"es": "' + ES_F + '"};', s, 1)
    s = re.sub(r'<title>[^<]*</title>', f'<title>{title}</title>', s, 1)
    s = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{desc}">', s, 1)
    s = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">', s, 1)
    s = re.sub(r'(<link rel="alternate" hreflang="[^"]+" href="[^"]*">)+',
               f'<link rel="alternate" hreflang="en" href="{en_url}"><link rel="alternate" hreflang="es" href="{es_url}"><link rel="alternate" hreflang="x-default" href="{en_url}">', s, 1)
    s = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{title}">', s, 1)
    s = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{desc}">', s, 1)
    s = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{url}">', s, 1)
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)
    g = json.loads(m.group(1)); faq, crumbs = ld(L, url, es)
    for n in g["@graph"]:
        if n["@type"] == "FAQPage": n["mainEntity"] = faq
        if n["@type"] == "BreadcrumbList": n["itemListElement"] = crumbs
    s = s[:m.start(1)] + json.dumps(g, ensure_ascii=False) + s[m.end(1):]
    i = s.find('<article'); j = s.find('</article>') + len('</article>')
    s = s[:i] + article(L, es) + s[j:]
    s = final(L, s)
    # enlaces de idioma (cabecera y pie)
    if es:
        s = s.replace('href="/where-to-book-saona-island.html?lang=en" hreflang="en">English</a>', f'href="/{EN_F}?lang=en" hreflang="en">English</a>')
    else:
        s = s.replace('<a class="lang" href="/es/donde-reservar-isla-saona.html" hreflang="es">Español</a>', f'<a class="lang" href="/{ES_F}" hreflang="es">Español</a>')
    s = re.sub(r'<p class="ftr-legal"><a href="/where-to-book-saona-island\.html\?lang=en"[^\n]*?</p>',
               f'<p class="ftr-legal"><a href="/{EN_F}?lang=en" hreflang="en" lang="en">English</a> · <a href="/{ES_F}" hreflang="es" lang="es">Español</a></p>', s, 1)
    return s

def gen():
    en_url, es_url = f"{D}/{EN_F}", f"{D}/{ES_F}"
    (R / EN_F).write_text(build("where-to-book-saona-island.html", EN, en_url, en_url, es_url, EN_T, EN_D, False), encoding="utf-8")
    (R / ES_F).write_text(build("es/donde-reservar-isla-saona.html", ES, es_url, en_url, es_url, ES_T, ES_D, True), encoding="utf-8")
    sm = (R / "sitemap.xml").read_text()
    alt = f'<xhtml:link rel="alternate" hreflang="en" href="{en_url}"/><xhtml:link rel="alternate" hreflang="es" href="{es_url}"/><xhtml:link rel="alternate" hreflang="x-default" href="{en_url}"/>'
    for u in (en_url, es_url):
        if f"<loc>{u}</loc>" not in sm:
            sm = sm.replace("</urlset>", f"<url><loc>{u}</loc><lastmod>2026-12-23</lastmod>{alt}</url>\n</urlset>")
    (R / "sitemap.xml").write_text(sm)
    ll = (R / "llms.txt").read_text()
    if EN_F not in ll:
        ll = ll.replace("- [Where to book Saona Island (English)](https://excursionspuntacana.net/where-to-book-saona-island.html)",
            "- [Where to book Saona Island (English)](https://excursionspuntacana.net/where-to-book-saona-island.html)\n"
            f"- [Book Punta Cana excursions direct vs Viator, GetYourGuide and hotel desk (English)]({en_url})\n"
            f"- [Reservar excursiones en Punta Cana directo vs Viator, GetYourGuide y hotel (Español)]({es_url})", 1)
        (R / "llms.txt").write_text(ll)
    # enlace desde las guías "reservar seguro" (solo se AÑADE un <li>)
    for f, prev, li in (("book-punta-cana-excursions-safely.html", '<a href="where-to-book-saona-island.html">', f'<li><a href="{EN_F}">Book Punta Cana excursions direct vs Viator and GetYourGuide</a></li>'),
                        ("es/reservar-excursiones-punta-cana-seguro.html", '<a href="donde-reservar-isla-saona.html">', f'<li><a href="reservar-excursiones-punta-cana-directo.html">Reservar excursiones directo vs Viator y GetYourGuide</a></li>')):
        p = R / f; s = p.read_text(encoding="utf-8")
        if li in s: continue
        k = s.find('<li>' + prev)
        if k < 0: print("aviso: sin ancla en", f); continue
        s = s[:k] + li + s[k:]; p.write_text(s, encoding="utf-8")

def check():
    bad = []; sm = (R / "sitemap.xml").read_text()
    PROH = ["limited", "fills up", "se llena", "cupos", "plazas limitadas", "temporada alta", "discount", "descuento", "piña colada incluida", "tip", "propina", "30 %", "30%", "PayPal", "cash on the day is"]
    for f, es in ((EN_F, False), (ES_F, True)):
        p = R / f
        if not p.exists(): bad.append(f + " no existe"); continue
        s = p.read_text(encoding="utf-8"); head = s.split("</head>")[0]
        if "noindex" in head: bad.append(f + " noindex")
        if f"<loc>{D}/{f}</loc>" not in sm: bad.append(f + " fuera del sitemap")
        art = s[s.find("<article"):s.find("</article>")]
        txt = re.sub(r"<[^>]+>", " ", art)
        for w in PROH:
            if re.search(r"\b" + re.escape(w) + r"\b", txt, re.I): bad.append(f"{f}: palabra prohibida {w!r}")
        for n1, n2, pg, pn, pe in TOURS:
            if f'href="{pg}">{n2 if es else n1}</a></th><td>{pe if es else pn}</td>' not in art: bad.append(f"{f}: precio {n1}")
            if not (R / ("es/" if es else "") / pg).exists() and not (R / (("es/" + pg) if es else pg)).exists(): bad.append(f"{f}: enlace roto {pg}")
        if "$120" not in art or "$75" not in art: bad.append(f + " sin ancla $120/$75")
        if "24 h" not in txt: bad.append(f + " sin cancelación 24 h")
        if "CASTILLO GLOBAL LLC" not in txt: bad.append(f + " sin LLC")
        m = re.search(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)
        try: json.loads(m.group(1))
        except Exception as e: bad.append(f"{f}: JSON-LD roto {e}")
    print("\n".join(bad) or "OK book-direct 23-dic (EN+ES)"); sys.exit(1 if bad else 0)

if __name__ == "__main__":
    check() if "--check" in sys.argv else gen()
