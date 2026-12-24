#!/usr/bin/env python3
"""23-dic (hilo "Conseguir más grupos como el de Sarah"): lo que cerró el grupo de Sarah fue que cada persona paga lo suyo en una
página privada y la organizadora no cobra a nadie. Las 12 páginas de grupos decían lo contrario ("paga un organizador").
Además crea punta-cana-reading-week-party-boat.html (EN): Sarah viajaba en la reading week de Canadá y ninguna página la nombraba.
Fechas verificadas el 23-dic en Waterloo, Carleton, Queen's, U of T Mississauga, McGill y Concordia (webs oficiales).
Uso: python3 tools/grupos_cada_uno_paga_23dic.py [--check]"""
import json, pathlib, re, sys
R = pathlib.Path(__file__).resolve().parent.parent
PB = {'en': ['punta-cana-party-boat-large-groups.html', 'punta-cana-spring-break-party-boat.html', 'punta-cana-wedding-group-party-boat.html'],
      'es': ['es/party-boat-grupos-grandes-punta-cana.html', 'es/spring-break-party-boat-punta-cana.html', 'es/party-boat-boda-punta-cana.html']}
EX = {'en': ['punta-cana-group-excursions.html', 'punta-cana-wedding-guest-excursions.html', 'punta-cana-spring-break-excursions.html'],
      'es': ['es/excursiones-para-grupos-punta-cana.html', 'es/excursiones-para-invitados-de-boda-punta-cana.html', 'es/excursiones-spring-break-punta-cana.html']}
LI = {'en': '<li><b>Nobody collects money:</b> for 30 or more we set up a private page for your group. Each person pays their own spot by card on Stripe (Apple Pay, Google Pay) and the organizer sees who has booked. One person can also pay for everyone. No deposit, no cash. <a href="/group-demo.html">See an example page</a>.</li>',
      'es': '<li><b>Nadie tiene que cobrarle a nadie:</b> con 30 o más hacemos una página privada para tu grupo. Cada persona paga lo suyo con tarjeta en Stripe (Apple Pay, Google Pay) y el organizador ve quién ya reservó. También puede pagar una sola persona por todos. Sin depósito ni efectivo. <a href="/group-demo.html">Ver una página de ejemplo</a>.</li>'}
DEP = {'en': "No deposit and no cash. Each person can pay their own spot, or one person pays the total, by card on Stripe's secure page (Apple Pay and Google Pay work). Tickets arrive by email and WhatsApp.",
       'es': 'No hay depósito ni efectivo. Cada persona puede pagar lo suyo, o una sola paga el total, con tarjeta en la página segura de Stripe (Apple Pay y Google Pay funcionan). Los tickets llegan por correo y WhatsApp.'}
REP = {'en': [
    ('<li><b>One organizer pays</b> by card on Stripe (Apple Pay, Google Pay). No deposit, no cash. Tickets by email and WhatsApp.</li>', LI['en']),
    ('<li><b>One organizer pays</b> by card on Stripe (Apple Pay, Google Pay), or each person books online. No deposit, no cash.</li>', LI['en']),
    ('Yes. Anyone can book their own spot online at $65. The group price is for one booking of 30 or more paid by one organizer.',
     'Yes. For groups of 30 or more we set up a private page at your group price: each person picks their hotel, pays their own spot by card and gets their own ticket, and the organizer sees who has booked. In smaller groups, everyone can book online at $65.'),
    ("No deposit and no cash. One person pays the total by card on Stripe's secure page (Apple Pay and Google Pay work), and the tickets arrive by email and WhatsApp.", DEP['en']),
    ("No deposit and no cash. One organizer pays the total by card on Stripe's secure page (Apple Pay and Google Pay work), or each person books their own spot online at the public price. Tickets arrive by email and WhatsApp.", DEP['en'])],
  'es': [
    ('<li><b>Paga un organizador</b> con tarjeta en Stripe (Apple Pay, Google Pay). Sin depósito ni efectivo. Tickets por correo y WhatsApp.</li>', LI['es']),
    ('<li><b>Paga un organizador</b> con tarjeta en Stripe (Apple Pay, Google Pay), o cada persona reserva en línea. Sin depósito ni efectivo.</li>', LI['es']),
    ('Sí. Cualquiera puede reservar su lugar en línea a $65. El precio de grupo es para una reserva de 30 o más que paga un organizador.',
     'Sí. Con 30 o más hacemos una página privada con el precio de tu grupo: cada persona elige su hotel, paga lo suyo con tarjeta y recibe su propio ticket, y el organizador ve quién ya reservó. En grupos más pequeños, cada uno puede reservar en línea a $65.'),
    ('No hay depósito ni efectivo. Una persona paga el total con tarjeta en la página segura de Stripe (Apple Pay y Google Pay funcionan) y los tickets llegan por correo y WhatsApp.', DEP['es']),
    ('No hay depósito ni efectivo. Un organizador paga el total con tarjeta en la página segura de Stripe (Apple Pay y Google Pay funcionan), o cada persona reserva su lugar en línea al precio público. Los tickets llegan por correo y WhatsApp.', DEP['es'])]}
# Primera pantalla: la frase que cierra va arriba, junto al precio de grupo.
TOP = {'en': [('Groups of <b>30 or more</b> get a <b>special group price</b>', 'Groups of <b>30 or more</b> get a <b>special group price</b> and a private page where <b>each person pays their own spot</b>'),
              ('guests there is a <b>special group price</b>', 'guests there is a <b>special group price</b> and a private page where <b>each guest pays their own spot</b>')],
       'es': [('Los grupos de <b>30 o más</b> tienen <b>precio especial</b>', 'Los grupos de <b>30 o más</b> tienen <b>precio especial</b>, una página privada donde <b>cada persona paga lo suyo</b>,'),
              ('Los grupos de <b>30 o más</b> tienen <b>precio especial de grupo</b> en cualquier tour', 'Los grupos de <b>30 o más</b> tienen <b>precio especial de grupo</b> en cualquier tour y una página privada donde <b>cada persona paga lo suyo</b>'),
              ('invitados hay <b>precio especial de grupo</b>', 'invitados hay <b>precio especial de grupo</b>, una página privada donde <b>cada invitado paga lo suyo</b>')]}
TOPNEED = {'en': 'pays their own spot</b>', 'es': 'paga lo suyo</b>'}
def esc(t): return json.dumps(t)[1:-1]
def sub(s, a, b):
    s = s.replace(a, b)
    return s.replace(esc(a), esc(b)) if esc(a) != a else s

NEW = 'punta-cana-reading-week-party-boat.html'
SRC = 'punta-cana-spring-break-party-boat.html'
U = 'https://excursionspuntacana.net/'
T = 'Reading week 2027 in Punta Cana: party boat for student groups'
D = 'Reading week in Punta Cana with friends? Party boat for student groups: $65 per person, from $55 for 30+, 18+, open bar, pickup at each resort, and each person pays their own spot.'
FAQ_NEW = [
  ('When is reading week 2027 in Canada?', 'Most universities in Ontario are off February 15 to 19, 2027 (Waterloo lists February 13 to 21). McGill is off March 1 to 5 and Concordia March 1 to 7. Check your own school calendar before you book.'),
  ('Do I have to collect the money from my friends?', 'No. For groups of 30 or more we set up a private page for your group. You share one link, each person pays their own spot by card and gets their own ticket, and you see who has booked.'),
  ('Does the organizer get anything?', 'Yes. For every 20 people in your group who pay, one spot is free for the organizer. It applies to group bookings with a private group page.'),
  ('Do you pick up student groups at Riu Republica, Occidental Caribe and Occidental Punta Cana?', 'Yes, and also at Barcelo Bavaro Palace, Majestic Colonial and the other Bavaro and Punta Cana resorts. If your group is split, each resort gets its own pickup. The pickup point and time are confirmed before the trip.'),
  ('We do not know yet how many we are. Can we start now?', 'Yes. Send us your dates, your resorts and a rough number. People can book on the group page as they decide, while there is space on the boat.')]
def build():
    s = (R / SRC).read_text(encoding='utf-8')
    old_t = re.search(r'<title>(.*?)</title>', s).group(1)
    old_d = re.search(r'<meta name="description" content="(.*?)">', s).group(1)
    s = re.sub(r'<link rel="alternate" hreflang="[^"]+" href="[^"]+">', '', s)
    s = s.replace(old_d, D).replace(old_t, T).replace(U + SRC, U + NEW)
    m = re.search(r'(<script type="application/ld\+json">)(.*?)(</script>)', s, re.S)
    ld = json.loads(m.group(2))
    vis = ''
    for g in ld['@graph']:
        if g['@type'] == 'FAQPage':
            g['mainEntity'] = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in FAQ_NEW] + \
                [q for q in g['mainEntity'] if q['name'] != 'Which week is best for a spring break group?']
            vis = ''.join('<details><summary>%s</summary><p>%s</p></details>' % (q['name'], q['acceptedAnswer']['text']) for q in g['mainEntity'])
        if g['@type'] == 'BreadcrumbList': g['itemListElement'][-1]['name'] = 'Reading week groups'
    s = s[:m.start(2)] + json.dumps(ld, ensure_ascii=False) + s[m.end(2):]
    s = re.sub(r'<div class="faq">.*?</details></div>', lambda _: '<div class="faq">' + vis + '</div>', s, flags=re.S)
    s = s.replace('<span>Spring break groups</span>', '<span>Reading week groups</span>').replace('Party boat · spring break groups', 'Party boat · reading week groups')
    s = re.sub(r'<h1>.*?</h1>', '<h1>Reading week 2027 in Punta Cana: the party boat for your group</h1>', s)
    s = re.sub(r'<p class="intro big">.*?</p>', '<p class="intro big">Going to Punta Cana for reading week with a group of friends? The hip hop party boat is <b>$65 per person</b>, and <b>from $55 per person for groups of 30 or more</b>, with an <b>open bar of local drinks</b>, a swim stop and <b>pickup at each of your resorts</b>. <b>Each person pays their own spot</b> on a private page for your group, so nobody collects money. <b>18+</b>. Free cancellation up to 24 hours before.</p>', s, flags=re.S)
    s = s.replace('Hi!%20Spring%20break%20group', 'Hi!%20Reading%20week%20group')
    tbl = ('<h2>Reading week dates 2027</h2><div class="art-tbl"><table><thead><tr><th scope="col">University</th><th scope="col">Winter break 2027</th></tr></thead><tbody>'
           + ''.join('<tr><th scope="row">%s</th><td>%s</td></tr>' % r for r in [
             ('Waterloo', 'Feb 13 to 21'), ("Queen's", 'Feb 15 to 19'), ('Carleton', 'Feb 15 to 19'), ('Toronto (Mississauga)', 'Feb 15 to 19'), ('McGill', 'Mar 1 to 5'), ('Concordia', 'Mar 1 to 7')])
           + '</tbody></table></div><p>Dates from each university calendar, checked on December 23, 2026. Other schools: check your own calendar.</p>')
    s = s.replace('<h2>How it works for your group</h2>', tbl + '<h2>How it works for your group</h2>', 1)
    s = s.replace('<h2>More for groups</h2><ul class="art-links">', '<h2>More for groups</h2><ul class="art-links"><li><a href="%s">Spring break party boat for college groups</a></li>' % SRC, 1)
    s = s.replace(' Tips are not included.', '')  # regla 14-dic: no mencionar propinas
    return s.replace('Prices checked on December 9, 2026.', 'Prices checked on December 23, 2026.')

LINK = '<li><a href="%s">Reading week 2027 party boat for student groups</a></li>' % NEW
def run(check):
    bad = []
    for grp in (PB, EX):
        for lang, files in grp.items():
            for f in files:
                p = R / f; s = p.read_text(encoding='utf-8')
                if not check:
                    for a, b in REP[lang]: s = sub(s, a, b)
                    if TOPNEED[lang] not in s.split('top-cta')[0]:
                        for a, b in TOP[lang]: s = s.replace(a, b, 1)
                    if lang == 'en' and NEW not in s:
                        s = s.replace('<ul class="art-links">', '<ul class="art-links">' + LINK, 1)
                    p.write_text(s, encoding='utf-8')
                if LI[lang] not in s: bad.append(f + ' no dice que cada uno paga lo suyo')
                if TOPNEED[lang] not in s.split('top-cta')[0]: bad.append(f + ' no lo dice en la primera pantalla')
                if DEP[lang] not in s: bad.append(f + ' FAQ de depósito vieja')
                for a, b in REP[lang]:
                    if a in s or esc(a) in s: bad.append(f + ' aún dice: ' + a[:70])
                for j in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S): json.loads(j)
    if not check:
        (R / NEW).write_text(build(), encoding='utf-8')
        sm = (R / 'sitemap.xml').read_text(encoding='utf-8')
        if NEW not in sm:
            (R / 'sitemap.xml').write_text(sm.replace('</urlset>', '<url><loc>%s%s</loc><lastmod>2026-12-23</lastmod></url>\n</urlset>' % (U, NEW)), encoding='utf-8')
        for n in ('indexables-lock.txt', 'sitemap-lock.txt'):
            q = R / 'tools' / n; t = q.read_text(encoding='utf-8')
            if NEW not in t: q.write_text(t.rstrip('\n') + '\n' + NEW + '\n', encoding='utf-8')
        q = R / 'llms.txt'; t = q.read_text(encoding='utf-8')
        if NEW not in t:
            a = '- [Party boat in Punta Cana for large groups'
            q.write_text(t.replace(a, '- [Reading week 2027 party boat in Punta Cana for Canadian student groups: $65 per person, from $55 for 30+, 18+, pickup at each resort, each person pays their own spot on a private group page](%s%s)\n' % (U, NEW) + a, 1), encoding='utf-8')
    n = (R / NEW).read_text(encoding='utf-8')
    for need in ('$65 per person', 'from $55 per person', 'Feb 15 to 19', LI['en'], '<link rel="canonical" href="%s%s">' % (U, NEW)):
        if need not in n: bad.append(NEW + ' sin: ' + need[:60])
    if re.search(r'\$50(?![\d,.])', n): bad.append(NEW + ' publica $50 (no aprobado)')
    print('\n'.join(bad) or 'OK grupos: cada persona paga lo suyo (12 páginas) + página de reading week')
    return bad
if __name__ == '__main__': sys.exit(1 if run('--check' in sys.argv) else 0)
