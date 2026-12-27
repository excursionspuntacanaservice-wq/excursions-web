#!/usr/bin/env python3
"""Snorkel, caballo, ATV y delfines con la primera pantalla de Saona / Party Boat (24-dic, 7 idiomas).

Antes: foto a pantalla completa, sin precio, sin fecha y sin opiniones hasta bajar. Ahora: precio, niños, recogida,
cancelación, fecha + personas con total (snorkel) o botón de fecha (caballo, ATV, delfines), 3 fotos y reseñas de Google.
No toca <title>, <h1>, <h2> existentes ni descripciones (medición #315 hasta el 28-dic).
Además: snorkel y Party Boat dicen que desde Uvero Alto, Cap Cana y Macao cuestan $75 (lo que ya cobra el checkout).

  python3 tools/ficha_v2_24dic.py          aplica (se puede repetir)
  python3 tools/ficha_v2_24dic.py --check  falla si una página perdió la ficha o el precio de zona
"""
import os, re, sys
from urllib.parse import quote

os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LANGS = ['en', 'es', 'fr', 'pt', 'de', 'it', 'pl']
def path(l, slug): return ('' if l == 'en' else l + '/') + slug + '.html'
def rd(p): return open(p, encoding='utf-8').read()

def ic(d): return '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true">' + d + '</svg>'
IC = dict(
    olas=ic('<path d="M3 8.5c1.5 1 3 1 4.5 0s3-1 4.5 0 3 1 4.5 0 3-1 4.5 0M3 13.5c1.5 1 3 1 4.5 0s3-1 4.5 0 3 1 4.5 0 3-1 4.5 0M3 18.5c1.5 1 3 1 4.5 0s3-1 4.5 0 3 1 4.5 0 3-1 4.5 0"/>'),
    barco=ic('<path d="M12 3v12.5M12 4.5l5.5 10H12M12 7l-4.5 7.5H12"/><path d="M3 18.5c1.5 1 3 1 4.5 0s3-1 4.5 0 3 1 4.5 0 3-1 4.5 0"/>'),
    vaso=ic('<path d="M6 4h12l-1.6 16H7.6zM6.6 10h10.8"/>'),
    sol=ic('<path d="M3 18h18M7 18a5 5 0 0 1 10 0M12 5v3M4.6 9.6l2 2M19.4 9.6l-2 2"/>'),
    persona=ic('<circle cx="12" cy="8" r="3.6"/><path d="M5 20a7 7 0 0 1 14 0"/>'),
    pin=ic('<path d="M12 21s-6.5-5.6-6.5-11a6.5 6.5 0 0 1 13 0c0 5.4-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.4"/>'),
)

ZONA = dict(  # (línea del formulario snorkel, línea Party Boat, recogida en la ficha)
    en=('Uvero Alto, Cap Cana &amp; Macao hotels: $75 adult / $37.50 child', 'Uvero Alto, Cap Cana &amp; Macao hotels: $75 per adult', 'Punta Cana &amp; Bávaro · Cap Cana, Uvero Alto &amp; Macao $75'),
    es=('Hoteles de Uvero Alto, Cap Cana y Macao: $75 adulto / $37.50 niño', 'Hoteles de Uvero Alto, Cap Cana y Macao: $75 por adulto', 'Punta Cana y Bávaro · Cap Cana, Uvero Alto y Macao $75'),
    fr=('Hôtels d’Uvero Alto, Cap Cana et Macao : $75 par adulte / $37.50 par enfant', 'Hôtels d’Uvero Alto, Cap Cana et Macao : $75 par adulte', 'Punta Cana et Bávaro · Cap Cana, Uvero Alto et Macao $75'),
    pt=('Hotéis de Uvero Alto, Cap Cana e Macao: $75 adulto / $37.50 criança', 'Hotéis de Uvero Alto, Cap Cana e Macao: $75 por adulto', 'Punta Cana e Bávaro · Cap Cana, Uvero Alto e Macao $75'),
    de=('Hotels in Uvero Alto, Cap Cana und Macao: $75 pro Erwachsenem / $37.50 pro Kind', 'Hotels in Uvero Alto, Cap Cana und Macao: $75 pro Erwachsenem', 'Punta Cana &amp; Bávaro · Cap Cana, Uvero Alto &amp; Macao $75'),
    it=('Hotel di Uvero Alto, Cap Cana e Macao: $75 adulto / $37.50 bambino', 'Hotel di Uvero Alto, Cap Cana e Macao: $75 per adulto', 'Punta Cana e Bávaro · Cap Cana, Uvero Alto e Macao $75'),
    pl=('Hotele w Uvero Alto, Cap Cana i Macao: $75 dorosły / $37.50 dziecko', 'Hotele w Uvero Alto, Cap Cana i Macao: $75 za osobę dorosłą', 'Punta Cana i Bávaro · Cap Cana, Uvero Alto i Macao $75'),
)

# lema corto, mensaje de WhatsApp y 3 cosas que incluye; la 4ª (recogida) sale de la plantilla de cada idioma
SNK = dict(
    en=('Catamaran · reef · natural pool', "Hi! I'd like to book the snorkeling tour", [('Snorkeling on the reef', 'Gear included, first-timers welcome'), ('Open bar on board', 'Beer, rum, sodas and water'), ('Natural pool', 'Waist-deep turquoise water')]),
    es=('Catamarán · arrecife · piscina natural', '¡Hola! Quiero reservar el tour de snorkel', [('Snorkel en el arrecife', 'Equipo incluido, también si es tu primera vez'), ('Barra libre a bordo', 'Cerveza, ron, refrescos y agua'), ('Piscina natural', 'Agua turquesa a la cintura')]),
    fr=('Catamaran · récif · piscine naturelle', 'Bonjour ! Je voudrais réserver la sortie snorkeling', [('Snorkeling sur le récif', 'Matériel inclus, débutants bienvenus'), ('Open bar à bord', 'Bière, rhum, sodas et eau'), ('Piscine naturelle', 'Eau turquoise à hauteur de taille')]),
    pt=('Catamarã · recife · piscina natural', 'Olá! Quero reservar o passeio de snorkel', [('Snorkel no recife', 'Equipamento incluído, mesmo na primeira vez'), ('Open bar a bordo', 'Cerveja, rum, refrigerantes e água'), ('Piscina natural', 'Água turquesa na cintura')]),
    de=('Katamaran · Riff · Naturpool', 'Hallo! Ich möchte die Schnorcheltour buchen', [('Schnorcheln am Riff', 'Ausrüstung inklusive, auch für Anfänger'), ('Open Bar an Bord', 'Bier, Rum, Softdrinks und Wasser'), ('Naturpool', 'Hüfttiefes türkisfarbenes Wasser')]),
    it=('Catamarano · barriera · piscina naturale', 'Ciao! Vorrei prenotare il tour di snorkeling', [('Snorkeling sulla barriera', 'Attrezzatura inclusa, anche per principianti'), ('Open bar a bordo', 'Birra, rum, bibite e acqua'), ('Piscina naturale', 'Acqua turchese fino alla vita')]),
    pl=('Katamaran · rafa · naturalny basen', 'Dzień dobry! Chcę zarezerwować snorkeling', [('Snorkeling na rafie', 'Sprzęt w cenie, także dla początkujących'), ('Open bar na pokładzie', 'Piwo, rum, napoje i woda'), ('Naturalny basen', 'Turkusowa woda do pasa')]),
)
HOR = dict(
    en=('Beach · sunset · countryside', "Hi! I'd like to book the horseback riding", 'Choose your date and ride', [('Sunset ride in Uvero Alto', 'On the beach, 4:00–6:00 PM'), ('Macao Beach ride', 'About 2 hours, 4 departures'), ('No experience needed', 'Guide and helmet included')]),
    es=('Playa · atardecer · campo', '¡Hola! Quiero reservar el paseo a caballo', 'Elige fecha y paseo', [('Atardecer en Uvero Alto', 'En la playa, 4:00–6:00 PM'), ('Paseo a playa Macao', 'Unas 2 horas, 4 salidas'), ('No necesitas experiencia', 'Guía y casco incluidos')]),
    fr=('Plage · coucher du soleil · campagne', 'Bonjour ! Je voudrais réserver la balade à cheval', 'Choisir la date et la balade', [('Coucher du soleil à Uvero Alto', 'Sur la plage, 16 h–18 h'), ('Balade à la plage de Macao', 'Environ 2 heures, 4 départs'), ('Aucune expérience requise', 'Guide et casque inclus')]),
    pt=('Praia · pôr do sol · campo', 'Olá! Quero reservar o passeio a cavalo', 'Escolher data e passeio', [('Pôr do sol em Uvero Alto', 'Na praia, 16h–18h'), ('Passeio à praia de Macao', 'Cerca de 2 horas, 4 saídas'), ('Não precisa de experiência', 'Guia e capacete incluídos')]),
    de=('Strand · Sonnenuntergang · Land', 'Hallo! Ich möchte den Ausritt buchen', 'Datum und Ausritt wählen', [('Sonnenuntergang in Uvero Alto', 'Am Strand, 16–18 Uhr'), ('Ausritt am Macao-Strand', 'Ca. 2 Stunden, 4 Startzeiten'), ('Keine Erfahrung nötig', 'Guide und Helm inklusive')]),
    it=('Spiaggia · tramonto · campagna', 'Ciao! Vorrei prenotare la passeggiata a cavallo', 'Scegli data e passeggiata', [('Tramonto a Uvero Alto', 'Sulla spiaggia, 16:00–18:00'), ('Passeggiata a Macao', 'Circa 2 ore, 4 partenze'), ('Nessuna esperienza richiesta', 'Guida e casco inclusi')]),
    pl=('Plaża · zachód słońca · wieś', 'Dzień dobry! Chcę zarezerwować jazdę konną', 'Wybierz datę i przejażdżkę', [('Zachód słońca w Uvero Alto', 'Na plaży, 16:00–18:00'), ('Przejażdżka na plażę Macao', 'Ok. 2 godziny, 4 wyjazdy'), ('Bez doświadczenia', 'Przewodnik i kask w cenie')]),
)
ATV = dict(
    en=('Mud · cave · countryside', "Hi! I'd like to book the ATV tour", 'Choose your date and ATV', 'You drive your own ATV'),
    es=('Lodo · cueva · campo', '¡Hola! Quiero reservar el ATV', 'Elige fecha y ATV', 'Manejas tu propio ATV'),
    fr=('Boue · grotte · campagne', 'Bonjour ! Je voudrais réserver le quad', 'Choisir la date et le quad', 'Vous conduisez votre quad'),
    pt=('Lama · caverna · campo', 'Olá! Quero reservar o quadriciclo', 'Escolher data e quadriciclo', 'Você dirige o seu quadriciclo'),
    de=('Schlamm · Höhle · Land', 'Hallo! Ich möchte die Quad-Tour buchen', 'Datum und Quad wählen', 'Sie fahren Ihr eigenes Quad'),
    it=('Fango · grotta · campagna', 'Ciao! Vorrei prenotare il tour in quad', 'Scegli data e quad', 'Guidi il tuo quad'),
    pl=('Błoto · jaskinia · wieś', 'Dzień dobry! Chcę zarezerwować quada', 'Wybierz datę i quada', 'Prowadzisz własnego quada'),
)
DLF = dict(  # lema, WhatsApp, botón, línea de pago (todos pagan en línea desde el 27-dic: tools/delfines_directo_27dic.py), 3 datos
    en=('One dolphin · turquoise water', "Hi! I'd like to swim with dolphins", 'Choose your date', 'Pay online, even for tomorrow (until 10 PM). We confirm your exact time and pickup after you pay', [('50 minutes with one dolphin', 'You book Funtastic and get the Explorer program'), ('Swimming is optional', 'You decide on the spot, same experience'), ('Minimum height 1 m', 'Kids go with an adult in the water')]),
    es=('Un delfín · agua turquesa', '¡Hola! Quiero nadar con delfines', 'Elige tu fecha', 'Paga en línea, también para mañana (hasta las 10 PM). La hora exacta y la recogida te las confirmamos después del pago', [('50 minutos con un delfín', 'Reservas Funtastic y recibes el programa Explorer'), ('Nadar es opcional', 'Decides en el momento, mismo trato'), ('Estatura mínima 1 m', 'Los niños van con un adulto en el agua')]),
    fr=('Un dauphin · eau turquoise', 'Bonjour ! Je voudrais nager avec les dauphins', 'Choisir la date', 'Payez en ligne, même pour demain (jusqu’à 22 h). Nous confirmons l’heure exacte et la prise en charge après le paiement', [('50 minutes avec un dauphin', 'Vous réservez Funtastic et recevez le programme Explorer'), ('Nager est facultatif', 'Vous décidez sur place, même expérience'), ('Taille minimale 1 m', 'Les enfants vont dans l’eau avec un adulte')]),
    pt=('Um golfinho · água turquesa', 'Olá! Quero nadar com golfinhos', 'Escolher data', 'Pague online, até para amanhã (até as 22h). Confirmamos o horário exato e a busca depois do pagamento', [('50 minutos com um golfinho', 'Você reserva o Funtastic e recebe o programa Explorer'), ('Nadar é opcional', 'Você decide na hora, mesma experiência'), ('Altura mínima 1 m', 'Crianças entram na água com um adulto')]),
    de=('Ein Delfin · türkises Wasser', 'Hallo! Ich möchte mit Delfinen schwimmen', 'Datum wählen', 'Online bezahlen, auch für morgen (bis 22 Uhr). Genaue Uhrzeit und Abholung bestätigen wir nach der Zahlung', [('50 Minuten mit einem Delfin', 'Sie buchen Funtastic und erhalten das Explorer-Programm'), ('Schwimmen ist optional', 'Sie entscheiden vor Ort, gleiches Programm'), ('Mindestgröße 1 m', 'Kinder gehen mit einem Erwachsenen ins Wasser')]),
    it=('Un delfino · acqua turchese', 'Ciao! Vorrei nuotare con i delfini', 'Scegli la data', 'Paga online, anche per domani (fino alle 22). Confermiamo l’orario esatto e il prelievo dopo il pagamento', [('50 minuti con un delfino', 'Prenoti Funtastic e ricevi il programma Explorer'), ('Nuotare è facoltativo', 'Decidi sul posto, stessa esperienza'), ('Altezza minima 1 m', 'I bambini entrano in acqua con un adulto')]),
    pl=('Jeden delfin · turkusowa woda', 'Dzień dobry! Chcę pływać z delfinami', 'Wybierz datę', 'Zapłać online, także na jutro (do 22:00). Dokładną godzinę i odbiór potwierdzamy po płatności', [('50 minut z jednym delfinem', 'Rezerwujesz Funtastic i dostajesz program Explorer'), ('Pływanie jest opcjonalne', 'Decydujesz na miejscu, to samo doświadczenie'), ('Minimalny wzrost 1 m', 'Dzieci wchodzą do wody z dorosłym')]),
)
PERSONA = dict(en='per person', es='por persona', fr='par personne', pt='por pessoa', de='pro Person', it='a persona', pl='za osobę')
FOTOS = {'snorkeling-punta-cana': ['snk_barco_turquesa', 'snk_catamaran_aereo', 'snk_familia_hombros'],
         'horseback-riding': ['hr_macao', 'hr_macao_ride', 'hr_macao_couple'],
         'atv': ['ab_group', 'ab_cave', 'ab_tasting'],
         'dolphin-explorer': ['dlf_kiss', 'dlf_swim', 'dlf_belly']}

def one(rx, s, what):
    m = re.search(rx, s, re.S)
    if not m: sys.exit('No encuentro ' + what)
    return m
def sub1(old, new, s):
    if s.count(old) < 1: sys.exit('No encuentro: ' + old[:80])
    return s.replace(old, new, 1)
def wa(t): return 'https://wa.me/18299621705?text=' + quote(t, safe='')
def inc(items): return '<ul class="offer-inc">' + ''.join('<li>%s<span>%s<small>%s</small></span></li>' % x for x in items) + '</ul>'
def strip(l, slug): return '<div class="v2-strip">' + ''.join('<img src="%simg/%s-800.webp" alt="">' % ('' if l == 'en' else '../', f) for f in FOTOS[slug]) + '</div>'

def oferta(l, slug, s):
    cat, bug = rd(path(l, 'catalina-island')), rd(path(l, 'buggy'))
    rx = r'<div class="wrap offer-w">.*?</p></div></div>(?=\s*<div class="wrap"><p class="notice")'
    base = one(rx, cat if slug == 'snorkeling-punta-cana' else bug, 'ficha base ' + l).group(0)
    dato = one(r'<ul class="chips"><li>(.*?)</li>', s, 'chips ' + slug + l).group(1)
    ninos = one(r'<p class="bk-kids">(.*?)</p>', s, 'niños').group(1)
    base = re.sub(r'<div class="v2-strip">.*?</div>', lambda m: strip(l, slug), base, count=1)
    nada = one(r'· ([^·<]*?)(?: · WhatsApp[^<]*)?</p>', one(r'<p class="v2-trust">.*?</p>', base, 'trust').group(0), 'nada').group(1)
    base = re.sub(r'<p class="v2-trust">.*?</p>', lambda m: '<p class="v2-trust">%s · %s</p>' % (dato, nada), base, count=1)
    rec = one(r'<ul class="offer-inc">.*<li><svg.*?</svg><span>([^<]*)<small>[^<]*</small></span></li></ul>', base, 'recogida').group(1)
    pares = lambda p, ics: [(IC[i],) + x for i, x in zip(ics, p)]
    if slug == 'snorkeling-punta-cana':
        lema, msg, p = SNK[l]
        tl = one(r'data-tour-l="([^"]*)"', s, 'tour-l').group(1)
        base = base.replace('data-adult="75" data-child="37.5" data-slug="catalina-island"', 'data-adult="65" data-child="32.5" data-slug="snorkeling-punta-cana"')
        base = re.sub(r'(data-slug="snorkeling-punta-cana" data-tour-l=")[^"]*', lambda m: m.group(1) + tl, base)
        base = sub1('<div class="offer-p"><b>$75</b>', '<div class="offer-p"><b>$65</b>', base)
        base = re.sub(r'<p class="offer-kids">.*?</p>', lambda m: '<p class="offer-kids">' + ninos.replace(' · ', '<br>') + '</p>', base)
        edad = one(r'id="l-children">([^<]*)<', s, 'edad niños').group(1)
        base = re.sub(r'(id="qk-lc">)[^<]*', lambda m: m.group(1) + edad, base)
        base = re.sub(r'(class="qk-t">[^<]*?)150', r'\g<1>130', base)
        base = re.sub(r'(qk-desk" href="#bk-side">[^<]*?)75', r'\g<1>65', base)
        items = pares(p, ['olas', 'vaso', 'barco']) + [(IC['pin'], rec, ZONA[l][2])]
    elif slug == 'dolphin-explorer':
        lema, msg, boton, pago, p = DLF[l]
        base = re.sub(r'<div class="offer-top">.*?</div></div>', lambda m: '<div class="offer-top"><div class="offer-p"><b>$120</b><span>' + PERSONA[l] + '</span></div></div>', base, count=1)
        base = re.sub(r'<p class="offer-sum">.*?</ul>', '', base, count=1, flags=re.S)
        base = re.sub(r'<p class="v2-trust">.*?</p>', lambda m: '<p class="v2-trust">' + pago + '</p>', base, count=1)
        base = re.sub(r'<p class="v2-tom">.*?</p>', '', base, count=1)  # "¿Vas mañana?" fuera: la línea de pago ya dice que se puede para mañana
        items = pares(p, ['olas', 'persona', 'sol']) + [(IC['pin'], rec, 'Punta Cana, Bávaro, Cap Cana, Uvero Alto')]
    elif slug == 'horseback-riding':
        lema, msg, boton, p = HOR[l]
        por = one(r'<div class="offer-p"><b>[^<]*</b><span>([^<]*)', cat, 'por adulto').group(1)
        base = re.sub(r'<div class="offer-top">.*?</div></div>', lambda m: '<div class="offer-top"><div class="offer-p"><b>$75</b><span>' + por + '</span></div><p class="offer-kids">' + ninos.replace(' · ', '<br>') + '</p></div>', base, count=1)
        base = re.sub(r'<p class="offer-sum">.*?</ul>', '', base, count=1, flags=re.S)
        items = pares(p, ['sol', 'olas', 'persona']) + [(IC['pin'], rec, 'Punta Cana, Bávaro, Uvero Alto')]
    else:
        lema, msg, boton, propio = ATV[l]
        filas = ''.join('<li><b>%s</b> · %s</li>' % tuple(x.rsplit(' ', 1)) for x in ninos.split(' · '))
        base = re.sub(r'<p class="offer-sum">.*?</ul>', lambda m: '<ul class="v2-safe">' + filas + '</ul>', base, count=1, flags=re.S)
        items = None
        base = re.sub(r'(<ul class="offer-inc"><li><svg.*?</svg><span>[^<]*<small>)[^<]*', lambda m: m.group(1) + propio, base, count=1, flags=re.S)
    if items: base = re.sub(r'<ul class="offer-inc">.*?</ul>', lambda m: inc(items), base, count=1, flags=re.S)
    if slug != 'snorkeling-punta-cana':
        base = re.sub(r'(data-open="bk-modal">)[^<]*', lambda m: m.group(1) + boton, base, count=1)
    base = re.sub(r'(qk-wa" href=")[^"]*', lambda m: m.group(1) + wa(msg), base, count=1)
    return base, lema

def ficha(l, slug, s):
    if 'class="wrap offer-w"' in s: return s
    of, lema = oferta(l, slug, s)
    cat = rd(path(l, 'catalina-island'))
    aria = one(r'<nav class="crumb" aria-label="([^"]*)"', cat, 'migas').group(1)
    rate = one(r'<a class="th-rate".*?</a>', cat, 'nota').group(0)
    rese = one(r'<section class="blk revs" id="reviews">.*?</section>', cat, 'reseñas').group(0)
    tl = one(r'data-tour-l="([^"]*)"', s, 'tour-l').group(1)
    s = sub1('<section class="th"><picture', '<section class="th th-tour th-v2"><picture', s)
    s = re.sub(r'<p class="crumb">(<a [^>]*>[^<]*</a>)</p>', lambda m: '<nav class="crumb" aria-label="%s">%s<span aria-hidden="true">/</span><span>%s</span></nav><p class="eyebrow">%s</p>' % (aria, m.group(1), tl, lema), s, count=1)
    s = re.sub(r'\s*<ul class="chips">.*?</ul>(?:<div data-dq="top"></div>)?</div></section>\n', lambda m: rate + '</div></section>\n' + of + '\n', s, count=1, flags=re.S)
    s = sub1('<div class="wrap tb"><div class="tb-main">', '<div class="wrap tb tb-tour"><div class="tb-main">' + one(r'<div class="trust-row">.*?</div></div></div>(?=<)', rd(path(l, 'buggy')), 'garantías').group(0), s)
    s = re.sub(r'<section class="trust" aria-label="[^"]*">.*?</section>', '', s, count=1, flags=re.S)  # las mismas garantías ya van arriba
    return re.sub(r'</div>(\s*<aside class="tb-side">)', lambda m: rese + '</div>' + m.group(1), s, count=1)

def zona(l, slug, s):
    t = ZONA[l][0 if slug == 'snorkeling-punta-cana' else 1]
    linea = '<p class="bk-kids bk-zone">' + t + '</p>'
    if linea not in s:
        s = re.sub(r'(<div class="bk-price">.*?</div>\s*(?:<p class="bk-kids">.*?</p>)?)', lambda m: m.group(1) + linea, s, flags=re.S)
    if slug == 'party-boat': s = s.replace('<small>Punta Cana, Bávaro, Cap Cana, Uvero Alto</small>', '<small>' + ZONA[l][2] + '</small>')
    return s

def build(l, slug, s):
    if slug != 'party-boat': s = ficha(l, slug, s)
    return zona(l, slug, s) if slug in ('snorkeling-punta-cana', 'party-boat') else s

if __name__ == '__main__':
    mal = []
    for slug in ['snorkeling-punta-cana', 'horseback-riding', 'atv', 'dolphin-explorer', 'party-boat']:
        for l in LANGS:
            p = path(l, slug); s = rd(p)
            if '--check' in sys.argv:
                falta = [k for k in ['th-tour th-v2', 'class="wrap offer-w"', 'offer-key', 'hero-cta', 'qk-wa', 'id="reviews"'] if k not in s]
                if slug in ('snorkeling-punta-cana', 'party-boat'):
                    falta += [k for k in ['class="qk"', ZONA[l][2]] if k not in s]
                    if s.count('bk-zone') < 2: falta.append('precio de zona en los 2 formularios')
                for i in re.findall(r'<div class="v2-strip">(.*?)</div>', s):
                    falta += [f for f in re.findall(r'img/[^"]+', i) if not os.path.exists(f)]
                if falta: mal.append((p, falta))
                continue
            n = build(l, slug, s)
            if n != s: open(p, 'w', encoding='utf-8').write(n); print('✎', p)
    if '--check' in sys.argv:
        if ':has(img[src*="img/snorkel-"])::after' not in rd('style.css'): mal.append(('style.css', 'título legible sobre la foto de snorkel'))
        if mal: print('FALLA ficha v2', mal[:10]); sys.exit(1)
        print('OK ficha v2: snorkel, caballo, ATV, delfines y precio de zona en 7 idiomas')
