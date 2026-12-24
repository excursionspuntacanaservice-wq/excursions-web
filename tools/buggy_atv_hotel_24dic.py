#!/usr/bin/env python3
"""24-dic: buggy y ATV por hotel exacto (EN + ES), con la hora real de los tres turnos.

Dato: en las 20 preguntas diarias a ChatGPT el buggy sale 0; las páginas de hotel son las que traen clics en Google (puesto 7–14) y no había ninguna de buggy por hotel.
Horas: SOLO de tools/recogidas_buggy_24dic.py (tabla vigente); sin hora, falla. Precios: PRECIOS-Y-REGLAS.md.
Medir 21-ene: impresiones y clics en Search Console (base 0); 7-ene: citas de buggy en ChatGPT (base 0 de 20).
Uso: python3 tools/buggy_atv_hotel_24dic.py [--check]"""
import html, importlib.util, json, pathlib, re, sys
from urllib.parse import quote
R = pathlib.Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location('rb', R / 'tools/recogidas_buggy_24dic.py'); rb = importlib.util.module_from_spec(spec); spec.loader.exec_module(rb)
spec = importlib.util.spec_from_file_location('fe', R / 'tools/festivos_catalina_sd_vip_24dic.py'); fe = importlib.util.module_from_spec(spec); spec.loader.exec_module(fe)
FT, FN = fe.T, fe.N  # frase "no sale 25-dic ni 1-ene"
D = 'https://excursionspuntacana.net/'
HOTELS = ['riu-republica', 'riu-palace-bavaro', 'riu-palace-punta-cana', 'riu-palace-macao', 'riu-bambu', 'barcelo-bavaro-palace', 'barcelo-bavaro-beach', 'lopesan-costa-bavaro',
          'majestic-colonial', 'majestic-elegance', 'majestic-mirage', 'royalton-bavaro', 'royalton-punta-cana', 'royalton-splash-punta-cana', 'occidental-caribe', 'occidental-punta-cana',
          'iberostar-selection-bavaro', 'iberostar-dominicana', 'dreams-royal-beach', 'secrets-royal-beach', 'melia-caribe-beach', 'impressive-punta-cana', 'catalonia-bavaro', 'serenade-punta-cana',
          'hard-rock-punta-cana', 'dreams-macao', 'excellence-punta-cana', 'live-aqua-punta-cana', 'hyatt-ziva-cap-cana', 'secrets-cap-cana']
OUT = {'en': 'dune-buggy-atv-from-{}.html', 'es': 'es/buggy-atv-desde-{}.html'}
ZPAG = {'en': 'tours-from-{}.html', 'es': 'excursiones-desde-{}.html'}
A, Z = '<!--bx24-->', '<!--/bx24-->'
e = lambda x: html.escape(x, quote=True)
read = lambda f: (R / f).read_text(encoding='utf-8')
limpia = lambda s: re.sub(re.escape(A) + '.*?' + re.escape(Z), '', s, flags=re.S)
PUNTO = {'en': {'': 'the hotel lobby', 'M': "the hotel's excursion meeting point", 'C': 'the casino entrance', 'G': 'the group lobby', 'P': 'the main door', 'F': 'the front of the building'},
         'es': {'': 'el lobby del hotel', 'M': 'el meeting point de excursiones del hotel', 'C': 'la entrada del casino', 'G': 'el lobby de grupos', 'P': 'la puerta principal', 'F': 'el frente del edificio'}}

def nombres(l):
    d = {}
    for f in sorted(R.glob('dune-buggy-from-*-hotels.html' if l == 'en' else 'es/buggy-desde-hoteles-de-*.html')):
        for s, n in re.findall(r'<tr><td><a href="' + ZPAG[l].replace('{}', '([a-z0-9-]+)') + r'">([^<]+)</a>', f.read_text(encoding='utf-8')):
            d[s] = (html.unescape(n), str(f.relative_to(R)))
    return d

def datos(slug, l, nom):
    en = l == 'en'; h, zona = nom[slug]; r = rb.busca(slug)
    if not r: sys.exit(f'MAL: {slug} sin hora en la tabla')
    t = [rb.fmt(rb.mas(r[1], d), 'en') for d in (0, 3, 6)]; pt = PUNTO[l][r[2]]; a, b, c = t
    art = lambda x: ('la ' if x.startswith('1:') else 'las ') + x
    x = dict(h=h, zona=zona, t=t)
    if en:
        x.update(title=f'Dune buggy and ATV from {h}: {a} pickup, $80', desc=f'Dune buggy or ATV in Macao with pickup at {h}: {a}, {b} or {c}. $80 single, $90 double per vehicle. Free cancellation 24 h.',
            h1=f'Dune buggy and ATV from {h}: pickup time and price', kick='Dune buggy and ATV · hotel pickup',
            intro=f'We pick you up at <b>{e(h)}</b> at <b>{a}</b> for the 9:00 AM tour, at <b>{b}</b> for the 12:00 PM tour or at <b>{c}</b> for the 3:00 PM tour. A buggy or an ATV costs <b>$80 for one person</b> or <b>$90 for two</b>, the price is per vehicle. A family of 4 pays <b>$180 in total</b> in the family buggy. Free cancellation up to 24 hours before.',
            t1=f'Pickup at {h}', th=('Tour', 'Pickup', 'Meet at'), tr=[(f'{q} tour', p, pt) for q, p in zip(('9:00 AM', '12:00 PM', '3:00 PM'), t)],
            n1='We confirm your time and pickup point on WhatsApp the day before. The transport waits 10 minutes, so be there 10 minutes early.',
            t2='What you pay', gh=('Vehicle', 'Total'), gr=[('Buggy or ATV, 1 person', '$80'), ('Buggy or ATV, 2 people', '$90'), ('Family buggy, 3 people', '$135'), ('Family buggy, 4 people', '$180'), ('VIP buggy (Honda), 1 / 2 / 3 / 4 people', '$125 / $135 / $170 / $190')],
            n2='Final price in US dollars, by card on Stripe. Hotel pickup is included and there is nothing to pay at pickup.',
            t3='What you do', n3='About 4 hours. You drive on private mud trails in Macao, stop at Domitai Park to taste Dominican coffee, cacao and mamajuana, and swim in the Cueva Chiquita cave. You will get muddy: bring clothes that can get dirty, closed shoes, a swimsuit and a towel.',
            t4='Buggy or ATV?', n4='Both do the same route at the same times. The buggy drives like a small car with a steering wheel, and kids can ride with their family. The ATV is a quad bike: you must be 18 or older to drive it.',
            faq=[(f'What time is buggy and ATV pickup at {h}?', f'{a} for the 9:00 AM tour, {b} for the 12:00 PM tour and {c} for the 3:00 PM tour, at {pt}. We confirm it on WhatsApp the day before.'),
                 (f'How much is a dune buggy from {h}?', '$80 for one person and $90 for two, per vehicle. The family buggy is $135 for 3 people and $180 for 4. Hotel pickup is included.'),
                 ('Can kids go?', 'Yes, in the buggy with their family. To drive an ATV you must be 18 or older.'),
                 ('Can I book for tomorrow?', 'Yes. Book online until 10:00 PM Punta Cana time the day before. Your ticket arrives by email right after paying.'),
                 ('Can I cancel?', 'Yes, free cancellation up to 24 hours before, with a full refund.')],
            links=[('buggy-atv-punta-cana-dates.html', 'Every date the buggy and ATV run'), (zona.split('/')[-1], 'Buggy pickup time at nearby hotels'), (f'saona-island-from-{slug}.html', f'Saona Island from {h}'), (f'tours-from-{slug}.html', f'All tours from {h}')],
            cta='Book a buggy · $80', cta2='Book an ATV · $80', msg=f'Hi! I want the buggy or ATV from {h}. Date and people: ', home='Home', fq='Frequently asked questions', more='More information', upd='Times and prices checked on December 24, 2026.',
            fh='Ready to go?', fp='Pick your date and time and pay by card. Free cancellation up to 24 hours before.', wa='Ask on WhatsApp')
    else:
        x.update(title=f'Buggy y ATV desde {h}: recogida {a}, $80', desc=f'Buggy o ATV en Macao con recogida en {h}: {a}, {b} o {c}. $80 individual, $90 doble por vehículo. Cancelas gratis 24 h antes.',
            h1=f'Buggy y ATV desde {h}: hora de recogida y precio', kick='Buggy y ATV · recogida en el hotel',
            intro=f'Te recogemos en <b>{e(h)}</b> a las <b>{a}</b> para el tour de las 9:00 AM, a las <b>{b}</b> para el de las 12:00 PM o a {art(c).replace(c, "<b>" + c + "</b>")} para el de las 3:00 PM. Un buggy o un ATV cuesta <b>$80 para una persona</b> o <b>$90 para dos</b>; el precio es por vehículo. Una familia de 4 paga <b>$180 en total</b> en el buggy familiar. Cancelas gratis hasta 24 horas antes.',
            t1=f'Recogida en {h}', th=('Tour', 'Recogida', 'Punto'), tr=[(f'Tour de {q}', p, pt) for q, p in zip(('9:00 AM', '12:00 PM', '3:00 PM'), t)],
            n1='La hora y el punto se confirman por WhatsApp el día antes. El transporte espera 10 minutos: llega 10 minutos antes.',
            t2='Cuánto pagas', gh=('Vehículo', 'Total'), gr=[('Buggy o ATV, 1 persona', '$80'), ('Buggy o ATV, 2 personas', '$90'), ('Buggy familiar, 3 personas', '$135'), ('Buggy familiar, 4 personas', '$180'), ('Buggy VIP (Honda), 1 / 2 / 3 / 4 personas', '$125 / $135 / $170 / $190')],
            n2='Precio final en dólares, con tarjeta en Stripe. La recogida en el hotel está incluida y no pagas nada en la recogida.',
            t3='Qué haces', n3='Unas 4 horas. Manejas por senderos de lodo privados en Macao, paras en Domitai Park a probar café, cacao y mamajuana, y te bañas en la Cueva Chiquita. Te vas a enlodar: lleva ropa que se pueda ensuciar, zapatos cerrados, traje de baño y toalla.',
            t4='¿Buggy o ATV?', n4='Los dos hacen la misma ruta a las mismas horas. El buggy se maneja con volante, como un carro pequeño, y los niños van con su familia. El ATV es una cuatrimoto: para manejarlo hay que tener 18 años o más.',
            faq=[(f'¿A qué hora recogen en {h} para el buggy y el ATV?', f'A las {a} para el tour de las 9:00 AM, a las {b} para el de las 12:00 PM y a {art(c)} para el de las 3:00 PM, en {pt}. Se confirma por WhatsApp el día antes.'),
                 (f'¿Cuánto cuesta el buggy desde {h}?', '$80 para una persona y $90 para dos, por vehículo. El buggy familiar cuesta $135 para 3 personas y $180 para 4. La recogida en el hotel está incluida.'),
                 ('¿Pueden ir niños?', 'Sí, en el buggy con su familia. Para manejar un ATV hay que tener 18 años o más.'),
                 ('¿Puedo reservar para mañana?', 'Sí. Reservas en línea hasta las 10:00 PM, hora de Punta Cana, del día antes. El ticket llega por correo apenas pagas.'),
                 ('¿Puedo cancelar?', 'Sí, cancelación gratis hasta 24 horas antes, con reembolso completo.')],
            links=[('buggy-atv-punta-cana-fechas.html', 'Todas las fechas en que salen buggy y ATV'), (zona.split('/')[-1], 'Hora de recogida del buggy en hoteles cercanos'), (f'isla-saona-desde-{slug}.html', f'Isla Saona desde {h}'), (f'excursiones-desde-{slug}.html', f'Todas las excursiones desde {h}')],
            cta='Reservar buggy · $80', cta2='Reservar ATV · $80', msg=f'¡Hola! Quiero el buggy o ATV desde {h}. Fecha y personas: ', home='Inicio', fq='Preguntas frecuentes', more='Más información', upd='Horas y precios revisados el 24 de diciembre de 2026.',
            fh='¿Listo para salir?', fp='Elige fecha y hora y paga con tarjeta. Cancelas gratis hasta 24 horas antes.', wa='Preguntar por WhatsApp')
    if len(x['title']) > 70: x['title'] = x['title'].replace('Dune buggy and ATV', 'Buggy and ATV')
    x['links'] = [q for q in x['links'] if (R / ('' if en else 'es') / q[0]).exists()]
    return x

def table(th, tr):
    return '<div class="art-tbl"><table><thead><tr>' + ''.join(f'<th scope="col">{e(q)}</th>' for q in th) + '</tr></thead><tbody>' + ''.join('<tr><th scope="row">' + e(r[0]) + '</th>' + ''.join(f'<td>{e(q)}</td>' for q in r[1:]) + '</tr>' for r in tr) + '</tbody></table></div>'

def page(slug, l, nom):
    x = datos(slug, l, nom); h, en = x['h'], l == 'en'; out = OUT[l].format(slug); url = D + out; fam = {k: OUT[k].format(slug) for k in OUT}
    shell = {'en': 'dune-buggy-from-bavaro-hotels.html', 'es': 'es/buggy-desde-hoteles-de-bavaro.html'}
    head, body = limpia(read(shell[l])).split('</head>', 1); pre, rest = body.split('<main', 1); post = rest.split('</main>', 1)[1]
    head = re.sub(r'<link rel="(?:canonical|alternate)"[^>]*>\s*|<meta property="og:(?:title|description|url)"[^>]*>\s*|<meta name="(?:description|twitter:title|twitter:description)"[^>]*>\s*', '', head)
    head = re.sub(r'<script type="application/ld\+json">.*?</script>\s*', '', head, flags=re.S)
    def swap(q):
        for k in ('es', 'en'): q = q.replace(shell[k], fam[k])
        return q
    foto = re.search(r'<meta property="og:image" content="([^"]*)"', read('buggy.html')).group(1)
    head = re.sub(r'(<meta (?:property="og:image"|name="twitter:image") content=")[^"]*', lambda m: m.group(1) + foto, head)
    head, pre, post = swap(head), swap(pre), swap(post)
    alt = ''.join(f'<link rel="alternate" hreflang="{k}" href="{D}{f}">' for k, f in fam.items()) + f'<link rel="alternate" hreflang="x-default" href="{D}{fam["en"]}">'
    base = D + ('' if en else 'es/')
    ld = [{'@context': 'https://schema.org', '@type': 'FAQPage', 'inLanguage': l, 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': r}} for q, r in x['faq']]},
          {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': x['home'], 'item': base}, {'@type': 'ListItem', 'position': 2, 'name': 'Buggy', 'item': base + 'buggy.html'}, {'@type': 'ListItem', 'position': 3, 'name': h, 'item': url}]}]
    head = re.sub(r'<title>.*?</title>', lambda m: f'<title>{e(x["title"])}</title><meta name="description" content="{e(x["desc"])}"><link rel="canonical" href="{url}">{alt}<meta property="og:title" content="{e(x["title"])}"><meta property="og:description" content="{e(x["desc"])}"><meta property="og:url" content="{url}">'
                  + ''.join('<script type="application/ld+json">' + json.dumps(q, ensure_ascii=False) + '</script>' for q in ld), head, count=1, flags=re.S)
    bk = lambda t: f'{t}.html?hotel={quote(h)}#bk-side'; wa = 'https://wa.me/18299621705?text=' + quote(x['msg'])
    sec = lambda t, b: f'<h2>{e(t)}</h2>{b}'
    main = (f'<main id="main"><article class="art"><div class="wrap narrow"><nav class="art-crumb" aria-label="Breadcrumb"><a href="index.html">{x["home"]}</a><span aria-hidden="true">/</span><a href="buggy.html">Buggy</a><span aria-hidden="true">/</span><span>{e(h)}</span></nav>'
        f'<p class="kick">{e(x["kick"])}</p><h1>{e(x["h1"])}</h1><p class="intro big">{x["intro"]}</p><p class="top-cta"><a class="btn btn-sea btn-lg" href="{bk("buggy")}">{e(x["cta"])}</a></p>'
        f'<p class="fest" data-fest="24">{FT[l].format(FN[l][3])}</p>'
        + sec(x['t1'], table(x['th'], x['tr']) + f'<p>{e(x["n1"])}</p>') + sec(x['t2'], table(x['gh'], x['gr']) + f'<p>{e(x["n2"])}</p>') + sec(x['t3'], f'<p>{e(x["n3"])}</p>')
        + sec(x['t4'], f'<p>{e(x["n4"])} <a href="{bk("atv")}">{e(x["cta2"])}</a></p>')
        + sec(x['fq'], '<div class="faq">' + ''.join(f'<details><summary>{e(q)}</summary><p>{e(r)}</p></details>' for q, r in x['faq']) + '</div>')
        + sec(x['more'], '<ul class="art-links">' + ''.join(f'<li><a href="{f}">{e(q)}</a></li>' for f, q in x['links']) + '</ul>') + f'<p class="art-upd">{e(x["upd"])}</p></div></article>'
        f'<section class="final"><div class="wrap final-in"><div><h2>{e(x["fh"])}</h2><p>{e(x["fp"])}</p></div><div class="final-b"><a class="btn btn-sea btn-lg hero-cta" href="{bk("buggy")}">{e(x["cta"])}</a><a class="btn btn-wa btn-lg" href="{wa}" target="_blank" rel="noopener"><span>{e(x["wa"])}</span></a></div></div></section></main>')
    return out, head + '</head>' + pre + main + post, x

LLH, LLE = '## Buggy y ATV por hotel / Dune buggy and ATV by hotel\n', '<!-- fin buggy y atv por hotel -->\n'

def want():
    w, P, enl, ll = {}, {}, {}, ''
    for l in ('en', 'es'):
        nom = nombres(l)
        for s in HOTELS:
            o, h, x = page(s, l, nom); w[o] = h; P[o] = x; enl.setdefault((l, x['zona']), []).append((o.split('/')[-1], x['h']))
            if l == 'en': ll += f'- {x["faq"][0][0]} {x["faq"][0][1]} {x["faq"][1][1]} {D}{o}\n'
            f = ('' if l == 'en' else 'es/') + ZPAG[l].format(s); q = limpia(read(f))
            i = q.index('</article>') if '</article>' in q else q.index('</main>'); j = q.rfind('</div>', 0, i) if '</article>' in q else i
            w[f] = q[:j] + A + f'<p><a href="{o.split("/")[-1]}">{"Dune buggy and ATV from" if l == "en" else "Buggy y ATV desde"} {e(x["h"])}</a></p>' + Z + q[j:]
    for (l, f), xs in enl.items():
        s = limpia(read(f)); anc = '<h2>How pickup works</h2>' if l == 'en' else '<h2>Cómo es la recogida</h2>'
        if s.count(anc) != 1: sys.exit(f'MAL: {f} sin ancla')
        w[f] = s.replace(anc, A + f'<h2>{"Your hotel in detail" if l == "en" else "Tu hotel en detalle"}</h2><p>' + ' · '.join(f'<a href="{o}">{e(n)}</a>' for o, n in xs) + '</p>' + Z + anc)
    s = read('llms.txt')
    if LLH in s: s = s[:s.index(LLH)] + s[s.index(LLE) + len(LLE):]
    n = '## Snorkel e Isla Catalina por hotel / Snorkeling and Catalina Island by hotel'
    if s.count(n) != 1: sys.exit('MAL: llms.txt sin ancla')
    i = s.index('## Fechas de cada tour / Tour dates')  # antes de las fechas: esa sección va pegada a la de snorkel
    w['llms.txt'] = s[:i] + LLH + ll + LLE + s[i:]
    m = read('sitemap.xml')
    for h in HOTELS:
        fam = {k: OUT[k].format(h) for k in ('en', 'es')}
        for f in fam.values():
            if f'<loc>{D}{f}</loc>' not in m:
                alt = ''.join(f'<xhtml:link rel="alternate" hreflang="{k}" href="{D}{g}"/>' for k, g in fam.items()) + f'<xhtml:link rel="alternate" hreflang="x-default" href="{D}{fam["en"]}"/>'
                m = m.replace('</urlset>', f'<url><loc>{D}{f}</loc><lastmod>2026-12-24</lastmod>{alt}</url>\n</urlset>')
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
        elif f in P: ok = bool(cur) and body(cur) == body(s) and 'noindex' not in cur.split('</head>')[0]
        else: ok = cur == s
        if not ok:
            if check: bad.append(f)
            else: p.write_text(s, encoding='utf-8')
    for f, x in P.items():
        if len(x['title']) > 70 or len(x['desc']) > 170: bad.append(f'{f}: título o descripción larga {len(x["title"])}/{len(x["desc"])}')
        if re.search(r'\btips?\b|propina|sells? out|se llena', re.sub(r'<[^>]+>', '', body(w[f])), re.I): bad.append(f + ': texto prohibido')
    if bad: print('MAL:', bad); sys.exit(1)
    print(f'OK buggy y ATV por hotel exacto: {len(P)} páginas')
main('--check' in sys.argv)
