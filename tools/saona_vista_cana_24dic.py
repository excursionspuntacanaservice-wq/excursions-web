#!/usr/bin/env python3
"""24-dic: "Saona desde Vista Cana" EN+ES. En diciembre preguntaron o compraron desde Vista Cana y no había página.
El proveedor recoge en la entrada principal del residencial, hacia las 7:45 AM (confirmado el 23-dic para uno). Como es un solo
caso, la hora va como aproximada y nunca en el título. Usa build() de la página de Airbnb. Idempotente. --check = prueba en CI.
"""
import importlib.util, pathlib, re, subprocess, sys

R = pathlib.Path(__file__).resolve().parent.parent
_s = importlib.util.spec_from_file_location('ab', R / 'tools/airbnb_los_corales_19dic.py')
A = importlib.util.module_from_spec(_s); _s.loader.exec_module(A)
EN, ES = 'saona-from-vista-cana.html', 'es/isla-saona-desde-vista-cana.html'
T = {
 'en': dict(src='saona-from-airbnb.html', out=EN, lang='en', home='Home', saona='Saona Island',
   title='Saona Island from Vista Cana: Pickup at Your Residence Gate, $75',
   desc='Staying in Vista Cana, Punta Cana? We pick you up for Saona Island at the main gate of your residence, around 7:45 AM. $75 per adult, pay by card, free cancellation up to 24 h.',
   crumb='From Vista Cana', kick='Saona Island · Vista Cana',
   h1='Saona Island from Vista Cana: pickup, time and price',
   intro='Yes, we pick up in <b>Vista Cana</b>. For Saona Island the pickup is at the <b>main gate of your residence</b> (for example BA-LUX or Tropics Golf Suites), at <b>around 7:45 AM</b>. We confirm the exact time on WhatsApp the evening before. Price: <b>$75 per adult</b>, $37.50 for kids 5 to 8, ages 0 to 4 free. Pay by card on Stripe; free cancellation up to 24 hours before.',
   tmrw='<b>Going tomorrow?</b> Yes, $75 per adult. You can book and pay online until 4:00 AM Punta Cana time on the day of the tour. Your ticket arrives by email and WhatsApp right after you pay.',
   btn='Book Saona Island · $75', h2='Your pickup from Vista Cana',
   rows=[('Where you stay', 'Villa, apartment or Airbnb in Vista Cana'), ('Pickup spot', 'Main gate of your residence'), ('Approx. pickup', 'Around 7:45 AM; exact time confirmed on WhatsApp the evening before'), ('Back', 'around 6:00 PM'), ('Price per adult', '$75'), ('Kids', 'Ages 5 to 8: $37.50 · 0 to 4: free'), ('Payment', 'Card, in US dollars, on Stripe. No cash.'), ('Cancellation', 'Free up to 24 hours before')],
   other_h='What to write when you book', other='Write the name of your residence, the street and the villa or apartment number, for example “BA-LUX, Vista Cana”. If your residence has more than one gate, the pickup is at the main one. Questions? WhatsApp +1 (829) 962-1705. Staying somewhere else? See <a href="saona-from-airbnb.html">Saona Island from any Airbnb in Punta Cana or Bávaro</a>.',
   faq=[('Can I book Saona Island for tomorrow from Vista Cana?', 'Yes, $75 per adult. You can book and pay online until 4:00 AM Punta Cana time on the day of the tour; pickup at the main gate of your residence, around 7:45 AM. The ticket arrives by email and WhatsApp right after you pay.'),
        ('Do you pick up in Vista Cana for Saona Island?', 'Yes. The pickup is at the main gate of your residence in Vista Cana, around 7:45 AM. We confirm the exact time on WhatsApp the evening before. $75 per adult, $37.50 for kids 5 to 8, free under 5.'),
        ('My residence has two gates. Which one is the pickup?', 'The main gate. Please be there 10 minutes early.'),
        ('Do I pay more because I am in Vista Cana?', 'No. Vista Cana has the same price as Bávaro and Punta Cana: $75 per adult.')]),
 'es': dict(src='es/saona-desde-airbnb.html', out=ES, lang='es', home='Inicio', saona='Isla Saona',
   title='Isla Saona desde Vista Cana: recogida en la entrada de tu residencial, $75',
   desc='¿Te alojas en Vista Cana, Punta Cana? Te recogemos para Isla Saona en la entrada principal de tu residencial, hacia las 7:45 AM. $75 por adulto, pago con tarjeta, cancelación gratis hasta 24 h antes.',
   crumb='Desde Vista Cana', kick='Isla Saona · Vista Cana',
   h1='Isla Saona desde Vista Cana: recogida, hora y precio',
   intro='Sí, recogemos en <b>Vista Cana</b>. Para Isla Saona la recogida es en la <b>entrada principal de tu residencial</b> (por ejemplo BA-LUX o Tropics Golf Suites), <b>hacia las 7:45 AM</b>. La hora exacta te la confirmamos por WhatsApp la noche anterior. Precio: <b>$75 por adulto</b>, $37.50 niños de 5 a 8 años, gratis de 0 a 4. Pagas con tarjeta en Stripe; cancelación gratis hasta 24 horas antes.',
   tmrw='<b>¿Vas mañana?</b> Sí, $75 por adulto. Puedes reservar y pagar en línea hasta las 4:00 AM (hora de Punta Cana) del mismo día del tour. El ticket llega por correo y WhatsApp al pagar.',
   btn='Reservar Isla Saona · $75', h2='Tu recogida desde Vista Cana',
   rows=[('Dónde te alojas', 'Villa, apartamento o Airbnb en Vista Cana'), ('Punto de recogida', 'Entrada principal de tu residencial'), ('Recogida aproximada', 'Hacia las 7:45 AM; hora exacta por WhatsApp la noche anterior'), ('Regreso', 'hacia las 6:00 PM'), ('Precio por adulto', '$75'), ('Niños', 'De 5 a 8 años: $37.50 · 0 a 4: gratis'), ('Pago', 'Tarjeta, en dólares, en Stripe. Sin efectivo.'), ('Cancelación', 'Gratis hasta 24 horas antes')],
   other_h='Qué escribir al reservar', other='Escribe el nombre de tu residencial, la calle y el número de villa o apartamento, por ejemplo «BA-LUX, Vista Cana». Si tu residencial tiene más de una entrada, la recogida es en la principal. ¿Dudas? WhatsApp +1 (829) 962-1705. ¿Te alojas en otro sitio? Mira <a href="saona-desde-airbnb.html">Isla Saona desde cualquier Airbnb en Punta Cana o Bávaro</a>.',
   faq=[('¿Puedo reservar Isla Saona para mañana desde Vista Cana?', 'Sí, $75 por adulto. Puedes reservar y pagar en línea hasta las 4:00 AM (hora de Punta Cana) del mismo día del tour; la recogida es en la entrada principal de tu residencial, hacia las 7:45 AM. El ticket llega por correo y WhatsApp al pagar.'),
        ('¿Recogen en Vista Cana para ir a Isla Saona?', 'Sí. La recogida es en la entrada principal de tu residencial en Vista Cana, hacia las 7:45 AM. La hora exacta te la confirmamos por WhatsApp la noche anterior. $75 por adulto, $37.50 niños de 5 a 8, gratis menores de 5.'),
        ('Mi residencial tiene dos entradas. ¿En cuál me recogen?', 'En la principal. Llega 10 minutos antes, por favor.'),
        ('¿Pago más por estar en Vista Cana?', 'No. Vista Cana tiene el mismo precio que Bávaro y Punta Cana: $75 por adulto.')]),
}
# página que enlaza, marca tras la que va el enlace, enlace
LINKS = [
 ('saona-from-airbnb.html', '<a href="saona-from-airbnb-los-corales.html">See details</a>.</p>', '<p class="airbnb-vc"><b>Vista Cana:</b> pickup at the main gate of your residence, around 7:45 AM. <a href="saona-from-vista-cana.html">See details</a>.</p>'),
 ('es/saona-desde-airbnb.html', '<a href="isla-saona-desde-airbnb-los-corales.html">Ver detalles</a>.</p>', '<p class="airbnb-vc"><b>Vista Cana:</b> recogida en la entrada principal de tu residencial, hacia las 7:45 AM. <a href="isla-saona-desde-vista-cana.html">Ver detalles</a>.</p>'),
 ('saona-island-pickup-by-hotel.html', '<li><a href="saona-from-airbnb.html">Saona Island from an Airbnb</a></li>', '<li><a href="saona-from-vista-cana.html">Saona Island from Vista Cana</a></li>'),
 ('es/isla-saona-recogida-por-hotel.html', '<li><a href="saona-desde-airbnb.html">Isla Saona desde un Airbnb</a></li>', '<li><a href="isla-saona-desde-vista-cana.html">Isla Saona desde Vista Cana</a></li>'),
]
LL = {EN: 'Saona Island from Vista Cana: pickup at the main gate of your residence around 7:45 AM (exact time on WhatsApp the evening before), $75 per adult',
      ES: 'Isla Saona desde Vista Cana: recogida en la entrada principal de tu residencial hacia las 7:45 AM (hora exacta por WhatsApp la noche anterior), $75 por adulto'}


def lee(f): return (R / f).read_text(encoding='utf-8')


def check():
    bad = []
    for c in T.values():
        f = c['out']
        if not (R / f).exists(): bad.append(f + ' no existe'); continue
        s = lee(f); main = s[s.index('<main'):s.index('</main>')]
        t = re.search(r'<title>([^<]*)', s).group(1)
        if re.search(r'\d:\d\d', t): bad.append(f + ': hora en el título (es un solo caso)')
        for need in ('Vista Cana', '$75', '$37.50', '7:45 AM', 'BA-LUX', 'Tropics Golf Suites', '?hotel=Vista%20Cana#bk-side'):
            if need not in main: bad.append(f'{f} sin {need}')
        if 'noindex' in s.split('</head>')[0]: bad.append(f + ' noindex')
        for g, x in (('sitemap.xml', f'<loc>{A.D}{f}</loc>'), ('llms.txt', f'({A.D}{f})'), ('tools/indexables-lock.txt', f), ('tools/sitemap-lock.txt', f)):
            if x not in lee(g): bad.append(f'{f} fuera de {g}')
    for f, _, l in LINKS:
        if l not in lee(f): bad.append(f + ' no enlaza Vista Cana')
    print('\n'.join(bad) or 'OK Vista Cana: 2 páginas')
    return bad


if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(1 if check() else 0)
    for f, tras, l in LINKS:
        s = lee(f)
        if l not in s:
            assert tras in s, f
            (R / f).write_text(s.replace(tras, tras + l, 1), encoding='utf-8')
    for k, c in T.items():
        A.build(k, T, EN, ES)
        p = R / c['out']; s = p.read_text(encoding='utf-8').replace('2026-12-19', '2026-12-24')
        i, j = s.index('<main'), s.index('</main>')
        m = s[i:j].replace(LINKS[0 if k == 'en' else 1][2], '')
        m = m.replace('href="saona-island.html#bk-side"', 'href="saona-island.html?hotel=Vista%20Cana#bk-side"')
        s = s[:i] + m + s[j:]
        # menú de idiomas: EN y ES van a esta misma página
        s = s.replace('href="/es/saona-desde-airbnb.html"', f'href="/{ES}"').replace('href="/saona-from-airbnb.html?lang=en"', f'href="/{EN}?lang=en"')
        p.write_text(s, encoding='utf-8')
    subprocess.run([sys.executable, str(R / 'tools/vip_junto_a_clasica_24dic.py')], check=True)  # línea de la VIP
    A.sitemap(EN, ES)
    x = lee('sitemap.xml')
    for f in (EN, ES): x = x.replace(f'<loc>{A.D}{f}</loc><lastmod>2026-12-19', f'<loc>{A.D}{f}</loc><lastmod>2026-12-24')
    (R / 'sitemap.xml').write_text(x, encoding='utf-8')
    q = lee('llms.txt')
    for f in (EN, ES):
        if f'({A.D}{f})' not in q:
            k = q.index('## Isla Saona por hotel exacto'); k = q.index('\n- ', k) + 1
            q = q[:k] + f'- [{LL[f]}]({A.D}{f})\n' + q[k:]
    (R / 'llms.txt').write_text(q, encoding='utf-8')
    for g in ('tools/indexables-lock.txt', 'tools/sitemap-lock.txt'):
        ls = lee(g).splitlines()
        (R / g).write_text('\n'.join(ls + [f for f in (EN, ES) if f not in ls]) + '\n', encoding='utf-8')
    sys.exit(1 if check() else 0)
