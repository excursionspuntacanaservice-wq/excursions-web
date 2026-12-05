#!/usr/bin/env python3
"""Genera flight.html (oferta vuelo Zúrich, -10 %, noindex) en 5 idiomas con selector por clic.
Uso: python3 tools/build_flight.py  (lee tools/flight_head.html)"""
from urllib.parse import quote
import html, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
head = (ROOT / 'tools/flight_head.html').read_text()
WA = 'https://wa.me/18299621705?text='
ICON = {
 'home': '<path d="M3 11l9-7 9 7v9a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/>',
 'ok': '<circle cx="12" cy="12" r="9"/><path d="M8 12.5l2.7 2.7L16.5 9"/>',
 'lock': '<rect x="4" y="10" width="16" height="11" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/>',
 'bld': '<path d="M4 20V7l8-3.5L20 7v13M2.5 20h19"/>'}
# (slug, img, precio, antes)
TOURS = [('saona-island','saona_pool_people','67.50','75'),('saona-vip','hero_saona_b','108','120'),
 ('catalina-island','catalina_snorkel','67.50','75'),('snorkeling-punta-cana','snorkel','67.50','75'),
 ('party-boat','partyboat','58.50','65'),('samana','samana_cayo','99','110'),
 ('santo-domingo','santodomingo','67.50','75'),('horseback-riding','horseback','67.50','75'),
 ('buggy','buggy_mud','72','80'),('atv','atv','72','80')]
VIP_LANGS = {'en', 'es'}
L = {}
L['en'] = dict(name='English', n='10<span>%</span> OFF', w='your Punta Cana excursions', badge='✈️ Flight offer from Zurich',
 lead='Nice to meet you on the flight from Zurich. Your 10% is applied automatically when you book from this page.',
 pt='SAONA ISLAND · YOUR PRICE', pu='per adult · kids 5–8 $33.75 · hotel pickup included', cta='See dates and book',
 fine='You see your total before paying.',
 vk='BEFORE YOU BOOK AT YOUR HOTEL', vh='Same island. Much less than the hotel.', v1='Hotel tour desk · Saona', v2='With Carlos · this page',
 vs='You save about $105 per couple', vl=['Pickup at your hotel with an exact time','Free cancellation up to 24 h, full refund','Pay securely by card or Apple Pay','Answers on WhatsApp in minutes, in your language'],
 vt='Tip: check this page before you pay anyone at the resort.',
 me='I’m <b>Carlos Castillo</b>, owner of <b>Excursions Punta Cana</b>, a local tour company in Punta Cana. We pick you up at your hotel, you pay by card online, and if your plans change you cancel for free up to 24 hours before.',
 pills=[('home','Hotel pickup','Exact time for your hotel'),('ok','Free cancellation','Up to 24 h, full refund'),('lock','Card · Apple Pay','Secure on Stripe, no cash'),('bld','Registered company','CASTILLO GLOBAL LLC (USA)')],
 sk='SAONA ISLAND', sh='Catamaran, natural pool, white sand', sn='Catamaran out, speedboat back · buffet lunch on the beach · rum, soft drinks and water on board · back around 6 PM.',
 rk='★★★★★ 5.0 ON GOOGLE', rl='Google review', tk='10 TOURS · 10% OFF EACH', th='Choose your day',
 t={'saona-island':('Saona Island','Catamaran, natural pool, beach lunch'),'saona-vip':('Saona VIP by speedboat','4 beaches + natural pool'),
  'catalina-island':('Catalina Island','Reef snorkel + white-sand beach'),'snorkeling-punta-cana':('Snorkeling catamaran','3 h from Bávaro, reef + natural pool'),
  'party-boat':('Party boat','Adults 18+, open bar, natural pool'),'samana':('Samaná & El Limón waterfall','Full day, Cayo Levantado · book by WhatsApp'),
  'santo-domingo':('Santo Domingo','First city of the Americas, lunch'),'horseback-riding':('Horseback riding','Beach sunset or Macao countryside'),
  'buggy':('Dune buggy','Mud trails, cave swim · per vehicle'),'atv':('ATV (quad)','Your own quad, Macao trails · per ATV')},
 note='Your 10% stays saved on this phone for 30 days: open this page again when you know your dates. Every tour 10% off except the dolphin tour (fixed price).',
 b1='Book Saona · $67.50', wa="Hi! I met Carlos on the flight from Zurich. I'd like to book with the 10% flight offer.",
 wsam="Hi! I met Carlos on the flight from Zurich. I'd like Samaná with the 10% flight offer.")
L['de'] = dict(name='Deutsch', n='−10<span>%</span>', w='auf Ihre Ausflüge in Punta Cana', badge='✈️ Flugangebot ab Zürich',
 lead='Schön, Sie im Flug aus Zürich kennengelernt zu haben. Ihre 10 % werden automatisch abgezogen, wenn Sie über diese Seite buchen.',
 pt='INSEL SAONA · IHR PREIS', pu='pro Erwachsener · Kinder 5–8 $33.75 · Hotelabholung inklusive', cta='Termine ansehen und buchen',
 fine='Sie sehen den Gesamtpreis vor der Zahlung.',
 vk='BEVOR SIE IM HOTEL BUCHEN', vh='Gleiche Insel. Viel günstiger als im Hotel.', v1='Hotel-Tourschalter · Saona', v2='Mit Carlos · diese Seite',
 vs='Sie sparen ca. $105 pro Paar', vl=['Abholung am Hotel mit genauer Uhrzeit','Gratis-Storno bis 24 Std., volle Rückerstattung','Sicher zahlen mit Karte oder Apple Pay','WhatsApp-Antwort in Minuten, auf Deutsch'],
 vt='Tipp: Schauen Sie hier nach, bevor Sie im Resort etwas bezahlen.',
 me='Ich bin <b>Carlos Castillo</b>, Inhaber von <b>Excursions Punta Cana</b>, einem lokalen Tourenanbieter in Punta Cana. Wir holen Sie am Hotel ab, Sie zahlen online mit Karte, und wenn sich Ihre Pläne ändern, stornieren Sie bis 24 Stunden vorher kostenlos.',
 pills=[('home','Hotelabholung','Genaue Uhrzeit für Ihr Hotel'),('ok','Gratis-Storno','Bis 24 Std., volle Rückerstattung'),('lock','Karte · Apple Pay','Sicher über Stripe, kein Bargeld'),('bld','Eingetragene Firma','CASTILLO GLOBAL LLC (USA)')],
 sk='INSEL SAONA', sh='Katamaran, Naturpool, weißer Sand', sn='Hinfahrt im Katamaran, Rückfahrt im Schnellboot · Buffet am Strand · Rum, Softdrinks und Wasser an Bord · zurück gegen 18 Uhr.',
 rk='★★★★★ 5,0 BEI GOOGLE', rl='Google-Bewertung', tk='10 TOUREN · JE 10 % RABATT', th='Wählen Sie Ihren Tag',
 t={'saona-island':('Insel Saona','Katamaran, Naturpool, Strand-Buffet'),'saona-vip':('Saona VIP im Schnellboot','4 Strände + Naturpool'),
  'catalina-island':('Insel Catalina','Schnorcheln am Riff, weißer Strand'),'snorkeling-punta-cana':('Schnorchel-Katamaran','3 Std. ab Bávaro, Riff + Naturpool'),
  'party-boat':('Partyboot','Ab 18, Open Bar, Naturpool'),'samana':('Samaná & Wasserfall El Limón','Ganzer Tag, Cayo Levantado · per WhatsApp'),
  'santo-domingo':('Santo Domingo','Erste Stadt Amerikas, Mittagessen'),'horseback-riding':('Reiten','Sonnenuntergang am Strand oder Macao'),
  'buggy':('Buggy-Tour','Schlammpisten, Höhlenbad · pro Fahrzeug'),'atv':('Quad (ATV)','Eigenes Quad, Pisten in Macao · pro ATV')},
 note='Ihre 10 % bleiben 30 Tage auf diesem Handy gespeichert: Öffnen Sie diese Seite wieder, wenn Sie Ihre Daten kennen. 10 % auf alle Touren außer der Delfin-Tour (Festpreis).',
 b1='Saona buchen · $67.50', wa='Hallo! Ich habe Carlos im Flug aus Zürich kennengelernt. Ich möchte mit dem 10 % Flugangebot buchen.',
 wsam='Hallo! Ich habe Carlos im Flug aus Zürich kennengelernt. Ich möchte Samaná mit dem 10 % Flugangebot.')
L['fr'] = dict(name='Français', n='−10<span>%</span>', w='sur vos excursions à Punta Cana', badge='✈️ Offre du vol depuis Zurich',
 lead='Ravi de vous avoir rencontré sur le vol depuis Zurich. Vos 10 % sont appliqués automatiquement quand vous réservez depuis cette page.',
 pt='ÎLE SAONA · VOTRE PRIX', pu='par adulte · enfants 5–8 ans $33.75 · prise en charge à l’hôtel incluse', cta='Voir les dates et réserver',
 fine='Vous voyez le total avant de payer.',
 vk='AVANT DE RÉSERVER À VOTRE HÔTEL', vh='Même île. Bien moins cher qu’à l’hôtel.', v1='Comptoir excursions de l’hôtel · Saona', v2='Avec Carlos · cette page',
 vs='Vous économisez environ $105 par couple', vl=['Prise en charge à votre hôtel avec une heure précise','Annulation gratuite jusqu’à 24 h, remboursement total','Paiement sécurisé par carte ou Apple Pay','Réponse sur WhatsApp en quelques minutes, en français'],
 vt='Conseil : regardez cette page avant de payer qui que ce soit au resort.',
 me='Je suis <b>Carlos Castillo</b>, propriétaire d’<b>Excursions Punta Cana</b>, une agence locale à Punta Cana. Nous venons vous chercher à votre hôtel, vous payez par carte en ligne, et si vos plans changent, vous annulez gratuitement jusqu’à 24 heures avant.',
 pills=[('home','Prise en charge','Heure précise pour votre hôtel'),('ok','Annulation gratuite','Jusqu’à 24 h, remboursement total'),('lock','Carte · Apple Pay','Sécurisé par Stripe, sans espèces'),('bld','Société enregistrée','CASTILLO GLOBAL LLC (USA)')],
 sk='ÎLE SAONA', sh='Catamaran, piscine naturelle, sable blanc', sn='Aller en catamaran, retour en bateau rapide · buffet sur la plage · rhum, sodas et eau à bord · retour vers 18 h.',
 rk='★★★★★ 5,0 SUR GOOGLE', rl='Avis Google', tk='10 EXCURSIONS · −10 % SUR CHACUNE', th='Choisissez votre journée',
 t={'saona-island':('Île Saona','Catamaran, piscine naturelle, déjeuner sur la plage'),'saona-vip':('Saona VIP en bateau rapide','4 plages + piscine naturelle'),
  'catalina-island':('Île Catalina','Snorkeling sur le récif + plage de sable blanc'),'snorkeling-punta-cana':('Catamaran snorkeling','3 h depuis Bávaro, récif + piscine naturelle'),
  'party-boat':('Party boat','Adultes 18+, open bar, piscine naturelle'),'samana':('Samaná et cascade El Limón','Journée complète, Cayo Levantado · par WhatsApp'),
  'santo-domingo':('Saint-Domingue','Première ville des Amériques, déjeuner'),'horseback-riding':('Balade à cheval','Coucher de soleil sur la plage ou campagne de Macao'),
  'buggy':('Buggy','Pistes de boue, baignade dans une grotte · par véhicule'),'atv':('Quad (ATV)','Votre propre quad, pistes de Macao · par quad')},
 note='Vos 10 % restent enregistrés sur ce téléphone pendant 30 jours : rouvrez cette page quand vous connaissez vos dates. −10 % sur toutes les excursions sauf les dauphins (prix fixe).',
 b1='Réserver Saona · $67.50', wa='Bonjour ! J’ai rencontré Carlos sur le vol depuis Zurich. Je voudrais réserver avec l’offre du vol −10 %.',
 wsam='Bonjour ! J’ai rencontré Carlos sur le vol depuis Zurich. Je voudrais Samaná avec l’offre du vol −10 %.')
L['it'] = dict(name='Italiano', n='−10<span>%</span>', w='sulle tue escursioni a Punta Cana', badge='✈️ Offerta del volo da Zurigo',
 lead='Piacere di averti conosciuto sul volo da Zurigo. Il tuo 10% si applica in automatico quando prenoti da questa pagina.',
 pt='ISOLA SAONA · IL TUO PREZZO', pu='per adulto · bambini 5–8 anni $33.75 · prelievo in hotel incluso', cta='Vedi le date e prenota',
 fine='Vedi il totale prima di pagare.',
 vk='PRIMA DI PRENOTARE IN HOTEL', vh='Stessa isola. Molto meno che in hotel.', v1='Banco escursioni dell’hotel · Saona', v2='Con Carlos · questa pagina',
 vs='Risparmi circa $105 a coppia', vl=['Prelievo in hotel con orario preciso','Cancellazione gratuita fino a 24 h, rimborso totale','Paghi sicuro con carta o Apple Pay','Risposta su WhatsApp in pochi minuti, in italiano'],
 vt='Consiglio: guarda questa pagina prima di pagare chiunque nel resort.',
 me='Sono <b>Carlos Castillo</b>, titolare di <b>Excursions Punta Cana</b>, un’agenzia locale a Punta Cana. Ti veniamo a prendere in hotel, paghi con carta online e, se i tuoi piani cambiano, cancelli gratis fino a 24 ore prima.',
 pills=[('home','Prelievo in hotel','Orario preciso per il tuo hotel'),('ok','Cancellazione gratuita','Fino a 24 h, rimborso totale'),('lock','Carta · Apple Pay','Sicuro con Stripe, niente contanti'),('bld','Azienda registrata','CASTILLO GLOBAL LLC (USA)')],
 sk='ISOLA SAONA', sh='Catamarano, piscina naturale, sabbia bianca', sn='Andata in catamarano, ritorno in motoscafo · buffet in spiaggia · rum, bibite e acqua a bordo · rientro verso le 18.',
 rk='★★★★★ 5,0 SU GOOGLE', rl='Recensione Google', tk='10 ESCURSIONI · −10% SU OGNUNA', th='Scegli la tua giornata',
 t={'saona-island':('Isola Saona','Catamarano, piscina naturale, pranzo in spiaggia'),'saona-vip':('Saona VIP in motoscafo','4 spiagge + piscina naturale'),
  'catalina-island':('Isola Catalina','Snorkeling sulla barriera + spiaggia bianca'),'snorkeling-punta-cana':('Catamarano snorkeling','3 h da Bávaro, barriera + piscina naturale'),
  'party-boat':('Party boat','Adulti 18+, open bar, piscina naturale'),'samana':('Samaná e cascata El Limón','Giornata intera, Cayo Levantado · via WhatsApp'),
  'santo-domingo':('Santo Domingo','Prima città delle Americhe, pranzo'),'horseback-riding':('Passeggiata a cavallo','Tramonto in spiaggia o campagna di Macao'),
  'buggy':('Buggy','Piste di fango, bagno in grotta · per veicolo'),'atv':('Quad (ATV)','Il tuo quad, piste di Macao · per quad')},
 note='Il tuo 10% resta salvato su questo telefono per 30 giorni: riapri questa pagina quando sai le date. −10% su tutte le escursioni tranne i delfini (prezzo fisso).',
 b1='Prenota Saona · $67.50', wa='Ciao! Ho conosciuto Carlos sul volo da Zurigo. Vorrei prenotare con l’offerta del volo −10%.',
 wsam='Ciao! Ho conosciuto Carlos sul volo da Zurigo. Vorrei Samaná con l’offerta del volo −10%.')
L['es'] = dict(name='Español', n='−10<span>%</span>', w='en tus excursiones en Punta Cana', badge='✈️ Oferta del vuelo desde Zúrich',
 lead='Encantado de conocerte en el vuelo desde Zúrich. Tu 10 % se aplica solo cuando reservas desde esta página.',
 pt='ISLA SAONA · TU PRECIO', pu='por adulto · niños 5–8 $33.75 · recogida en el hotel incluida', cta='Ver fechas y reservar',
 fine='Ves el total antes de pagar.',
 vk='ANTES DE RESERVAR EN TU HOTEL', vh='La misma isla. Mucho menos que en el hotel.', v1='Mostrador de tours del hotel · Saona', v2='Con Carlos · esta página',
 vs='Ahorras unos $105 por pareja', vl=['Recogida en tu hotel con hora exacta','Cancelación gratis hasta 24 h, reembolso total','Pago seguro con tarjeta o Apple Pay','Respuesta por WhatsApp en minutos, en español'],
 vt='Consejo: mira esta página antes de pagarle a nadie en el resort.',
 me='Soy <b>Carlos Castillo</b>, dueño de <b>Excursions Punta Cana</b>, una agencia local en Punta Cana. Te recogemos en tu hotel, pagas con tarjeta en línea y, si cambian tus planes, cancelas gratis hasta 24 horas antes.',
 pills=[('home','Recogida en el hotel','Hora exacta para tu hotel'),('ok','Cancelación gratis','Hasta 24 h, reembolso total'),('lock','Tarjeta · Apple Pay','Seguro con Stripe, sin efectivo'),('bld','Empresa registrada','CASTILLO GLOBAL LLC (EE. UU.)')],
 sk='ISLA SAONA', sh='Catamarán, piscina natural, arena blanca', sn='Ida en catamarán, vuelta en lancha · bufé en la playa · ron, refrescos y agua a bordo · regreso hacia las 6 PM.',
 rk='★★★★★ 5,0 EN GOOGLE', rl='Reseña de Google', tk='10 EXCURSIONES · −10 % EN CADA UNA', th='Elige tu día',
 t={'saona-island':('Isla Saona','Catamarán, piscina natural, almuerzo en la playa'),'saona-vip':('Saona VIP en lancha','4 playas + piscina natural'),
  'catalina-island':('Isla Catalina','Snorkel en el arrecife + playa blanca'),'snorkeling-punta-cana':('Catamarán de snorkel','3 h desde Bávaro, arrecife + piscina natural'),
  'party-boat':('Party boat','Adultos 18+, barra libre, piscina natural'),'samana':('Samaná y salto El Limón','Día completo, Cayo Levantado · por WhatsApp'),
  'santo-domingo':('Santo Domingo','Primera ciudad de América, almuerzo'),'horseback-riding':('Paseo a caballo','Atardecer en la playa o campo de Macao'),
  'buggy':('Buggy','Caminos de lodo, baño en cueva · por vehículo'),'atv':('ATV (cuatrimoto)','Tu propia cuatrimoto, caminos de Macao · por ATV')},
 note='Tu 10 % queda guardado en este teléfono 30 días: abre esta página de nuevo cuando sepas tus fechas. −10 % en todas las excursiones menos delfines (precio fijo).',
 b1='Reservar Saona · $67.50', wa='¡Hola! Conocí a Carlos en el vuelo desde Zúrich. Quiero reservar con la oferta del vuelo −10 %.',
 wsam='¡Hola! Conocí a Carlos en el vuelo desde Zúrich. Quiero Samaná con la oferta del vuelo −10 %.')
ORDER = ['en', 'de', 'fr', 'it', 'es']

def link(lg, slug):
    if slug == 'samana':
        return WA + quote(L[lg]['wsam']), True
    if lg == 'en' or (slug == 'saona-vip' and lg not in VIP_LANGS):
        return slug + '.html', False
    return f'{lg}/{slug}.html', False

def pill(ic, t, s):
    return f'<div class="pill"><svg viewBox="0 0 24 24" fill="none" stroke="#CF4A24" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">{ICON[ic]}</svg><div>{t}<small>{s}</small></div></div>'

REV = [('If you go to Punta Cana, do Saona. Turquoise water, great food, and a beautiful spot. We paid $75 and it was way better than what the hotel was trying to sell us.', 'Andy A.'),
       ('I loved how well organized they are. No long waits, everything explained clearly, and always making sure we had a good time.', 'Estarling D.')]

def hero_txt(lg):
    d = L[lg]
    return (f'<div class="lx" data-l="{lg}" lang="{lg}"><div class="badge">{d["badge"]}</div>'
            f'<div class="n">{d["n"]}</div><div class="w">{d["w"]}</div></div>')

def body(lg):
    d = L[lg]; sa = link(lg, 'saona-island')[0]
    o = [f'<div class="lx" data-l="{lg}" lang="{lg}">',
         f'<p class="lead2">{d["lead"]}</p>',
         '<div class="price">', f'<div class="t">{d["pt"]}</div>', '<div class="p">$67.50<s>$75</s></div>',
         f'<div class="u">{d["pu"]}</div>', f'<a class="cta" href="{sa}">{d["cta"]}</a>', f'<p class="fine">{d["fine"]}</p>', '</div>',
         '<section class="vs">', f'<div class="k2">{d["vk"]}</div>', f'<h3>{d["vh"]}</h3>',
         f'<div class="row r1"><span>{d["v1"]}</span><b>≈ $120</b></div>', f'<div class="row r2"><span>{d["v2"]}</span><b>$67.50</b></div>',
         f'<div class="sv">{d["vs"]}</div>', '<ul>' + ''.join(f'<li>{x}</li>' for x in d['vl']) + '</ul>', f'<p class="tip">{d["vt"]}</p>', '</section>',
         f'<div class="me"><div class="av">C</div><p>{d["me"]}</p></div>',
         '<div class="pills">' + ''.join(pill(*p) for p in d['pills']) + '</div>',
         f'<p class="k">{d["sk"]}</p>', f'<h2 class="h">{d["sh"]}</h2>',
         '<div class="gal"><img src="img/saona_pool_people-800.webp" alt="" loading="lazy"><img src="img/saona_beach_palms-800.webp" alt="" loading="lazy"><img src="img/saona_cat_dance-800.webp" alt="" loading="lazy"><img src="img/catalina_snorkel-800.webp" alt="" loading="lazy"></div>',
         f'<p class="note">{d["sn"]}</p>', f'<p class="k">{d["rk"]}</p>', '<div class="rvs">']
    for q, a in REV:
        o.append(f'<div class="rv"><span class="st">★★★★★</span><q lang="en">{q}</q><span><b>{a}</b> · {d["rl"]}</span></div>')
    o += ['</div>', f'<p class="k">{d["tk"]}</p>', f'<h2 class="h">{d["th"]}</h2>', '<div class="tl">']
    for slug, img, np, op in TOURS:
        h, ext = link(lg, slug); t, s = d['t'][slug]
        ex = ' target="_blank" rel="noopener"' if ext else ''
        o.append(f'<a href="{html.escape(h)}"{ex}><img src="img/{img}-800.webp" alt="" loading="lazy"><span><b>{t}</b><small>{s}</small></span><em>${np}<s>${op}</s></em></a>')
    o += ['</div>', f'<p class="note">{d["note"]}</p>',
          f'<div class="bar"><a class="b1" href="{sa}">{d["b1"]}</a><a class="b2" href="{html.escape(WA + quote(d["wa"]))}" target="_blank" rel="noopener">WhatsApp</a></div>',
          '</div>']
    return '\n'.join(o)

css_extra = """
.lsw{display:flex;flex-wrap:wrap;justify-content:center;gap:6px;margin-top:14px}
.lsw button{min-width:52px;letter-spacing:1px;font:800 .9rem Figtree,system-ui,sans-serif;color:#fff;background:rgba(8,26,40,.42);border:1.5px solid rgba(255,255,255,.5);border-radius:999px;padding:7px 12px;cursor:pointer}
.lsw button[aria-pressed=true]{background:#fff;color:var(--ink);border-color:#fff}
.lx{display:none}.lx[data-l=en]{display:block}
.fj .lx{display:none}.fj .lx.on{display:block}
.hero .lx[data-l=en],.fj .hero .lx.on{display:flex;flex-direction:column;align-items:center}.fj .hero .lx[data-l=en]:not(.on){display:none}
.lead2{text-align:center;font-size:1rem;line-height:1.45;color:var(--ink);margin:-120px auto 18px;max-width:30rem;position:relative;z-index:3;background:#fff;border-radius:22px;padding:14px 16px;box-shadow:0 18px 50px rgba(11,34,51,.16)}
.lead2+.price{margin-top:0}
"""
out = [head + css_extra + '</style>\n</head><body>',
 '<header class="hero">',
 '<picture><source type="image/webp" srcset="img/saona_cat_pool-1600.webp"><img src="img/saona_cat_pool-1600.jpg" alt="Catamaran in the natural pool at Saona Island" width="1600" height="900"></picture>',
 '<img class="logo" src="img/logo.png" alt="Excursions Punta Cana" width="180" height="159">',
 '<div class="brand">EXCURSIONS PUNTA CANA</div>']
out += [hero_txt(lg) for lg in ORDER]
out.append('<div class="lsw" role="group" aria-label="Language">' + ''.join(f'<button type="button" data-set="{lg}" aria-pressed="false" lang="{lg}" title="{L[lg]["name"]}">{lg.upper()}</button>' for lg in ORDER) + '</div>')
out += ['</header>', '<main class="wrapx">']
out += [body(lg) for lg in ORDER]
out += ['<p class="foot"><b>CARLOS CASTILLO</b> · EXCURSIONS PUNTA CANA<br>CASTILLO GLOBAL LLC · <a href="mailto:info@excursionspuntacana.net">INFO@EXCURSIONSPUNTACANA.NET</a></p>',
        '</main>', '<script src="flight.js?v=1" defer></script>', '<script src="app.js?v=fl1206b" defer></script></body></html>\n']
(ROOT / 'flight.html').write_text('\n'.join(out))
print('flight.html OK')
