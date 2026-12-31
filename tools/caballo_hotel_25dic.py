#!/usr/bin/env python3
"""25-dic: paseo a caballo por hotel exacto (EN + ES), como buggy_atv_hotel_24dic.py, más la pregunta "con niños" en la página de precio ES y llms.txt.

Dato: medido en ChatGPT el 25-dic, con hotel + caballo en Macao salimos 0; las páginas de buggy por hotel lo llevaron al 1.º.
Horas: SOLO de las tablas horseback-riding-from-<zona>-hotels.html (iguales a app.js); hotel sin hora fija no tiene página. Precio: PRECIOS-Y-REGLAS.md ($75 / $37.50).
La duración total con traslado no está confirmada: no se escribe. Medir 27-dic y 7-ene: citas en ChatGPT (base 0); 21-ene: impresiones y clics (base 0).
Uso: python3 tools/caballo_hotel_25dic.py [--check]"""
import html, json, pathlib, re, sys
from urllib.parse import quote
R = pathlib.Path(__file__).resolve().parent.parent
D = 'https://excursionspuntacana.net/'
ZONAS = ['bavaro', 'cabeza-de-toro', 'macao']
ZSH = {'en': 'horseback-riding-from-{}-hotels.html', 'es': 'es/paseo-a-caballo-desde-hoteles-de-{}.html'}
OUT = {'en': 'horseback-riding-from-{}.html', 'es': 'es/paseo-a-caballo-desde-{}.html'}
ZPAG = {'en': 'tours-from-{}.html', 'es': 'excursiones-desde-{}.html'}
PRECIO_ES = 'es/paseo-a-caballo-punta-cana-precio.html'
A, Z = '<!--hr25-->', '<!--/hr25-->'
e = lambda x: html.escape(x, quote=True)
read = lambda f: (R / f).read_text(encoding='utf-8')
limpia = lambda s: re.sub(re.escape(A) + '.*?' + re.escape(Z), '', s, flags=re.S)
la = lambda x: ('la ' if x.startswith('1:') else 'las ') + x
QK = '¿Se puede hacer el paseo a caballo al atardecer con niños?'
RK = ('Sí. Los niños de 2 a 12 años pagan $37.50 y los menores de 2 van gratis. Una familia de 2 adultos y 2 niños paga $225 en total, con recogida y regreso al hotel, guía, equipo, casco y agua. '
      'El paseo es de 4:00 a 6:00 PM en la playa de Uvero Alto, con caballos tranquilos y sin experiencia previa.')

def rows(l, z):
    """slug -> (nombre, [4 horas]); solo hoteles con hora fija"""
    pat = r'<tr><td><a href="' + ZPAG[l].replace('{}', '([a-z0-9-]+)') + r'">([^<]+)</a></td><td>(.*?)</td>'
    d = {s: (html.unescape(n), re.findall(r'(\d+:\d\d [AP]M) · ', x)) for s, n, x in re.findall(pat, read(ZSH[l].format(z)))}
    return {s: v for s, v in d.items() if len(v[1]) == 4}

def datos(l, slug, h, t, z):
    a, b, c, d = t; zl = ZSH[l].format(z).split('/')[-1]; hay = lambda f: (R / ('' if l == 'en' else 'es') / f).exists()
    if l == 'en':
        x = dict(title=f'Horseback riding from {h}: {a} pickup, $75', desc=f'Horseback riding with pickup at {h}: Macao Beach at {a}, {b}, {c} or {d}, or the sunset ride. $75 per adult, $37.50 kids 2–12.',
            h1=f'Horseback riding from {h}: pickup time and price', kick='Horseback riding · hotel pickup',
            intro=f'<b>Excursions Punta Cana</b> picks you up at <b>{e(h)}</b> for the <b>Macao Beach horseback ride</b> at about <b>{a}</b>, <b>{b}</b>, <b>{c}</b> or <b>{d}</b>. For the <b>sunset ride</b> in Uvero Alto, from 4:00 to 6:00 PM, we confirm your pickup time on WhatsApp. It costs <b>$75 per adult</b> and <b>$37.50 for kids 2–12</b>, with pickup and return included. Two adults pay <b>$150</b> and a family of 2 adults and 2 kids pays <b>$225 in total</b>. Free cancellation up to 24 hours before.',
            t1=f'Pickup at {h}', th=('Ride', 'Approx. pickup'), tr=[('Macao Beach · early morning', a), ('Macao Beach · morning', b), ('Macao Beach · afternoon', c), ('Macao Beach · late afternoon', d), ('Sunset in Uvero Alto, 4:00–6:00 PM', 'Confirmed on WhatsApp')],
            n1='We confirm your exact time and pickup point on WhatsApp the day before. The transport waits 10 minutes.',
            t2='What you pay', gh=('Group', 'Total'), gr=[('1 adult', '$75'), ('2 adults', '$150'), ('2 adults + 1 child (2–12)', '$187.50'), ('2 adults + 2 children (2–12)', '$225'), ('Under 2', 'Free')],
            n2='Final price in US dollars, by card on Stripe. Hotel pickup is included and there is nothing to pay at pickup.',
            t3='Macao Beach or sunset?', n3='The Macao ride takes about 2 hours through the Dominican countryside and along Macao Beach. The sunset ride is on the beach in Uvero Alto, from 4:00 to 6:00 PM. Both cost the same, with calm horses, a helmet and a guide who goes at your pace. No experience needed. Bring long pants, closed shoes, sunscreen and a cap.',
            faq=[(f'What time is horseback riding pickup at {h}?', f'For the Macao Beach ride, about {a}, {b}, {c} or {d}, depending on the departure you choose. For the sunset ride in Uvero Alto (4:00–6:00 PM) we confirm the time on WhatsApp. The exact time is confirmed the day before.'),
                 (f'How much is horseback riding from {h}?', '$75 per adult and $37.50 for kids 2–12; under 2 go free. Hotel pickup and return, horse, helmet and guide are included. Two adults pay $150, and a family of 2 adults and 2 kids pays $225.'),
                 ('Can kids go?', 'Yes. Kids 2–12 pay half price and under 2 go free. The horses are calm and no experience is needed.'),
                 ('Can I book for tomorrow?', 'Yes. Book online until 10:00 PM Punta Cana time the day before. Your ticket arrives by email right after paying.'),
                 ('Can I cancel?', 'Yes, free cancellation up to 24 hours before, with a full refund.')],
            links=[('horseback-riding-punta-cana-dates.html', 'Every date horseback riding runs'), ('horseback-riding-punta-cana-price.html', 'Sunset or Macao: price and which ride to choose'), (zl, 'Horseback pickup time at nearby hotels'), (f'dune-buggy-atv-from-{slug}.html', f'Buggy and ATV from {h}'), (f'saona-island-from-{slug}.html', f'Saona Island from {h}'), (f'tours-from-{slug}.html', f'All tours from {h}')],
            fest='Horseback riding <b>does not run on December 25 and 31, 2026 or January 1, 2027</b>. The calendar only shows the dates we run.',
            cta='Book horseback riding · $75', msg=f'Hi! I want to go horseback riding from {h}. Date and people: ', home='Home', crumb='Horseback riding', fq='Frequently asked questions', more='More information', upd='Times and prices checked on December 25, 2026.',
            fh='Ready to ride?', fp='Pick your date and pay by card. Free cancellation up to 24 hours before.', wa='Ask on WhatsApp')
        if len(x['title']) > 70: x['title'] = x['title'].replace('Horseback riding', 'Horse riding')
    else:
        x = dict(title=f'Paseo a caballo desde {h}: recogida {a}, $75', desc=f'Paseo a caballo con recogida en {h}: playa Macao {a}, {b}, {c} o {d}, o atardecer. $75 por adulto, $37.50 niños 2–12.',
            h1=f'Paseo a caballo desde {h}: hora de recogida y precio', kick='Paseo a caballo · recogida en el hotel',
            intro=f'<b>Excursions Punta Cana</b> te recoge en <b>{e(h)}</b> para el paseo a caballo por <b>playa Macao</b> a eso de las <b>{a}</b>, las <b>{b}</b>, {la(c).split(" ")[0]} <b>{c}</b> o las <b>{d}</b>. Para el del <b>atardecer</b> en Uvero Alto, de 4:00 a 6:00 PM, te confirmamos la hora por WhatsApp. Cuesta <b>$75 por adulto</b> y <b>$37.50 por niño de 2 a 12 años</b>, con recogida y regreso incluidos. Dos adultos pagan <b>$150</b> y una familia de 2 adultos y 2 niños paga <b>$225 en total</b>. Cancelas gratis hasta 24 horas antes.',
            t1=f'Recogida en {h}', th=('Paseo', 'Recogida aproximada'), tr=[('Playa Macao · temprano', a), ('Playa Macao · mañana', b), ('Playa Macao · tarde', c), ('Playa Macao · tarde (2.º)', d), ('Atardecer en Uvero Alto, 4:00 a 6:00 PM', 'Se confirma por WhatsApp')],
            n1='La hora exacta y el punto se confirman por WhatsApp el día antes. El transporte espera 10 minutos.',
            t2='Cuánto pagas', gh=('Grupo', 'Total'), gr=[('1 adulto', '$75'), ('2 adultos', '$150'), ('2 adultos + 1 niño (2 a 12 años)', '$187.50'), ('2 adultos + 2 niños (2 a 12 años)', '$225'), ('Menores de 2', 'Gratis')],
            n2='Precio final en dólares, con tarjeta en Stripe. La recogida en el hotel está incluida y no pagas nada en la recogida.',
            t3='¿Macao o atardecer?', n3='El paseo de Macao dura unas 2 horas por el campo dominicano y la playa Macao. El del atardecer es en la playa de Uvero Alto, de 4:00 a 6:00 PM. Cuestan lo mismo, con caballos tranquilos, casco y un guía que va a tu ritmo. No necesitas experiencia. Lleva pantalón largo, zapatos cerrados, protector solar y gorra.',
            faq=[(f'¿A qué hora recogen en {h} para el paseo a caballo?', f'Para playa Macao, a eso de las {a}, las {b}, {la(c)} o las {d}, según la salida que elijas. Para el atardecer en Uvero Alto (4:00 a 6:00 PM) la hora se confirma por WhatsApp. La hora exacta se confirma el día antes.'),
                 (f'¿Cuánto cuesta el paseo a caballo desde {h}?', '$75 por adulto y $37.50 por niño de 2 a 12 años; los menores de 2 van gratis. Incluye recogida y regreso al hotel, caballo, casco y guía. Dos adultos pagan $150, y una familia de 2 adultos y 2 niños paga $225.'),
                 ('¿Pueden ir niños?', 'Sí. De 2 a 12 años pagan la mitad y los menores de 2 van gratis. Los caballos son tranquilos y no hace falta experiencia.'),
                 ('¿Puedo reservar para mañana?', 'Sí. Reservas en línea hasta las 10:00 PM, hora de Punta Cana, del día antes. El ticket llega por correo apenas pagas.'),
                 ('¿Puedo cancelar?', 'Sí, cancelación gratis hasta 24 horas antes, con reembolso completo.')],
            links=[('paseo-a-caballo-punta-cana-fechas.html', 'Todas las fechas en que sale el paseo a caballo'), ('paseo-a-caballo-punta-cana-precio.html', 'Atardecer o Macao: precio y cuál elegir'), (zl, 'Hora de recogida en hoteles cercanos'), (f'buggy-atv-desde-{slug}.html', f'Buggy y ATV desde {h}'), (f'isla-saona-desde-{slug}.html', f'Isla Saona desde {h}'), (f'excursiones-desde-{slug}.html', f'Todas las excursiones desde {h}')],
            fest='El paseo a caballo <b>no sale el 25 ni el 31 de diciembre de 2026 ni el 1 de enero de 2027</b>. El calendario solo muestra los días que salimos.',
            cta='Reservar paseo a caballo · $75', msg=f'¡Hola! Quiero el paseo a caballo desde {h}. Fecha y personas: ', home='Inicio', crumb='Paseo a caballo', fq='Preguntas frecuentes', more='Más información', upd='Horas y precios revisados el 25 de diciembre de 2026.',
            fh='¿Listo para montar?', fp='Elige tu fecha y paga con tarjeta. Cancelas gratis hasta 24 horas antes.', wa='Preguntar por WhatsApp')
        if len(x['title']) > 70: x['title'] = x['title'].replace('Paseo a caballo', 'A caballo')
    x['links'] = [q for q in x['links'] if hay(q[0])]
    return x

def table(th, tr):
    return '<div class="art-tbl"><table><thead><tr>' + ''.join(f'<th scope="col">{e(q)}</th>' for q in th) + '</tr></thead><tbody>' + ''.join('<tr><th scope="row">' + e(r[0]) + '</th>' + ''.join(f'<td>{e(q)}</td>' for q in r[1:]) + '</tr>' for r in tr) + '</tbody></table></div>'

def page(l, slug, h, t, z):
    x = datos(l, slug, h, t, z); out = OUT[l].format(slug); url = D + out; fam = {k: OUT[k].format(slug) for k in OUT}; shell = {k: ZSH[k].format('bavaro') for k in ZSH}
    head, body = limpia(read(shell[l])).split('</head>', 1); pre, rest = body.split('<main', 1); post = rest.split('</main>', 1)[1]
    head = re.sub(r'<link rel="(?:canonical|alternate)"[^>]*>\s*|<meta property="og:(?:title|description|url)"[^>]*>\s*|<meta name="(?:description|twitter:title|twitter:description)"[^>]*>\s*', '', head)
    head = re.sub(r'<script type="application/ld\+json">.*?</script>\s*', '', head, flags=re.S)
    def swap(q):
        for k in ('es', 'en'): q = q.replace(shell[k], fam[k])
        return q
    foto = re.search(r'<meta property="og:image" content="([^"]*)"', read('horseback-riding.html')).group(1)
    head = re.sub(r'(<meta (?:property="og:image"|name="twitter:image") content=")[^"]*', lambda m: m.group(1) + foto, head)
    head, pre, post = swap(head), swap(pre), swap(post)
    alt = ''.join(f'<link rel="alternate" hreflang="{k}" href="{D}{f}">' for k, f in fam.items()) + f'<link rel="alternate" hreflang="x-default" href="{D}{fam["en"]}">'
    base = D + ('' if l == 'en' else 'es/')
    ld = [{'@context': 'https://schema.org', '@type': 'FAQPage', 'inLanguage': l, 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': r}} for q, r in x['faq']]},
          {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': x['home'], 'item': base}, {'@type': 'ListItem', 'position': 2, 'name': x['crumb'], 'item': base + 'horseback-riding.html'}, {'@type': 'ListItem', 'position': 3, 'name': h, 'item': url}]}]
    head = re.sub(r'<title>.*?</title>', lambda m: f'<title>{e(x["title"])}</title><meta name="description" content="{e(x["desc"])}"><link rel="canonical" href="{url}">{alt}<meta property="og:title" content="{e(x["title"])}"><meta property="og:description" content="{e(x["desc"])}"><meta property="og:url" content="{url}">'
                  + ''.join('<script type="application/ld+json">' + json.dumps(q, ensure_ascii=False) + '</script>' for q in ld), head, count=1, flags=re.S)
    book = f'horseback-riding.html?hotel={quote(h)}#bk-side'; wa = 'https://wa.me/18299621705?text=' + quote(x['msg'])
    sec = lambda t, b: f'<h2>{e(t)}</h2>{b}'
    main = (f'<main id="main"><article class="art"><div class="wrap narrow"><nav class="art-crumb" aria-label="Breadcrumb"><a href="index.html">{x["home"]}</a><span aria-hidden="true">/</span><a href="horseback-riding.html">{x["crumb"]}</a><span aria-hidden="true">/</span><span>{e(h)}</span></nav>'
        f'<p class="kick">{e(x["kick"])}</p><h1>{e(x["h1"])}</h1><p class="intro big">{x["intro"]}</p><p class="top-cta"><a class="btn btn-sea btn-lg" href="{book}">{e(x["cta"])}</a></p><p class="fest" data-fest="24">{x["fest"]}</p>'
        + sec(x['t1'], table(x['th'], x['tr']) + f'<p>{e(x["n1"])}</p>') + sec(x['t2'], table(x['gh'], x['gr']) + f'<p>{e(x["n2"])}</p>') + sec(x['t3'], f'<p>{e(x["n3"])}</p>')
        + sec(x['fq'], '<div class="faq">' + ''.join(f'<details><summary>{e(q)}</summary><p>{e(r)}</p></details>' for q, r in x['faq']) + '</div>')
        + sec(x['more'], '<ul class="art-links">' + ''.join(f'<li><a href="{f}">{e(q)}</a></li>' for f, q in x['links']) + '</ul>') + f'<p class="art-upd">{e(x["upd"])}</p></div></article>'
        f'<section class="final"><div class="wrap final-in"><div><h2>{e(x["fh"])}</h2><p>{e(x["fp"])}</p></div><div class="final-b"><a class="btn btn-sea btn-lg hero-cta" href="{book}">{e(x["cta"])}</a><a class="btn btn-wa btn-lg" href="{wa}" target="_blank" rel="noopener"><span>{e(x["wa"])}</span></a></div></div></section></main>')
    return out, head + '</head>' + pre + main + post, x

LLH, LLE = '## Paseo a caballo por hotel / Horseback riding by hotel\n', '<!-- fin caballo por hotel -->\n'

def want():
    w, P, enl, ll, slugs = {}, {}, {}, '', []
    for z in ZONAS:
        dz = {l: rows(l, z) for l in OUT}
        if {s: v[1] for s, v in dz['en'].items()} != {s: v[1] for s, v in dz['es'].items()}: sys.exit(f'MAL: horas distintas EN/ES en {z}')
        for s in dz['en']:
            slugs.append(s)
            for l in OUT:
                h, t = dz[l][s]; o, q, x = page(l, s, h, t, z); w[o] = q; P[o] = x; enl.setdefault((l, z), []).append((o.split('/')[-1], h))
                ll += f'- {x["faq"][0][0]} {x["faq"][0][1]} {x["faq"][1][1]} {D}{o}\n' if l == 'en' else f'- {x["faq"][0][0]} Playa Macao: {", ".join(t)}. $75 por adulto, $37.50 niños de 2 a 12, familia 2+2 $225. {D}{o}\n'
                f = ('' if l == 'en' else 'es/') + ZPAG[l].format(s); g = limpia(read(f))
                i = g.index('</article>') if '</article>' in g else g.index('</main>'); j = g.rfind('</div>', 0, i) if '</article>' in g else i
                w[f] = g[:j] + A + f'<p><a href="{o.split("/")[-1]}">{"Horseback riding from" if l == "en" else "Paseo a caballo desde"} {e(h)}</a></p>' + Z + g[j:]
    for (l, z), xs in enl.items():
        f = ZSH[l].format(z); s = limpia(read(f)); anc = '<h2>How pickup works</h2>' if l == 'en' else '<h2>Cómo es la recogida</h2>'
        if s.count(anc) != 1: sys.exit(f'MAL: {f} sin ancla')
        w[f] = s.replace(anc, A + f'<h2>{"Your hotel in detail" if l == "en" else "Tu hotel en detalle"}</h2><p>' + ' · '.join(f'<a href="{o}">{e(n)}</a>' for o, n in xs) + '</p>' + Z + anc)
    s = limpia(read(PRECIO_ES)); qa = json.dumps({'@type': 'Question', 'name': QK, 'acceptedAnswer': {'@type': 'Answer', 'text': RK}}, ensure_ascii=False)
    if QK not in s:
        s, n = re.subn(r'("mainEntity":\s*\[)', lambda m: m.group(1) + qa + ', ', s, count=1)
        if n != 1: sys.exit('MAL: precio ES sin FAQPage')
    anc = '<div class="faq">'
    if s.count(anc) != 1: sys.exit('MAL: precio ES sin preguntas')
    w[PRECIO_ES] = s.replace(anc, anc + A + f'<details><summary>{e(QK)}</summary><p>{e(RK)}</p></details>' + Z)
    s = read('llms.txt')
    if LLH in s: s = s[:s.index(LLH)] + s[s.index(LLE) + len(LLE):]
    n = '## Buggy y ATV por hotel / Dune buggy and ATV by hotel\n'  # justo antes: las secciones siguientes van pegadas entre sí
    if s.count(n) != 1: sys.exit('MAL: llms.txt sin ancla')
    s = s.replace(n, LLH + ll + LLE + n)
    # la sección general decía el precio del snorkel (65/32.50): el paseo a caballo cuesta 75/37.50 desde todas las zonas
    s = re.sub(r'(## Paseo a caballo\n)(?:- (?:Precio|Paseo a caballo al atardecer con niños):.*\n)+', lambda m: m.group(1) + '- Precio: 75 USD por adulto (13 años o más), 37.50 USD por niño de 2 a 12 años, gratis menores de 2, desde todos los hoteles.\n'
               + f'- Paseo a caballo al atardecer con niños: {RK.replace("Sí. Los", "sí; los", 1)} {D}{PRECIO_ES}\n', s, count=1)
    w['llms.txt'] = s
    m = read('sitemap.xml')
    for h in slugs:
        fam = {k: OUT[k].format(h) for k in OUT}
        for f in fam.values():
            if f'<loc>{D}{f}</loc>' not in m:
                alt = ''.join(f'<xhtml:link rel="alternate" hreflang="{k}" href="{D}{g}"/>' for k, g in fam.items()) + f'<xhtml:link rel="alternate" hreflang="x-default" href="{D}{fam["en"]}"/>'
                m = m.replace('</urlset>', f'<url><loc>{D}{f}</loc><lastmod>2026-12-25</lastmod>{alt}</url>\n</urlset>')
    w['sitemap.xml'] = m
    for n in ('tools/indexables-lock.txt', 'tools/sitemap-lock.txt'):
        s = read(n); have = set(s.split('\n')); add = [f for f in P if f not in have]
        w[n] = s.rstrip('\n') + '\n' + '\n'.join(add) + '\n' if add else s
    return w, P

def main(check):
    bad = []; w, P = want(); body = lambda q: q.split('<main', 1)[-1].split('</main>')[0]
    for f, s in w.items():
        p = R / f; cur = p.read_text(encoding='utf-8') if p.exists() else ''
        if check and f not in P and f.endswith('.html'): ok = A in cur
        elif check and f in P: ok = bool(cur) and body(cur) == body(s) and 'noindex' not in cur.split('</head>')[0]
        else: ok = cur == s
        if not ok:
            if check: bad.append(f)
            else: p.write_text(s, encoding='utf-8')
    for f, x in P.items():
        if len(x['title']) > 70 or len(x['desc']) > 170: bad.append(f'{f}: título o descripción larga {len(x["title"])}/{len(x["desc"])}')
        if re.search(r'\btips?\b|propina|sells? out|se llena', re.sub(r'<[^>]+>', '', body(w[f])), re.I): bad.append(f + ': texto prohibido')
    if len(P) < 88: bad.append(f'solo {len(P)} páginas')
    if bad: print('MAL:', bad); sys.exit(1)
    print(f'OK caballo por hotel exacto: {len(P)} páginas')
main('--check' in sys.argv)
