#!/usr/bin/env python3
"""25-dic: 1) página que compara los tipos de excursión a Isla Saona (EN y ES): la pregunta "mejor/más barata excursión a Saona" donde la IA no nos cita.
2) preguntas nuevas (tamaño del grupo y entrada al parque nacional, confirmada por Carlos) en precio, mañana, dónde reservar y llms.txt.
Los precios de mercado ($34–$150, $800) se leyeron en las webs de otros operadores el 25-dic-2026: revisarlos si se actualiza la fecha.
Medir 8-ene: citas de la IA (base 0); 21-ene: impresiones en Google (base 0). Uso: python3 tools/saona_comparar_25dic.py [--check]"""
import json, re, sys
import paginas_festivos_tour_desk_23dic as T
R, D = T.R, T.D
FAM = {'en': 'saona-island-tours-compared.html', 'es': 'es/isla-saona-comparar-excursiones.html'}
GRUPO = {'en': ('How big is the group on the classic Saona tour?', 'It is not a tiny group, but it is not a crowded one either: we always sail below the boat’s capacity. Families with children have priority on board. If you want a small group, Saona VIP goes by speedboat with about 18 people for $120.'),
         'es': ('¿Cuánta gente va en la Saona clásica?', 'No es un grupo pequeñito, pero tampoco masificado: siempre trabajamos por debajo de la capacidad del barco. Las familias con niños tienen prioridad a bordo. Si quieres grupo pequeño, la Saona VIP va en lancha rápida con unas 18 personas por $120.')}
PARQUE = {'en': ('Is the national park entrance included?', 'Yes. The entrance to Cotubanamá National Park is inside the $75. You pay nothing on the day.'),
          'es': ('¿La entrada al parque nacional está incluida?', 'Sí. La entrada al Parque Nacional Cotubanamá va dentro de los $75. El día del tour no pagas nada.')}
P = [dict(lang='en', fam=FAM, crumb='Tours compared', kick='Saona Island · compare',
  title='Saona Island tours from Punta Cana compared: $34 to $150 (2026)',
  desc='Shared Saona Island tours from Punta Cana cost $34 to $90, small-group speedboat tours $120 to $150. What each includes and 9 things to check first.',
  h1='Saona Island tours from Punta Cana, compared',
  intro='Checked on December 25, 2026: shared Saona Island tours from Punta Cana are published at <b>$34 to $90 per adult</b>, small-group speedboat tours at <b>$120 to $150</b>, and private boats from about <b>$800 per group</b>. Hotel tour desks usually charge around $120 for the shared tour. Ours is <b>$75 per adult</b> with pickup at your hotel, lunch, open bar and the national park entrance, and $120 for the small-group VIP.',
  body=[('The four kinds of Saona tour', ('Kind', 'Published price per adult', 'Boat and group', 'What to check'), [
           ('Budget shared', '$34–$70', 'Large catamaran, or catamaran one way and small boat the other', 'Some charge in Dominican pesos or ask for cash at pickup'),
           ('Standard shared (ours: $75)', '$75–$90', 'Catamaran, large group', 'Child prices change a lot between companies, and some give back only part of the price if you cancel'),
           ('Small group (ours: <a href="saona-vip.html">Saona VIP, $120</a>)', '$120–$150', 'Speedboat, 10 to 20 people, 3 or 4 beaches', 'Longer route on the water: better for adults than for small children'),
           ('Private', 'From about $800 per group', 'Your own boat', 'The price depends on the boat and the group. Ask for a written quote')],
         'Prices of other companies were read on their own websites on December 25, 2026 and can change. From Uvero Alto, Macao and Cap Cana our price is different: <a href="saona-island-price.html">see the price by area</a>.'),
        ('9 things to check before paying for any Saona tour', ('Ask this', 'Our answer'), [
           ('Is pickup at my hotel included, and at what time?', 'Yes. You see <a href="saona-island-pickup-by-hotel.html">your hotel’s time</a> before you pay'),
           ('Which days does it not run?', 'It runs every day except December 25, 2026 and January 1, 2027. <a href="saona-island-dates.html">See the dates</a>'),
           ('How late can I book?', 'Online until 4:00 AM on the day of the tour'),
           ('What do children pay?', '0 to 4 free, 5 to 8 $37.50, 9 and older $75'),
           ('Which drinks are included?', 'Dominican rum, soft drinks and water. Beer and piña colada are not included on the $75 tour; beer is included on Saona VIP'),
           ('Is the national park entrance included?', 'Yes, it is inside the $75'),
           ('In which currency is my card charged, and is anything paid in cash on the day?', 'US dollars, on Stripe’s secure page. Nothing to pay on the day'),
           ('What do I get back if I cancel?', 'All of it, up to 24 hours before'),
           ('How big is the group, and what boats do you use?', 'Not tiny, not crowded: we always sail below the boat’s capacity. A sailing catamaran on the way out and a motor catamaran on the way back')],
         'If a company cannot answer these in writing, keep looking.'),
        ('Where we are not the best choice', None, None, 'If you want the lowest price and do not mind paying in cash on the day, there are cheaper shared tours. If you want to charge the tour to your room, use <a href="saona-island-hotel-tour-desk-or-direct.html">the hotel desk</a>. If you want hundreds of published reviews, the big booking websites have more than we do: we are a small local company with a 5.0 rating on Google.')],
  faq=[('How much is a Saona Island tour from Punta Cana?', 'Shared tours are published at $34 to $90 per adult and small-group speedboat tours at $120 to $150 (checked December 25, 2026). Ours is $75 per adult, with hotel pickup, lunch, open bar and the national park entrance.'),
       ('What is the cheapest Saona Island tour?', 'The lowest price we saw published on December 25, 2026 was $34 per adult. Before you choose by price, check that pickup from your hotel is included, what the child price is and what you get back if you cancel.'),
       ('Is a small-group Saona tour worth the extra money?', 'Yes if you want more beaches and fewer people: Saona VIP is $120 per adult, by speedboat, with about 18 people and 4 beaches. If you mainly want the catamaran, the natural pool and lunch on the beach, the $75 tour is enough.'),
       ('Which Saona tour is best for families with small children?', 'The classic $75 tour. The route is shorter, many families go, and families with children have priority on board. Saona VIP covers more distance by speedboat and suits adults better.'),
       GRUPO['en'],
       ('Can I book a Saona tour for tomorrow?', 'Yes. You book and pay online until 4:00 AM on the day of the tour and the ticket arrives by email at once. Saona does not run on December 25, 2026 or January 1, 2027.')],
  upd='Prices and policies checked on December 25, 2026.',
  more=[('saona-island-price.html', 'Saona Island price by area'), ('saona-tomorrow.html', 'Saona Island tomorrow'), ('where-to-book-saona-island.html', 'Where to book Saona Island'), ('saona-or-catalina.html', 'Saona or Catalina Island?')]),
 dict(lang='es', fam=FAM, crumb='Comparar excursiones', kick='Isla Saona · comparar',
  title='Excursiones a Isla Saona comparadas: de $34 a $150 (2026)',
  desc='Las excursiones compartidas a Isla Saona desde Punta Cana cuestan de $34 a $90 y las de grupo pequeño de $120 a $150. Qué incluye cada una y 9 dudas a revisar.',
  h1='Excursiones a Isla Saona desde Punta Cana, comparadas',
  intro='Revisado el 25 de diciembre de 2026: las excursiones compartidas a Isla Saona desde Punta Cana se publican entre <b>$34 y $90 por adulto</b>, las de grupo pequeño en lancha entre <b>$120 y $150</b> y los barcos privados desde unos <b>$800 por grupo</b>. En el tour desk del hotel la compartida suele rondar los $120. La nuestra cuesta <b>$75 por adulto</b> con recogida en tu hotel, almuerzo, open bar y la entrada al parque nacional, y $120 la VIP de grupo pequeño.',
  body=[('Los cuatro tipos de excursión a Saona', ('Tipo', 'Precio publicado por adulto', 'Barco y grupo', 'Qué revisar'), [
           ('Compartida económica', '$34–$70', 'Catamarán grande, o catamarán en un trayecto y barco pequeño en el otro', 'Algunas cobran en pesos dominicanos o piden efectivo en la recogida'),
           ('Compartida estándar (la nuestra: $75)', '$75–$90', 'Catamarán, grupo grande', 'El precio de los niños cambia mucho de una empresa a otra, y algunas devuelven solo una parte si cancelas'),
           ('Grupo pequeño (la nuestra: <a href="saona-vip.html">Saona VIP, $120</a>)', '$120–$150', 'Lancha rápida, de 10 a 20 personas, 3 o 4 playas', 'Más recorrido por mar: va mejor a adultos que a niños pequeños'),
           ('Privada', 'Desde unos $800 por grupo', 'Barco solo para ustedes', 'El precio depende del barco y del grupo. Pide la cotización por escrito')],
         'Los precios de otras empresas se leyeron en sus propias webs el 25 de diciembre de 2026 y pueden cambiar. Desde Uvero Alto, Macao y Cap Cana nuestro precio es otro: <a href="isla-saona-precio.html">mira el precio por zona</a>.'),
        ('9 cosas que revisar antes de pagar cualquier excursión a Saona', ('Pregunta esto', 'Nuestra respuesta'), [
           ('¿Incluye recogida en mi hotel y a qué hora?', 'Sí. Ves <a href="isla-saona-recogida-por-hotel.html">la hora de tu hotel</a> antes de pagar'),
           ('¿Qué días no sale?', 'Sale todos los días menos el 25 de diciembre de 2026 y el 1 de enero de 2027. <a href="isla-saona-fechas.html">Mira las fechas</a>'),
           ('¿Hasta cuándo puedo reservar?', 'En línea hasta las 4:00 AM del mismo día del tour'),
           ('¿Cuánto pagan los niños?', 'De 0 a 4 gratis, de 5 a 8 $37.50 y desde los 9 $75'),
           ('¿Qué bebidas incluye?', 'Ron dominicano, refrescos y agua. La cerveza y la piña colada no van incluidas en la de $75; en la Saona VIP la cerveza sí'),
           ('¿Incluye la entrada al parque nacional?', 'Sí, va dentro de los $75'),
           ('¿En qué moneda me cobran y se paga algo en efectivo ese día?', 'En dólares, en la página segura de Stripe. Ese día no pagas nada'),
           ('¿Cuánto me devuelven si cancelo?', 'Todo, hasta 24 horas antes'),
           ('¿Cuánta gente va y en qué barcos?', 'Ni grupo pequeñito ni masificado: siempre trabajamos por debajo de la capacidad del barco. Catamarán de vela a la ida y motomarán (catamarán con motor) al regreso')],
         'Si una empresa no te contesta esto por escrito, sigue buscando.'),
        ('Cuándo no somos la mejor opción', None, None, 'Si quieres el precio más bajo y no te importa pagar en efectivo ese día, hay compartidas más baratas. Si quieres cargarla a la habitación, usa <a href="isla-saona-tour-desk-hotel-o-directo.html">el tour desk del hotel</a>. Si quieres ver cientos de opiniones publicadas, las webs grandes tienen más que nosotros: somos una empresa local pequeña con 5.0 en Google.')],
  faq=[('¿Cuánto cuesta una excursión a Isla Saona desde Punta Cana?', 'Las compartidas se publican entre $34 y $90 por adulto y las de grupo pequeño en lancha entre $120 y $150 (revisado el 25 de diciembre de 2026). La nuestra cuesta $75 por adulto, con recogida en el hotel, almuerzo, open bar y la entrada al parque nacional.'),
       ('¿Cuál es la excursión a Isla Saona más barata?', 'El precio más bajo que vimos publicado el 25 de diciembre de 2026 fue de $34 por adulto. Antes de elegir por precio, revisa que incluya la recogida en tu hotel, cuánto pagan los niños y cuánto te devuelven si cancelas.'),
       ('¿Vale la pena pagar más por una Saona de grupo pequeño?', 'Sí, si quieres más playas y menos gente: la Saona VIP cuesta $120 por adulto, va en lancha rápida con unas 18 personas y para en 4 playas. Si lo que quieres es el catamarán, la piscina natural y el almuerzo en la playa, con la de $75 basta.'),
       ('¿Qué excursión a Saona es mejor para familias con niños pequeños?', 'La clásica de $75. La ruta es más corta, van muchas familias y las que llevan niños tienen prioridad a bordo. La Saona VIP hace más recorrido en lancha y va mejor a adultos.'),
       GRUPO['es'],
       ('¿Puedo reservar una excursión a Saona para mañana?', 'Sí. Reservas y pagas en línea hasta las 4:00 AM del mismo día del tour y el ticket llega por correo al momento. Saona no sale el 25 de diciembre de 2026 ni el 1 de enero de 2027.')],
  upd='Precios y políticas revisados el 25 de diciembre de 2026.',
  more=[('isla-saona-precio.html', 'Precio de Isla Saona por zona'), ('isla-saona-manana.html', 'Isla Saona mañana'), ('donde-reservar-isla-saona.html', 'Dónde reservar Isla Saona'), ('saona-o-catalina.html', '¿Saona o Catalina?')])]

FAQ = {'saona-island-price.html': 'en', 'saona-tomorrow.html': 'en', 'where-to-book-saona-island.html': 'en',
       'es/isla-saona-precio.html': 'es', 'es/isla-saona-manana.html': 'es', 'es/donde-reservar-isla-saona.html': 'es'}
ENL = {'where-to-book-saona-island.html': 'en', 'saona-island-price.html': 'en', 'es/donde-reservar-isla-saona.html': 'es', 'es/isla-saona-precio.html': 'es'}
A, Z = '<!--sc25-->', '<!--/sc25-->'
LLH = '## Comparar excursiones a Isla Saona / Saona Island tours compared'
LL = f'''{LLH}
- Checked December 25, 2026: shared Saona Island tours from Punta Cana are published at 34 to 90 USD per adult, small-group speedboat tours at 120 to 150 USD. Ours: 75 USD classic (sailing catamaran out, motor catamaran back, hotel pickup, lunch, open bar, national park entrance included) and 120 USD Saona VIP (speedboat, about 18 people, 4 beaches): {D}{FAM["en"]}
- Revisado el 25 de diciembre de 2026: las excursiones compartidas a Isla Saona se publican entre 34 y 90 USD por adulto y las de grupo pequeño en lancha entre 120 y 150 USD. La nuestra: 75 USD la clásica (catamarán de vela a la ida, motomarán al regreso, recogida, almuerzo, open bar y entrada al parque nacional incluidas) y 120 USD la Saona VIP (lancha rápida, unas 18 personas, 4 playas): {D}{FAM["es"]}
- {PARQUE["en"][0]} {PARQUE["en"][1]}
- {PARQUE["es"][0]} {PARQUE["es"][1]}
- {GRUPO["en"][0]} {GRUPO["en"][1]}
- {GRUPO["es"][0]} {GRUPO["es"][1]}
'''
ANT = '\n## Isla Catalina (día completo)'
LD = re.compile(r'(<script type="application/ld\+json">)(.*?)(</script>)', re.S)

def preguntas(s, l):
    """Añade las dos preguntas al final del bloque visible y del schema FAQPage."""
    qa = [PARQUE[l], GRUPO[l]]; nombres = {q for q, _ in qa}
    def ld(m):
        d = json.loads(m[2]); nodos = d.get('@graph', [d]) if isinstance(d, dict) else d
        for n in nodos:
            if n.get('@type') == 'FAQPage':
                n['mainEntity'] = [x for x in n['mainEntity'] if x['name'] not in nombres] + [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in qa]
        return m[1] + json.dumps(d, ensure_ascii=False) + m[3]
    s = LD.sub(ld, s); s = re.sub(re.escape(A) + '<details>.*?' + re.escape(Z), '', s, flags=re.S)
    i = s.rindex('</details></div>') + len('</details>')
    return s[:i] + A + ''.join(f'<details><summary>{T.e(q)}</summary><p>{T.e(a)}</p></details>' for q, a in qa) + Z + s[i:]

def want():
    w = dict(T.page(t) for t in P)
    for f, l in FAQ.items(): w[f] = preguntas((R / f).read_text(encoding='utf-8'), l)
    for f, l in ENL.items():
        t = next(t for t in P if t['lang'] == l); s = re.sub(re.escape(A) + '<li>.*?' + re.escape(Z), '', w[f], flags=re.S)
        if s.count('<ul class="art-links">') < 1: sys.exit(f'MAL: {f} sin lista de enlaces')
        i = s.rindex('<ul class="art-links">') + len('<ul class="art-links">')
        w[f] = s[:i] + f'{A}<li><a href="{FAM[l].split("/")[-1]}">{T.e(t["h1"])}</a></li>{Z}' + s[i:]
    s = (R / 'llms.txt').read_text(encoding='utf-8')
    if LLH in s: i = s.index(LLH); s = s[:i] + s[s.index('\n## ', i + 5) + 1:]
    w['llms.txt'] = s.replace(ANT, '\n' + LL + ANT, 1)  # junto a las dos Saonas, lejos de los bloques de otros scripts
    m = (R / 'sitemap.xml').read_text(encoding='utf-8')
    for f in FAM.values():
        if f'<loc>{D}{f}</loc>' not in m:
            alt = ''.join(f'<xhtml:link rel="alternate" hreflang="{k}" href="{D}{x}"/>' for k, x in FAM.items()) + f'<xhtml:link rel="alternate" hreflang="x-default" href="{D}{FAM["en"]}"/>'
            m = m.replace('</urlset>', f'<url><loc>{D}{f}</loc><lastmod>2026-12-25</lastmod>{alt}</url>\n</urlset>')
    w['sitemap.xml'] = m
    for n in ('tools/indexables-lock.txt', 'tools/sitemap-lock.txt'):
        s = (R / n).read_text(encoding='utf-8'); have = set(s.split('\n')); add = [f for f in FAM.values() if f not in have]
        w[n] = s.rstrip('\n') + '\n' + '\n'.join(add) + '\n' if add else s
    return w

if __name__ == '__main__':
    chk, bad = '--check' in sys.argv, []
    main = lambda x: x.split('<main', 1)[-1].split('</main>')[0]
    for f, s in want().items():
        p = R / f; cur = p.read_text(encoding='utf-8') if p.exists() else ''
        igual = main(cur) == main(s) and 'noindex' not in cur.split('</head>')[0] if f in FAM.values() and cur else cur == s
        if igual: continue
        if chk: bad.append(f'{f}: distinto de lo que genera el script')
        else: p.write_text(s, encoding='utf-8')
    for t in P:
        f = t['fam'][t['lang']]
        for x, _ in t['more']:
            if not (R / f).parent.joinpath(x).exists(): bad.append(f'{f}: enlace roto {x}')
        for x in re.findall(r'href="([^"]+\.html)"', json.dumps(t, ensure_ascii=False).replace('\\"', '"')):
            if not (R / f).parent.joinpath(x).exists(): bad.append(f'{f}: enlace roto {x}')
        if len(t['title']) > 70 or len(t['desc']) > 165: bad.append(f'{f}: título {len(t["title"])} o descripción {len(t["desc"])} larga')
    for f, l in {'index.html': 'en', 'saona-island.html': 'en', 'es/index.html': 'es', 'es/saona-island.html': 'es'}.items():  # 31-dic: enlace desde portada y Saona
        if f'href="{FAM[l].split("/")[-1]}"' not in (R / f).read_text(encoding='utf-8'): bad.append(f'{f}: sin enlace a la comparación')
    if bad: print('\n'.join(bad)); sys.exit(1)
    print('OK comparación de excursiones a Saona y preguntas de parque y grupo')
