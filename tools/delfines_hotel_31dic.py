#!/usr/bin/env python3
"""31-dic: nado con delfines por hotel exacto (EN + ES), con la hora de recogida de cada salida.

Dato: los delfines son lo que más cobra desde el 27-dic y solo tenían 4 páginas; las páginas por hotel son las que traen clics y citas.
Horas: SOLO de PK.dlf (app.js, la misma tabla del formulario) y solo hoteles con su nombre en ella; los demás no tienen página.
No toca las páginas de delfines que ya existen (títulos congelados hasta el 4-ene). Medir 21-ene: impresiones y clics en Search Console (base 0); 7-ene: citas.
Uso: python3 tools/delfines_hotel_31dic.py [--check]"""
import html, json, pathlib, re, sys
from urllib.parse import quote
R = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(R / 'tools'))
from todos_los_tours_29dic import horas, RANGO
D = 'https://excursionspuntacana.net/'
OUT = {'en': 'swim-with-dolphins-from-{}.html', 'es': 'es/nado-con-delfines-desde-{}.html'}
ZPAG = {'en': 'tours-from-{}.html', 'es': 'es/excursiones-desde-{}.html'}
SAONA = {'en': 'saona-island-from-{}.html', 'es': 'isla-saona-desde-{}.html'}
SHELL = {'en': 'dune-buggy-from-bavaro-hotels.html', 'es': 'es/buggy-desde-hoteles-de-bavaro.html'}
A, Z = '<!--dl31-->', '<!--/dl31-->'
LLH, LLE = '## Nado con delfines por hotel / Swim with dolphins by hotel\n', '<!-- fin delfines por hotel -->\n'
e = lambda x: html.escape(x, quote=True)
read = lambda f: (R / f).read_text(encoding='utf-8')
limpia = lambda s: re.sub(re.escape(A) + '.*?' + re.escape(Z), '', s, flags=re.S)
hora = lambda t: t + (' PM' if t.startswith(('12:', '1:')) else ' AM')

def hoteles():
    r = []
    for f in sorted(R.glob('tours-from-*.html')):
        g = f.name[11:-5]
        if '<td><a href="party-boat.html">' in f.read_text(encoding='utf-8') and g not in RANGO and horas(g) and (R / ZPAG['es'].format(g)).exists(): r.append(g)
    return r

def nombre(g, l):
    c = re.search(r'art-crumb.*?</nav>', read(ZPAG[l].format(g)), re.S).group(0)
    return html.unescape(re.findall(r'<span>([^<]+)</span>', c)[-1]).strip()

def datos(g, l):
    en = l == 'en'; h = nombre(g, l); t = [hora(x[0]) if x else None for x in horas(g)]
    n = ('Early', 'Mid-morning', 'Midday') if en else ('Temprano', 'Media mañana', 'Mediodía')
    sal = [(n[i], x) for i, x in enumerate(t) if x]; tt = [x for _, x in sal]; uno = len(tt) == 1; a = tt[0]
    j = lambda b0, b1: b0 + tt[0] + b1 if uno else ', '.join(b0 + x + b1 for x in tt[:-1]) + (' or ' if en else ' o ') + b0 + tt[-1] + b1
    es = lambda b0='', b1='': re.sub(r'(^|, | o )(<b>)?(?=(\d+):)', lambda m: m.group(1) + ('a la ' if m.group(3) == '1' else 'a las ') + (m.group(2) or ''), j(b0, b1))
    sax = SAONA[l].format(g)
    if en:
        x = dict(title=f'Swim with dolphins from {h}: pickup {a}, $120', corto='Dolphins from',
            desc=f'Swim with dolphins with pickup at {h}: {j("", "")}. $120 per person, 50 minutes with one dolphin. Free cancellation 24 h.',
            h1=f'Swim with dolphins from {h}: pickup time and price', kick='Swim with dolphins · hotel pickup',
            intro=f'We pick you up at <b>{e(h)}</b> at {j("<b>", "</b>")}, any day of the week. It costs <b>$120 per person</b> with hotel pickup and return: you book Funtastic and get the <b>Explorer program</b> (normally $155), 50 minutes in the water with one dolphin. Swimming is optional. Free cancellation up to 24 hours before.',
            t1=f'Pickup at {h}', th=('Departure', 'Pickup'), n1=('From this hotel there is one departure a day, mid-morning. ' if uno else 'There are three departures a day. ') + 'After you pay we confirm your exact time and pickup point. If the park has no space that day, you choose another date or get a full refund.',
            t2='What you pay', gh=('Group', 'Total'), gr=[('1 person', '$120'), ('2 people', '$240'), ('2 adults + 1 child 1 m or taller', '$360'), ('2 adults + 2 children 1 m or taller', '$480')],
            n2='Final price in US dollars, by card on Stripe. Hotel pickup is included and there is nothing to pay at pickup. Photos and videos are not included.',
            t3='Can kids go?', n3='Yes, from 1 m (3 ft 3 in) tall, with an adult in the water. With a child under 1 m the family does the basic Funtastic instead: you greet and kiss the dolphin, but it is not a swim. It is $120 per person 1 m or taller and the child under 1 m goes free. Message us before booking so we set it up right.',
            t4='What to bring', n4='Swimsuit and towel. If you cannot swim or do not want to, you decide on the spot and get the same experience.',
            faq=[(f'What time is the dolphin pickup at {h}?', f'{j("", "")}. We confirm the exact time and pickup point after you pay.'),
                 (f'How much is it to swim with dolphins from {h}?', '$120 per person with hotel pickup. It includes the Explorer program (normally $155): 50 minutes with one dolphin, swimming optional.'),
                 ('Can I book for tomorrow?', 'Yes. Book online until 10:00 PM Punta Cana time the day before. Your ticket arrives by email right after paying.'),
                 ('Can I cancel?', 'Yes, free cancellation up to 24 hours before, with a full refund.')],
            links=[('dolphin-explorer.html', 'Swim with dolphins: photos and every pickup time'), ('swim-with-dolphins-punta-cana-price.html', 'Dolphin programs and prices'), (sax, f'Saona Island from {h}'), (f'tours-from-{g}.html', f'All tours from {h}')],
            cta='Book dolphins · $120', msg=f'Hi! I want to swim with dolphins from {h}. Date and people: ', home='Home', sec='Dolphins', fq='Frequently asked questions', more='More information', upd='Times and prices checked on December 31, 2026.',
            fh='Ready to meet the dolphins?', fp='Pick your date and pay by card. Free cancellation up to 24 hours before.', wa='Ask on WhatsApp')
    else:
        x = dict(title=f'Nado con delfines desde {h}: recogida {a}, $120', corto='Delfines desde',
            desc=f'Nado con delfines con recogida en {h}: {j("", "")}. $120 por persona, 50 minutos con un delfín. Cancelas gratis 24 h antes.',
            h1=f'Nado con delfines desde {h}: hora de recogida y precio', kick='Nado con delfines · recogida en el hotel',
            intro=f'Te recogemos en <b>{e(h)}</b> {es("<b>", "</b>")}, cualquier día de la semana. Cuesta <b>$120 por persona</b> con recogida y regreso al hotel: reservas el Funtastic y recibes el <b>programa Explorer</b> (normalmente $155), 50 minutos en el agua con un delfín. Nadar es opcional. Cancelas gratis hasta 24 horas antes.',
            t1=f'Recogida en {h}', th=('Salida', 'Recogida'), n1=('Desde este hotel hay una salida al día, a media mañana. ' if uno else 'Hay tres salidas al día. ') + 'Después del pago te confirmamos la hora exacta y el punto de recogida. Si el parque no tiene lugar ese día, eliges otra fecha o te devolvemos todo.',
            t2='Cuánto pagas', gh=('Grupo', 'Total'), gr=[('1 persona', '$120'), ('2 personas', '$240'), ('2 adultos + 1 niño de 1 m o más', '$360'), ('2 adultos + 2 niños de 1 m o más', '$480')],
            n2='Precio final en dólares, con tarjeta en Stripe. La recogida en el hotel está incluida y no pagas nada en la recogida. Las fotos y los videos no están incluidos.',
            t3='¿Pueden ir niños?', n3='Sí, desde 1 m de estatura y con un adulto en el agua. Con un niño de menos de 1 m la familia hace el Funtastic básico: saludan y besan al delfín, pero no es nado. Cuesta $120 por persona de 1 m o más y el niño de menos de 1 m va gratis. Escríbenos antes de reservar para dejarlo bien armado.',
            t4='Qué llevar', n4='Traje de baño y toalla. Si no sabes nadar o no quieres, lo decides en el momento y recibes el mismo trato.',
            faq=[(f'¿A qué hora recogen en {h} para los delfines?', f'{es()[0].upper() + es()[1:]}. La hora exacta y el punto se confirman después del pago.'),
                 (f'¿Cuánto cuesta nadar con delfines desde {h}?', '$120 por persona con recogida en el hotel. Incluye el programa Explorer (normalmente $155): 50 minutos con un delfín, nadar opcional.'),
                 ('¿Puedo reservar para mañana?', 'Sí. Reservas en línea hasta las 10:00 PM, hora de Punta Cana, del día antes. El ticket llega por correo apenas pagas.'),
                 ('¿Puedo cancelar?', 'Sí, cancelación gratis hasta 24 horas antes, con reembolso completo.')],
            links=[('dolphin-explorer.html', 'Nado con delfines: fotos y hora de recogida de cada hotel'), ('nado-con-delfines-punta-cana-precio.html', 'Programas con delfines y precios'), (sax, f'Isla Saona desde {h}'), (f'excursiones-desde-{g}.html', f'Todas las excursiones desde {h}')],
            cta='Reservar delfines · $120', msg=f'¡Hola! Quiero nadar con delfines desde {h}. Fecha y personas: ', home='Inicio', sec='Delfines', fq='Preguntas frecuentes', more='Más información', upd='Horas y precios revisados el 31 de diciembre de 2026.',
            fh='¿Listo para conocer a los delfines?', fp='Elige tu fecha y paga con tarjeta. Cancelas gratis hasta 24 horas antes.', wa='Preguntar por WhatsApp')
    if len(x['title']) > 70: x['title'] = x['corto'] + x['title'].split(' from' if en else ' desde', 1)[1]
    x['links'] = [q for q in x['links'] if (R / ('' if en else 'es') / q[0]).exists()]
    return dict(x, h=h, tr=sal)

def table(th, tr):
    return '<div class="art-tbl"><table><thead><tr>' + ''.join(f'<th scope="col">{e(q)}</th>' for q in th) + '</tr></thead><tbody>' + ''.join('<tr><th scope="row">' + e(r[0]) + '</th>' + ''.join(f'<td>{e(q)}</td>' for q in r[1:]) + '</tr>' for r in tr) + '</tbody></table></div>'

def page(g, l):
    x = datos(g, l); h, en = x['h'], l == 'en'; fam = {k: OUT[k].format(g) for k in OUT}; out = fam[l]; url = D + out; base = D + ('' if en else 'es/')
    head, body = read(SHELL[l]).split('</head>', 1); pre, rest = body.split('<main', 1); post = rest.split('</main>', 1)[1]
    head = re.sub(r'<link rel="(?:canonical|alternate)"[^>]*>\s*|<meta property="og:(?:title|description|url)"[^>]*>\s*|<meta name="(?:description|twitter:title|twitter:description)"[^>]*>\s*', '', head)
    head = re.sub(r'<script type="application/ld\+json">.*?</script>\s*', '', head, flags=re.S)
    def swap(q):
        for k in ('es', 'en'): q = q.replace(SHELL[k], fam[k])
        return q
    foto = re.search(r'<meta property="og:image" content="([^"]*)"', read('dolphin-explorer.html')).group(1)
    head = re.sub(r'(<meta (?:property="og:image"|name="twitter:image") content=")[^"]*', lambda m: m.group(1) + foto, head)
    head, pre, post = swap(head), swap(pre), swap(post)
    alt = ''.join(f'<link rel="alternate" hreflang="{k}" href="{D}{f}">' for k, f in fam.items()) + f'<link rel="alternate" hreflang="x-default" href="{D}{fam["en"]}">'
    ld = [{'@context': 'https://schema.org', '@type': 'FAQPage', 'inLanguage': l, 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': r}} for q, r in x['faq']]},
          {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': u} for i, (n, u) in enumerate([(x['home'], base), (x['sec'], base + 'dolphin-explorer.html'), (h, url)])]}]
    head = re.sub(r'<title>.*?</title>', lambda m: f'<title>{e(x["title"])}</title><meta name="description" content="{e(x["desc"])}"><link rel="canonical" href="{url}">{alt}<meta property="og:title" content="{e(x["title"])}"><meta property="og:description" content="{e(x["desc"])}"><meta property="og:url" content="{url}">'
                  + ''.join('<script type="application/ld+json">' + json.dumps(q, ensure_ascii=False) + '</script>' for q in ld), head, count=1, flags=re.S)
    bk = f'dolphin-explorer.html?hotel={quote(h)}#bk-side'; wa = 'https://wa.me/18299621705?text=' + quote(x['msg'])
    sec = lambda t, b: f'<h2>{e(t)}</h2>{b}'; par = lambda t: f'<p>{e(t)}</p>'
    main = (f'<main id="main"><article class="art"><div class="wrap narrow"><nav class="art-crumb" aria-label="Breadcrumb"><a href="index.html">{x["home"]}</a><span aria-hidden="true">/</span><a href="dolphin-explorer.html">{x["sec"]}</a><span aria-hidden="true">/</span><span>{e(h)}</span></nav>'
        f'<p class="kick">{e(x["kick"])}</p><h1>{e(x["h1"])}</h1><p class="intro big">{x["intro"]}</p><p class="top-cta"><a class="btn btn-sea btn-lg" href="{bk}">{e(x["cta"])}</a></p>'
        + sec(x['t1'], table(x['th'], x['tr']) + par(x['n1'])) + sec(x['t2'], table(x['gh'], x['gr']) + par(x['n2'])) + sec(x['t3'], par(x['n3'])) + sec(x['t4'], par(x['n4']))
        + sec(x['fq'], '<div class="faq">' + ''.join(f'<details><summary>{e(q)}</summary><p>{e(r)}</p></details>' for q, r in x['faq']) + '</div>')
        + sec(x['more'], '<ul class="art-links">' + ''.join(f'<li><a href="{f}">{e(q)}</a></li>' for f, q in x['links']) + '</ul>') + f'<p class="art-upd">{e(x["upd"])}</p></div></article>'
        f'<section class="final"><div class="wrap final-in"><div><h2>{e(x["fh"])}</h2><p>{e(x["fp"])}</p></div><div class="final-b"><a class="btn btn-sea btn-lg hero-cta" href="{bk}">{e(x["cta"])}</a><a class="btn btn-wa btn-lg" href="{wa}" target="_blank" rel="noopener"><span>{e(x["wa"])}</span></a></div></div></section></main>')
    return out, head + '</head>' + pre + main + post, x

def want():
    w, P, ll, H = {}, {}, '', hoteles()
    for l in OUT:
        for g in H:
            o, s, x = page(g, l); w[o] = s; P[o] = x
            if l == 'en': ll += f'- {x["faq"][0][0]} {x["faq"][0][1]} {x["faq"][1][1]} {D}{o}\n'
            f = ZPAG[l].format(g); q = limpia(read(f)); i = q.index('</article>'); j = q.rindex('</div>', 0, i)
            w[f] = q[:j] + A + f'<p><a href="{o.split("/")[-1]}">{"Swim with dolphins from" if l == "en" else "Nado con delfines desde"} {e(x["h"])}</a></p>' + Z + q[j:]
    s = read('llms.txt')
    if LLH in s: s = s[:s.index(LLH)] + s[s.index(LLE) + len(LLE):]
    w['llms.txt'] = s.rstrip('\n') + '\n\n' + LLH + ll + LLE if LLH not in s else s
    m = read('sitemap.xml')
    for g in H:
        fam = {k: OUT[k].format(g) for k in OUT}
        for f in fam.values():
            if f'<loc>{D}{f}</loc>' not in m:
                alt = ''.join(f'<xhtml:link rel="alternate" hreflang="{k}" href="{D}{q}"/>' for k, q in fam.items()) + f'<xhtml:link rel="alternate" hreflang="x-default" href="{D}{fam["en"]}"/>'
                m = m.replace('</urlset>', f'<url><loc>{D}{f}</loc><lastmod>2026-12-31</lastmod>{alt}</url>\n</urlset>')
    w['sitemap.xml'] = m
    for n in ('tools/indexables-lock.txt', 'tools/sitemap-lock.txt'):
        s = read(n); have = set(s.split('\n')); add = [f for f in P if f not in have]
        w[n] = s.rstrip('\n') + '\n' + '\n'.join(add) + '\n' if add else s
    return w, P

def main(check):
    bad = []; w, P = want(); body = lambda q: ''.join(re.findall('<title>.*?</title>', q)[:1]) + q.split('<main', 1)[-1].split('</main>')[0]
    for f, s in w.items():
        p = R / f; cur = p.read_text(encoding='utf-8') if p.exists() else ''
        if check and f not in P and f.endswith('.html'): ok = A in cur
        elif f in P: ok = bool(cur) and body(cur) == body(s) and 'noindex' not in cur.split('</head>')[0]
        else: ok = cur == s
        if not ok:
            if check: bad.append(f)
            else: p.write_text(s, encoding='utf-8')
    if len(P) < 120: bad.append(f'solo {len(P)} páginas')
    for f, x in P.items():
        if len(x['title']) > 70 or len(x['desc']) > 175: bad.append(f'{f}: largo {len(x["title"])}/{len(x["desc"])}')
        if re.search(r'\btips?\b|propina|sells? out|se llena|\$30\b|\$199', re.sub(r'<[^>]+>', '', body(w[f])), re.I): bad.append(f + ': texto prohibido')
    if bad: print('MAL:', bad[:30]); sys.exit(1)
    print(f'OK delfines por hotel exacto: {len(P)} páginas')
if __name__ == '__main__': main('--check' in sys.argv)
