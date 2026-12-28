#!/usr/bin/env python3
"""28-dic: lo que esperaba a que acabara la medición del #315 en la página de Saona y la de precio (7 idiomas).

saona-island: hora por hotel con enlace a su página, qué días sale (fila y pregunta con fecha, también en FAQPage), "¿vas mañana?" hasta las 4 AM
en los 5 idiomas que decían "reserva esta noche" y, en EN/ES, tabla clásica / VIP. saona-island-price: el mínimo de 4 es solo de Cap Cana
(Uvero Alto desde 2) y la fila de Macao dice que el Hard Rock es precio normal. Horas y precios salen de la página de cada hotel; el grupo de la
clásica no lleva número (Carlos 12-dic). El número de opiniones no se pone (11, leído 28-dic): decide Carlos cuando haya más.
Medir 11-ene: Google saona-island 28 d (base 28-dic EN 77 impr. pos. 38; FR 78 / 43,5; ES 42 / 48,2).
Uso: python3 tools/saona_pagina_28dic.py [--check]"""
import html, json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from tabla_hoteles_24dic import H
R = pathlib.Path(__file__).resolve().parent.parent
LD = re.compile(r'(<script type="application/ld\+json">)(.*?)(</script>)', re.S)
A, Z = '<!--sa28-->', '<!--/sa28-->'
# resumen de la tabla, columnas, nota, fila "días", respuesta de días, pregunta, respuesta, "¿vas mañana?" (None: ya está bien)
T = {
 'en': ('See the pickup time at your hotel ({n} hotels)', 'Hotel', 'Pickup', 'Adult', 'Times are approximate; we confirm the exact one on WhatsApp the day before.',
   'Days', 'Every day except December 25, 2026 and January 1, 2027', 'Which days does the Saona Island tour run?',
   'Every day except December 25, 2026 and January 1, 2027 (checked on December 28, 2026). It costs $75 per adult with pickup at your hotel between 6:20 and 8:10 AM and return around 6:00 PM. You can book online until 4:00 AM on the day of the tour.', None),
 'es': ('Mira la hora de recogida en tu hotel ({n} hoteles)', 'Hotel', 'Recogida', 'Adulto', 'Las horas son aproximadas; la exacta te la confirmamos por WhatsApp el día antes.',
   'Días', 'Todos los días menos el 25 de diciembre de 2026 y el 1 de enero de 2027', '¿Qué días sale la excursión a Isla Saona?',
   'Todos los días menos el 25 de diciembre de 2026 y el 1 de enero de 2027 (revisado el 28 de diciembre de 2026). Cuesta $75 por adulto con recogida en tu hotel entre las 6:20 y las 8:10 AM y regreso sobre las 6:00 PM. Puedes reservar en línea hasta las 4:00 AM del mismo día del tour.', None),
 'fr': ('Voir l’heure de prise en charge à votre hôtel ({n} hôtels)', 'Hôtel', 'Prise en charge', 'Adulte', 'Les heures sont approximatives ; nous confirmons l’heure exacte sur WhatsApp la veille.',
   'Jours', 'Tous les jours sauf le 25 décembre 2026 et le 1er janvier 2027', 'Quels jours part l’excursion à l’île Saona ?',
   'Tous les jours sauf le 25 décembre 2026 et le 1er janvier 2027 (vérifié le 28 décembre 2026). Elle coûte $75 par adulte avec prise en charge à votre hôtel entre 6 h 20 et 8 h 10 et retour vers 18 h. Vous pouvez réserver en ligne jusqu’à 4 h (heure de Punta Cana) le jour même.',
   'Vous y allez demain ? Réservez en ligne jusqu’à 4 h (heure de Punta Cana) le jour même et voyez votre heure de prise en charge avant de payer.'),
 'de': ('Abholzeit an Ihrem Hotel ansehen ({n} Hotels)', 'Hotel', 'Abholung', 'Preis', 'Die Zeiten sind ungefähr; die genaue Zeit bestätigen wir am Vortag per WhatsApp.',
   'Tage', 'Jeden Tag außer am 25. Dezember 2026 und 1. Januar 2027', 'An welchen Tagen findet der Ausflug zur Insel Saona statt?',
   'Jeden Tag außer am 25. Dezember 2026 und 1. Januar 2027 (geprüft am 28. Dezember 2026). Er kostet $75 pro Erwachsenem mit Abholung an Ihrem Hotel zwischen 6:20 und 8:10 Uhr und Rückkehr gegen 18 Uhr. Online buchen können Sie bis 4:00 Uhr (Ortszeit Punta Cana) am Tag des Ausflugs.',
   'Morgen schon? Online buchen bis 4:00 Uhr (Ortszeit Punta Cana) am Tag des Ausflugs; Ihre Abholzeit sehen Sie vor dem Bezahlen.'),
 'pt': ('Veja o horário de busca no seu hotel ({n} hotéis)', 'Hotel', 'Busca', 'Adulto', 'Os horários são aproximados; confirmamos o exato no WhatsApp na véspera.',
   'Dias', 'Todos os dias, exceto 25 de dezembro de 2026 e 1º de janeiro de 2027', 'Em quais dias sai o passeio à Ilha Saona?',
   'Todos os dias, exceto 25 de dezembro de 2026 e 1º de janeiro de 2027 (verificado em 28 de dezembro de 2026). Custa $75 por adulto com busca no seu hotel entre 6h20 e 8h10 e volta por volta das 18h. Você pode reservar online até as 4h (horário de Punta Cana) do próprio dia.',
   'Vai amanhã? Reserve online até as 4h (horário de Punta Cana) do próprio dia e veja seu horário de busca antes de pagar.'),
 'it': ('Vedi l’orario di prelievo al tuo hotel ({n} hotel)', 'Hotel', 'Prelievo', 'Adulto', 'Gli orari sono approssimativi; quello esatto lo confermiamo su WhatsApp il giorno prima.',
   'Giorni', 'Tutti i giorni tranne il 25 dicembre 2026 e il 1º gennaio 2027', 'In quali giorni parte l’escursione all’Isola Saona?',
   'Tutti i giorni tranne il 25 dicembre 2026 e il 1º gennaio 2027 (verificato il 28 dicembre 2026). Costa $75 per adulto con prelievo al tuo hotel tra le 6:20 e le 8:10 e rientro verso le 18:00. Puoi prenotare online fino alle 4:00 (ora di Punta Cana) del giorno stesso.',
   'Ci vai domani? Prenota online fino alle 4:00 (ora di Punta Cana) del giorno stesso e vedi il tuo orario di prelievo prima di pagare.'),
 'pl': ('Sprawdź godzinę odbioru z Twojego hotelu ({n} hoteli)', 'Hotel', 'Odbiór', 'Dorosły', 'Godziny są przybliżone; dokładną potwierdzamy na WhatsAppie dzień wcześniej.',
   'Dni', 'Codziennie oprócz 25 grudnia 2026 i 1 stycznia 2027', 'W jakie dni odbywa się wycieczka na wyspę Saona?',
   'Codziennie oprócz 25 grudnia 2026 i 1 stycznia 2027 (sprawdzono 28 grudnia 2026). Kosztuje $75 za osobę dorosłą, z odbiorem z hotelu między 6:20 a 8:10 i powrotem około 18:00. Możesz zarezerwować online do 4:00 (czasu Punta Cana) w dniu wycieczki.',
   'Jedziesz jutro? Zarezerwuj online do 4:00 (czasu Punta Cana) w dniu wycieczki i zobacz godzinę odbioru przed płatnością.'),
}
FECHAS = {'en': ('saona-island-dates.html', 'See every date'), 'es': ('isla-saona-fechas.html', 'Ver todas las fechas')}
VIP = {  # mismos datos que la tabla de saona-vip.html
 'en': ('Classic or VIP: which Saona tour?', 'Classic', 'VIP', [('Adult', '$75', '$120'), ('Child 5–8', '$37.50', '$60'), ('Boat', 'Catamaran out, motor catamaran back', 'Speedboat all day'),
   ('Group', 'Shared, always below the boat’s capacity', 'About 18 people'), ('Stops', 'Natural pool and 1 beach', 'Natural pool and 4 beaches'), ('Drinks', 'Rum, soft drinks, water', 'Rum, beer, soft drinks, cocktails')],
   'Prices from Punta Cana and Bávaro hotels.', 'See dates for Saona VIP'),
 'es': ('Clásica o VIP: ¿cuál Saona te conviene?', 'Clásica', 'VIP', [('Adulto', '$75', '$120'), ('Niño 5–8', '$37.50', '$60'), ('Barco', 'Catamarán de ida, motomarán de vuelta', 'Lancha todo el día'),
   ('Grupo', 'Compartido, siempre por debajo de la capacidad del barco', 'Unas 18 personas'), ('Paradas', 'Piscina natural y 1 playa', 'Piscina natural y 4 playas'), ('Bebidas', 'Ron, refrescos, agua', 'Ron, cerveza, refrescos, cócteles')],
   'Precios desde hoteles de Punta Cana y Bávaro.', 'Ver fechas de Saona VIP')}
MIN4 = {  # respuesta visible de la página de precio, y la fila de Macao
 'en': (', with a minimum of 4 people.', ', minimum 4 in Cap Cana, from 2 in Uvero Alto.'), 'fr': (', avec un minimum de 4 personnes.', ', minimum 4 à Cap Cana, dès 2 à Uvero Alto.'),
 'de': (', bei mindestens 4 Personen.', ', mindestens 4 in Cap Cana, ab 2 in Uvero Alto.'), 'it': (', con un minimo di 4 persone.', ', minimo 4 a Cap Cana, da 2 a Uvero Alto.'),
 'pt': (', com mínimo de 4 pessoas.', ', mínimo 4 em Cap Cana, a partir de 2 em Uvero Alto.'), 'pl': (', przy minimum 4 osobach.', ', minimum 4 w Cap Cana, od 2 w Uvero Alto.')}
MACAO = ('<tr><th scope="row">Macao</th>', '<tr><th scope="row">Macao (Hard Rock: $75)</th>')
MAL = re.compile(r'with a minimum of 4|avec un minimum de 4|bei mindestens 4|con un minimo di 4|com mínimo de 4|przy minimum 4')
e = lambda x: html.escape(x, quote=False)


def hoteles(l):
    d, pre = (R, 'saona-island-from-') if l == 'en' else (R / l, 'isla-saona-desde-' if l == 'es' else 'saona-island-from-')
    rows = []
    for sl in H:
        p = d / f'{pre}{sl}.html'
        if not p.exists(): continue
        c = re.findall(r'<tr><th scope="row">[^<]*</th><td>([^<]*)', p.read_text(encoding='utf-8'))
        hora = next((x for x in c if re.match(r'\d{1,2}(:| ?h ?)\d\d', x)), None); pr = next((x for x in c if re.match(r'\$\d+', x)), None)
        if hora and pr: rows.append(f'<tr><th scope="row"><a href="{p.name}">{c[0]}</a></th><td class="tm">{hora}</td><td>{pr}</td></tr>')
    t = T[l]
    return len(rows), (f'{A}<details class="cmp" style="margin-top:1rem"><summary style="cursor:pointer;font-weight:700;padding:.6rem 0">{t[0].format(n=len(rows))}</summary><div class="tbl"><table><thead><tr>'
        f'<th scope="col">{t[1]}</th><th scope="col">{t[2]}</th><th scope="col">{t[3]}</th></tr></thead><tbody>{"".join(rows)}</tbody></table></div><p style="margin-top:.6rem">{t[4]}</p></details>{Z}')


def saona(l, s):
    t = T[l]; s = re.sub(re.escape(A) + '.*?' + re.escape(Z), '', s, flags=re.S)
    i = s.index('id="pickup"'); j = s.index('</section>', i); s = s[:j] + hoteles(l)[1] + s[j:]
    i = s.index('id="facts"'); j = s.index('</tr>', s.index('6:20', s.index('<tbody>', i))) + 5   # después de "Duración"
    k = FECHAS.get(l); s = s[:j] + f'{A}<tr><th scope="row">{t[5]}</th><td>{e(t[6])}{f""". <a href="{k[0]}">{k[1]}</a>""" if k else ""}</td></tr>{Z}' + s[j:]
    if l in VIP:
        h2, a, b, filas, nota, btn = VIP[l]; j = s.index('</table></div>', s.index('id="facts"')) + 14
        s = s[:j] + (f'{A}<h3 style="margin:1.4rem 0 .6rem">{h2}</h3><div class="tbl"><table><thead><tr><th scope="col"></th><th scope="col">{a}</th><th scope="col">{b}</th></tr></thead><tbody>'
            + ''.join(f'<tr><th scope="row">{x}</th><td>{y}</td><td>{z}</td></tr>' for x, y, z in filas) + f'</tbody></table></div><p style="margin-top:.6rem">{nota} <a href="saona-vip.html">{btn}</a></p>{Z}') + s[j:]
    s = re.sub(r'(<div class="faq">(?:<p class="faq-more">.*?</p>)?)', lambda m: m.group(1) + f'{A}<details><summary>{e(t[7])}</summary><p>{e(t[8])}</p></details>{Z}', s, count=1, flags=re.S)
    if t[9]: s = re.sub(r'<p class="v2-tom">.*?</p>', f'<p class="v2-tom">{e(t[9])}</p>', s, flags=re.S)
    def ld(m):
        d = json.loads(m.group(2))
        for x in d.get('@graph', [d]) if isinstance(d, dict) else d:
            if x.get('@type') == 'FAQPage' and t[7] not in [q['name'] for q in x['mainEntity']]:
                x['mainEntity'].insert(0, {'@type': 'Question', 'name': t[7], 'acceptedAnswer': {'@type': 'Answer', 'text': t[8]}})
                return m.group(1) + json.dumps(d, ensure_ascii=False) + m.group(3)
        return m.group(0)
    return LD.sub(ld, s)


def precio(l, s):
    if l in MIN4: s = s.replace(*MIN4[l])
    return s.replace(*MACAO)


if __name__ == '__main__':
    chk, bad = '--check' in sys.argv, []
    for l in T:
        d = '' if l == 'en' else l + '/'
        for f, fn in ((d + 'saona-island.html', saona), (d + ('isla-saona-precio.html' if l == 'es' else 'saona-island-price.html'), precio)):
            p = R / f; s = p.read_text(encoding='utf-8'); x = fn(l, s)
            if fn is saona and (hoteles(l)[0] < 28 or T[l][8] not in x or x.count(T[l][7]) != 2): bad.append(f'{f}: {hoteles(l)[0]} hoteles, {x.count(T[l][7])} preguntas')
            if fn is precio and (MAL.search(x) or MACAO[1] not in x): bad.append(f + ': mínimo de 4 en Uvero Alto o Hard Rock sin precio normal')
            if x != s:
                if chk: bad.append(f + ': desactualizada')
                else: p.write_text(x, encoding='utf-8'); print('✎', f)
    if bad: sys.exit('MAL ' + '\n'.join(bad))
    print('OK página de Saona y de precio, 7 idiomas')
