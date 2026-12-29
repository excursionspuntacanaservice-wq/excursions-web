#!/usr/bin/env python3
"""24-dic: una página de fechas por tour (EN + ES) con cada día escrito en el HTML.

Dato: el calendario lo pinta app.js y un robot no ve ninguna fecha; ChatGPT recomendó rivales más caros solo porque su fecha estaba escrita (23-dic).
Los días salen de la misma regla que el calendario (noSale de app.js, Samaná sin domingos, barco de 11:30 lun/mié/vie); lo compara tools/check_fechas_tours_24dic.js.
Lista larga (hasta HASTA) en vez de cambio diario: no gasta avisos a Bing y sigue siendo cierta; app.js esconde los días que ya pasaron.
Buggy/ATV: ni 25-dic ni 1-ene (Carlos 24-dic). Snorkel: sale el 1-ene; Samaná no (Carlos 25-dic).
Medir 7-ene: citas de ChatGPT en preguntas con fecha (base 0).
Renovar: subir HASTA y correr sin argumentos. Uso: python3 tools/fechas_tours_24dic.py [--check]"""
import datetime as dt, html, json, pathlib, re, sys
from urllib.parse import quote
R = pathlib.Path(__file__).resolve().parent.parent
D = 'https://excursionspuntacana.net/'
DESDE, HASTA = dt.date(2026, 12, 26), dt.date(2027, 2, 28)
A, Z = '<!--fx24-->', '<!--/fx24-->'
e = lambda x: html.escape(x, quote=True)
read = lambda f: (R / f).read_text(encoding='utf-8')
WD = {'en': 'Monday Tuesday Wednesday Thursday Friday Saturday Sunday'.split(), 'es': 'lunes martes miércoles jueves viernes sábado domingo'.split()}
MM = {'en': 'January February March April May June July August September October November December'.split(),
      'es': 'enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre'.split()}

# slug: archivos, nombre, precio, salidas del día (en, es), cierre de la reserva y qué días no sale
CORTE = {'en': 'until 10:00 PM the night before', 'es': 'hasta las 10:00 PM de la noche anterior'}
ISLA = {'en': 'pickup 6:20–8:10 AM, by hotel', 'es': 'recogida 6:20–8:10 AM, según tu hotel'}
T = {
 'saona-island': dict(f=('saona-island-dates.html', 'es/isla-saona-fechas.html'), n=('Saona Island', 'Isla Saona'), p=('$75 per adult', '$75 por adulto'), k=('$37.50 for kids 5–8, free for ages 0–4', '$37.50 niños de 5 a 8 años, gratis de 0 a 4'),
    s=ISLA, c={'en': 'until 4:00 AM on the day of the tour', 'es': 'hasta las 4:00 AM del mismo día del tour'}, no='25,1'),
 'catalina-island': dict(f=('catalina-island-dates.html', 'es/isla-catalina-fechas.html'), n=('Catalina Island', 'Isla Catalina'), p=('$75 per adult', '$75 por adulto'), k=('$37.50 for kids 5–8, free for ages 0–4', '$37.50 niños de 5 a 8 años, gratis de 0 a 4'), s=ISLA, no='25,1'),
 'santo-domingo': dict(f=('santo-domingo-tour-dates.html', 'es/tour-santo-domingo-fechas.html'), n=('Santo Domingo city tour', 'Tour de Santo Domingo'), p=('$75 per adult', '$75 por adulto'), k=('$37.50 for kids 5–8, free for ages 0–4', '$37.50 niños de 5 a 8 años, gratis de 0 a 4'), s=ISLA, no='25,1', lunes=(' · panoramic version', ' · versión panorámica')),
 'party-boat': dict(f=('party-boat-dates.html', 'es/party-boat-fechas.html'), n=('Party Boat', 'Party Boat'), p=('$65 per person', '$65 por persona'), k=('adults 18+ only', 'solo mayores de 18'), s={'en': '2:30 PM boat', 'es': 'Barco de las 2:30 PM'}, lmv=('11:30 AM and 2:30 PM boats', 'Barcos de 11:30 AM y 2:30 PM'), no='', ene=('time confirmed on WhatsApp', 'hora confirmada por WhatsApp')),
 'snorkeling-punta-cana': dict(f=('snorkeling-punta-cana-dates.html', 'es/snorkel-punta-cana-fechas.html'), n=('Catamaran snorkeling', 'Snorkel en catamarán'), p=('$65 per adult', '$65 por adulto'), k=('$32.50 for kids 2–12', '$32.50 niños de 2 a 12 años'),
    s={'en': '12:00 PM family boat · 3:00 PM adults-only boat', 'es': 'Barco familiar 12:00 PM · solo adultos 3:00 PM'}, no='25'),
 'horseback-riding': dict(f=('horseback-riding-punta-cana-dates.html', 'es/paseo-a-caballo-punta-cana-fechas.html'), n=('Horseback riding', 'Paseo a caballo'), p=('$75 per adult', '$75 por adulto'), k=('$37.50 for kids 2–12', '$37.50 niños de 2 a 12 años'),
    s={'en': 'Morning, afternoon and sunset (4:00–6:00 PM) rides', 'es': 'Mañana, tarde y atardecer (4:00–6:00 PM)'}, no='25,31,1'),
 'buggy': dict(f=('buggy-atv-punta-cana-dates.html', 'es/buggy-atv-punta-cana-fechas.html'), n=('Dune buggy and ATV', 'Buggy y ATV'), p=('$80 single · $90 double, per vehicle', '$80 individual · $90 doble, por vehículo'), k=('family buggy $135 for 3 or $180 for 4', 'buggy familiar $135 para 3 o $180 para 4'),
    s={'en': '9:00 AM, 12:00 PM and 3:00 PM', 'es': '9:00 AM, 12:00 PM y 3:00 PM'}, no='25,1'),
 'samana': dict(f=('samana-tour-dates.html', 'es/tour-samana-fechas.html'), n=('Samaná and Cayo Levantado', 'Samaná y Cayo Levantado'), p=('$110 per adult', '$110 por adulto'), k=('$55 for kids 5–8', '$55 niños de 5 a 8 años'), s={'en': 'Early morning pickup', 'es': 'Recogida temprano'}, no='25,1', dom=1, wa=1),
}
ZONA = {'en': 'Hotels in Uvero Alto, Macao and Cap Cana have their own price; you see your exact total before paying.', 'es': 'Los hoteles de Uvero Alto, Macao y Cap Cana tienen su propio precio; ves tu total exacto antes de pagar.'}


def estado(t, d):
    """True sale, False no sale, None consultar."""
    if t.get('dom') and d.weekday() == 6: return False
    if (d.month, d.day) == (12, 25) and '25' in t['no'].split(','): return False
    if (d.month, d.day) == (12, 31) and '31' in t['no'].split(','): return False  # 29-dic: caballos (dueño)
    if (d.month, d.day) == (1, 1): return False if '1' in t['no'].split(',') else None if t.get('duda') else True
    return True

def fecha(d, l):
    w, m = WD[l][d.weekday()], MM[l][d.month - 1]
    return f'{w}, {m} {d.day}, {d.year}' if l == 'en' else f'{w} {d.day} de {m} de {d.year}'

def dias():
    return [DESDE + dt.timedelta(i) for i in range((HASTA - DESDE).days + 1)]

limpia = lambda s: re.sub(re.escape(A) + '.*?' + re.escape(Z), '', s, flags=re.S)

def lista_no(t, l):
    en, xs = l == 'en', []
    c = [x for x in t['no'].split(',') if x]
    y = ('December 25, 2026' if en else '25 de diciembre de 2026', 'January 1, 2027' if en else '1 de enero de 2027')
    if '31' in c: y = ('December 25 and 31, 2026' if en else '25 y el 31 de diciembre de 2026', y[1])
    if '25' in c: xs.append(y[0])
    if '1' in c: xs.append(y[1])
    return (' and ' if en else ' ni el ').join(xs)

def texto(slug, l):
    t, i, en = T[slug], l == 'es', l == 'en'
    n, p, k = t['n'][i], t['p'][i], t['k'][i]; c = t.get('c', CORTE)[l]; no = lista_no(t, l)
    if t.get('dom'): sale = 'every day except Sunday' + (', ' + no.replace(' and ', ' and ') if no else '') if en else 'todos los días menos el domingo' + (', el ' + no.replace(' ni el ', ' y el ') if no else '')
    else: sale = ('every day' if en else 'todos los días') + ((' except ' if en else ' menos el ') + no.replace(' ni el ', ' y el ') if no else '')
    if t.get('lmv'): sale += '; the 11:30 AM boat only on Monday, Wednesday and Friday' if en else '; el barco de las 11:30 AM solo lunes, miércoles y viernes'
    pl = slug == 'buggy'
    r = f'{n} ' + (('run ' if pl else 'runs ') if en else ('salen ' if pl else 'sale ')) + sale + '.'
    faq = [(f'Which days {"do" if pl else "does"} {n} run?' if en else f'¿Qué días {"salen" if pl else "sale"} {n}?', r + (f' It costs {p} with hotel pickup.' if en else f' Cuesta {p}, con recogida en el hotel.'))]
    if t.get('duda'): d1 = 'We have not confirmed January 1, 2027 yet. Message us on WhatsApp before booking that day.' if en else 'El 1 de enero de 2027 todavía no está confirmado. Escríbenos por WhatsApp antes de reservar ese día.'
    elif '1' not in t['no'].split(','): d1 = f'Yes. {n} runs on Friday, January 1, 2027. You can book and pay online {c}.' if en else f'Sí. {n} sale el viernes 1 de enero de 2027. Reservas y pagas en línea {c}.'
    else: d1 = (f'No. {n} does not run on January 1, 2027. It runs on December 31, 2026 and again from January 2, 2027.' if en else f'No. {n} no sale el 1 de enero de 2027. Sale el 31 de diciembre de 2026 y otra vez desde el 2 de enero de 2027.')
    if '31' in t['no'].split(','): d1 = f'No. {n} does not run on December 31, 2026 or January 1, 2027. It runs on December 30, 2026 and again from January 2, 2027.' if en else f'No. {n} no sale el 31 de diciembre de 2026 ni el 1 de enero de 2027. Sale el 30 de diciembre de 2026 y otra vez desde el 2 de enero de 2027.'
    if t.get('ene'): d1 += ' We confirm the boat time and your pickup on WhatsApp.' if en else ' Te confirmamos por WhatsApp la hora del barco y la recogida.'
    if pl: d1 = d1.replace('does not run', 'do not run').replace('It runs on', 'They run on').replace('no sale el', 'no salen el').replace('Sale el', 'Salen el')
    if slug == 'santo-domingo': faq.append(('What does the tour visit?', 'Los Tres Ojos is the first stop (you see it, no swimming), then the Colonial Zone. On Mondays it is the panoramic version.') if en else ('¿Qué se visita?', 'Los Tres Ojos es la primera parada (se ve, sin baño) y después la Zona Colonial. Los lunes es la versión panorámica.'))
    faq.append((f'{"Do" if pl else "Does"} {n} run on January 1?' if en else f'¿{n} {"salen" if pl else "sale"} el 1 de enero?', d1))
    if t.get('wa'): faq.append(('How do I book a date?', 'Message us on WhatsApp with your date, hotel and number of people. You pay by card on Stripe before the tour.') if en else ('¿Cómo reservo una fecha?', 'Escríbenos por WhatsApp con la fecha, el hotel y cuántos van. Pagas con tarjeta en Stripe antes del tour.'))
    else: faq.append(('Do I need to ask if a date is available?', f'No. If the date is on the list as running, you can book and pay it online {c}. Your ticket arrives by email right after paying.') if en else ('¿Tengo que preguntar si hay cupo?', f'No. Si la fecha está en la lista como que sale, la reservas y pagas en línea {c}. El ticket llega por correo apenas pagas.'))
    faq.append(('Can I change or cancel my date?', 'Yes. Free cancellation and date changes up to 24 hours before the tour.') if en else ('¿Puedo cambiar o cancelar la fecha?', 'Sí. Cancelas o cambias la fecha gratis hasta 24 horas antes del tour.'))
    return dict(n=n, p=p, k=k, c=c, r=r, faq=faq,
        title=(f'{n} dates: December 2026 to February 2027' if en else f'{n}: fechas de diciembre 2026 a febrero 2027'),
        h1=(f'{n} dates: which days {"they run" if pl else "it runs"}' if en else f'{n}: qué días {"salen" if pl else "sale"}'),
        desc=(f'{r} {p}, hotel pickup included. See every date and book online.' if en else f'{r} {p}, con recogida en el hotel. Mira cada fecha y reserva.'))

def tablas(slug, l):
    t, i, en, out, mes = T[slug], l == 'es', l == 'en', '', None
    for d in dias():
        if (d.year, d.month) != mes:
            if mes: out += '</tbody></table></div>'
            mes = (d.year, d.month); m = MM[l][d.month - 1]
            out += f'<h2>{m} {d.year}</h2>' if en else f'<h2>{m.capitalize()} de {d.year}</h2>'
            out += '<div class="art-tbl"><table><thead><tr>' + ''.join(f'<th scope="col">{x}</th>' for x in (('Date', 'Departures', 'Price') if en else ('Fecha', 'Salidas', 'Precio'))) + '</tr></thead><tbody>'
        s, f = estado(t, d), fecha(d, l)
        if s:
            q = t['lmv'][i] if t.get('lmv') and d.weekday() in (0, 2, 4) else t['s'][l]
            if t.get('ene') and (d.month, d.day) == (1, 1): q = t['ene'][i]
            if t.get('lunes') and d.weekday() == 0: q += t['lunes'][i]
            c = f if t.get('wa') else f'<a href="{slug}.html?date={d.isoformat()}#bk-side">{f}</a>'
            out += f'<tr data-d="{d.isoformat()}" data-s="1"><th scope="row">{c}</th><td>{"Runs" if en else "Sale"} · {e(q)}</td><td>{e(t["p"][i])}</td></tr>'
        else:
            q = ('Does not run' if en else 'No sale') if s is False else ('Ask us on WhatsApp first' if en else 'Consulta por WhatsApp antes')
            out += f'<tr data-d="{d.isoformat()}" data-s="{0 if s is False else 2}"><th scope="row">{f}</th><td>{q}</td><td>—</td></tr>'
    return out + '</tbody></table></div>'

def page(slug, l):
    t, i, en = T[slug], l == 'es', l == 'en'; x = texto(slug, l); out = t['f'][i]; url = D + out
    shell = {'en': 'snorkeling-from-bavaro-hotels.html', 'es': 'es/snorkel-desde-hoteles-de-bavaro.html'}; fam = dict(zip(('en', 'es'), t['f']))
    s = re.sub(r'<!--hx24-->.*?<!--/hx24-->', '', read(shell[l]), flags=re.S)
    head, body = s.split('</head>', 1); pre, rest = body.split('<main', 1); post = rest.split('</main>', 1)[1]
    head = re.sub(r'<link rel="(?:canonical|alternate)"[^>]*>\s*|<meta property="og:(?:title|description|url)"[^>]*>\s*|<meta name="(?:description|twitter:title|twitter:description)"[^>]*>\s*', '', head)
    head = re.sub(r'<script type="application/ld\+json">.*?</script>\s*', '', head, flags=re.S)
    def swap(q):
        for k in ('es', 'en'): q = q.replace(shell[k], fam[k])
        return q
    foto = re.search(r'<meta property="og:image" content="([^"]*)"', read(slug + '.html')).group(1)
    head = re.sub(r'(<meta (?:property="og:image"|name="twitter:image") content=")[^"]*', lambda m: m.group(1) + foto, head)
    head, pre, post = swap(head), swap(pre), swap(post)
    alt = ''.join(f'<link rel="alternate" hreflang="{k}" href="{D}{f}">' for k, f in fam.items()) + f'<link rel="alternate" hreflang="x-default" href="{D}{fam["en"]}">'
    base, home = D + ('' if en else 'es/'), 'Home' if en else 'Inicio'
    ld = [{'@context': 'https://schema.org', '@type': 'FAQPage', 'inLanguage': l, 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': r}} for q, r in x['faq']]},
          {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': home, 'item': base}, {'@type': 'ListItem', 'position': 2, 'name': x['n'], 'item': base + slug + '.html'}, {'@type': 'ListItem', 'position': 3, 'name': 'Dates' if en else 'Fechas', 'item': url}]}]
    head = re.sub(r'<title>.*?</title>', lambda m: f'<title>{e(x["title"])}</title><meta name="description" content="{e(x["desc"])}"><link rel="canonical" href="{url}">{alt}<meta property="og:title" content="{e(x["title"])}"><meta property="og:description" content="{e(x["desc"])}"><meta property="og:url" content="{url}">'
                  + ''.join('<script type="application/ld+json">' + json.dumps(q, ensure_ascii=False) + '</script>' for q in ld), head, count=1, flags=re.S)
    msg = (f'Hi! I want to book {x["n"]}. Date, hotel and people: ' if en else f'¡Hola! Quiero reservar {x["n"]}. Fecha, hotel y personas: '); wa = 'https://wa.me/18299621705?text=' + quote(msg)
    como = ('Message us on WhatsApp with your date.' if en else 'Escríbenos por WhatsApp con tu fecha.') if t.get('wa') else (f'Book and pay online {x["c"]}: tap a date.' if en else f'Reservas y pagas en línea {x["c"]}: toca una fecha.')
    zona = '' if slug in ('buggy', 'horseback-riding', 'samana') else ' ' + ZONA[l]
    otras = ''.join(f'<li><a href="{q["f"][i].split("/")[-1]}">{e(q["n"][i])}: {"dates" if en else "fechas"}</a></li>' for k, q in T.items() if k != slug)
    cta = '' if t.get('wa') else f'<a class="btn btn-sea btn-lg" href="{slug}.html#bk-side">{"Choose your date" if en else "Elegir mi fecha"}</a>'
    wab = f'<a class="btn btn-wa btn-lg" href="{e(wa)}" target="_blank" rel="noopener"><span>{"Ask on WhatsApp" if en else "Preguntar por WhatsApp"}</span></a>'
    main = (f'<main id="main"><article class="art"><div class="wrap narrow"><nav class="art-crumb" aria-label="Breadcrumb"><a href="index.html">{home}</a><span aria-hidden="true">/</span><a href="{slug}.html">{e(x["n"])}</a><span aria-hidden="true">/</span><span>{"Dates" if en else "Fechas"}</span></nav>'
        f'<h1>{e(x["h1"])}</h1><p class="intro big">{e(x["r"])} {"It costs" if en else "Cuesta"} <b>{e(x["p"])}</b> ({e(x["k"])}), {"hotel pickup included" if en else "con recogida en el hotel incluida"}. {e(como)} {"Free cancellation up to 24 hours before." if en else "Cancelas gratis hasta 24 horas antes."}{zona}</p>'
        f'<p class="top-cta">{cta or wab}</p>{tablas(slug, l)}'
        f'<h2>{"Frequently asked questions" if en else "Preguntas frecuentes"}</h2><div class="faq">' + ''.join(f'<details><summary>{e(q)}</summary><p>{e(r)}</p></details>' for q, r in x['faq']) + '</div>'
        f'<h2>{"Dates of other tours" if en else "Fechas de otros tours"}</h2><ul class="art-links">{otras}</ul><p class="art-upd">{"Dates checked on December 24, 2026." if en else "Fechas revisadas el 24 de diciembre de 2026."}</p></div></article>'
        f'<section class="final"><div class="wrap final-in"><div><h2>{"Ready to go?" if en else "¿Listo para salir?"}</h2><p>{"Free cancellation up to 24 hours before." if en else "Cancelas gratis hasta 24 horas antes."}</p></div><div class="final-b">{cta}{wab}</div></div></section></main>')
    return out, head + '</head>' + pre + main + post, x

LLH, LLE = '## Fechas de cada tour / Tour dates\n', '<!-- fin fechas -->\n'

def want():
    w, P, ll = {}, {}, ''
    for s in T:
        for l in ('en', 'es'):
            o, h, x = page(s, l); w[o] = h; P[o] = x
            q = [fecha(d, l) for d in dias()[:14] if estado(T[s], d)]
            ll += f'- {x["r"]} {x["p"]}. ' + ('Next dates: ' if l == 'en' else 'Próximas fechas: ') + '; '.join(q) + f'. {"All dates" if l == "en" else "Todas las fechas"}: {D}{o}\n'
    for i, l in enumerate(('en', 'es')):  # enlaces: página del tour (saona-island NO se toca hasta el 28-dic, medición en curso), "mañana" y festivos
        pre = '' if l == 'en' else 'es/'
        for s in list(T) + ['atv']:
            t = T['buggy' if s == 'atv' else s]
            if s in ('saona-island', 'samana'): continue
            f = pre + s + '.html'; q = limpia(read(f)); j = q.index('id="pickup"'); j = q.index('</p>', q.index('</h2>', j)) + 4
            w[f] = q[:j] + A + f'<p class="intro"><a href="{t["f"][i].split("/")[-1]}">{"See every date it runs" if l == "en" else "Ver todas las fechas en que sale"}</a></p>' + Z + q[j:]
        for f in ({'en': ('punta-cana-excursions-tomorrow.html', 'saona-island-christmas-new-year.html', 'saona-tomorrow.html', 'samana-tour-price.html'), 'es': ('es/excursiones-punta-cana-manana.html', 'es/isla-saona-navidad-ano-nuevo.html', 'es/isla-saona-manana.html', 'es/tour-samana-precio.html')}[l]):
            q = limpia(read(f)); j = q.rindex('</article>') if '</article>' in q else q.index('</main>'); j = q.rfind('</div>', 0, j) if '</article>' in q else j
            w[f] = q[:j] + A + f'<h2>{"Dates of every tour" if l == "en" else "Fechas de cada tour"}</h2><ul class="art-links">' + ''.join(f'<li><a href="{t["f"][i].split("/")[-1]}">{e(t["n"][i])}</a></li>' for t in T.values()) + '</ul>' + Z + q[j:]
    s = read('llms.txt')
    if LLH in s: s = s[:s.index(LLH)] + s[s.index(LLE) + len(LLE):]
    n = '## Snorkel e Isla Catalina por hotel / Snorkeling and Catalina Island by hotel'
    if s.count(n) != 1: sys.exit('MAL: llms.txt sin ancla')
    w['llms.txt'] = s.replace(n, LLH + ll + LLE + n)
    m = read('sitemap.xml')
    for t in T.values():
        for f in t['f']:
            if f'<loc>{D}{f}</loc>' not in m:
                alt = f'<xhtml:link rel="alternate" hreflang="en" href="{D}{t["f"][0]}"/><xhtml:link rel="alternate" hreflang="es" href="{D}{t["f"][1]}"/><xhtml:link rel="alternate" hreflang="x-default" href="{D}{t["f"][0]}"/>'
                m = m.replace('</urlset>', f'<url><loc>{D}{f}</loc><lastmod>2026-12-24</lastmod>{alt}</url>\n</urlset>')
    w['sitemap.xml'] = m
    for n in ('tools/indexables-lock.txt', 'tools/sitemap-lock.txt'):
        s = read(n); have = set(s.split('\n')); add = [f for f in P if f not in have]
        w[n] = s.rstrip('\n') + '\n' + '\n'.join(add) + '\n' if add else s
    return w, P

def main(check):
    bad = []; w, P = want(); body = lambda x: x.split('<main', 1)[-1].split('</main>')[0]
    for f, s in w.items():
        p = R / f; cur = p.read_text(encoding='utf-8') if p.exists() else ''
        if check and f not in P and f.endswith('.html'): ok = A in cur
        elif f in P: ok = bool(cur) and body(cur) == body(s) and 'noindex' not in cur.split('</head>')[0]
        else: ok = cur == s
        if not ok:
            if check: bad.append(f)
            else: p.write_text(s, encoding='utf-8')
    for f, x in P.items():
        if len(x['title']) > 70: bad.append(f'{f}: título largo {len(x["title"])}')
    if bad: print('MAL:', bad); sys.exit(1)
    print(f'OK fechas de tours: {len(P)} páginas')
main('--check' in sys.argv)
