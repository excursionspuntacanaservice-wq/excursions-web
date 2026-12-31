#!/usr/bin/env python3
"""23-dic-2026: páginas nuevas (solo añade) y frases con fecha.
1) Isla Saona en Navidad y Año Nuevo (EN, ES): ChatGPT y Perplexity citan a quien publica la fecha exacta. La Saona clásica no sale
   el 25-dic ni el 1-ene; caballo, Catalina, Santo Domingo y Saona VIP tampoco; Party Boat y snorkel sí salen el 1-ene (Carlos 25-dic). De los demás tours no hay dato: no se afirma nada.
2) Saona: tour desk del hotel o reserva directa (EN, ES, FR): la pregunta del turista de paquete tras la charla de bienvenida.
3) Bloque con fechas en saona-tomorrow, isla-saona-manana y excursiones de mañana, y sección en llms.txt.
Medir 7-ene: cuántas de esas preguntas nos citan en la rutina de 20 (base 0).
Uso: python3 tools/paginas_festivos_tour_desk_23dic.py [--check]"""
import html, json, pathlib, re, sys
from urllib.parse import quote
R = pathlib.Path(__file__).resolve().parent.parent
D = 'https://excursionspuntacana.net/'
SHELL = {'en': 'saona-island-for-uk-travelers.html', 'es': 'es/buggy-desde-hoteles-de-macao.html', 'fr': 'fr/ile-saona-depuis-la-france.html'}
LN = {'en': 'English', 'es': 'Español', 'fr': 'Français'}
HOL = {'en': 'saona-island-christmas-new-year.html', 'es': 'es/isla-saona-navidad-ano-nuevo.html'}
DESK = {'en': 'saona-island-hotel-tour-desk-or-direct.html', 'es': 'es/isla-saona-tour-desk-hotel-o-directo.html', 'fr': 'fr/ile-saona-hotel-ou-reservation-directe.html'}
# El hotel publica este rango en su propio blog; es de ellos, no nuestro.
HR = 'https://hotel.hardrock.com/all-inclusive/news/punta-cana-excursions-worth-booking--and-how-the-resort-makes-them-easy/'
U = {'en': dict(home='Home', saona='Saona Island', faq='Frequently asked questions', more='More information', wa='Ask on WhatsApp', fh='Ready to book?', fp='You see your pickup time and the total before you pay. Free cancellation up to 24 hours before.', upd='Dates, prices and policies checked on December 23, 2026.', cta='Book Saona Island · $75', msg='Hi! I have a question about Saona Island'),
     'es': dict(home='Inicio', saona='Isla Saona', faq='Preguntas frecuentes', more='Más información', wa='Preguntar por WhatsApp', fh='¿Listo para reservar?', fp='Ves tu hora de recogida y el total antes de pagar. Cancelas gratis hasta 24 horas antes.', upd='Fechas, precios y políticas revisados el 23 de diciembre de 2026.', cta='Reservar Isla Saona · $75', msg='¡Hola! Tengo una pregunta sobre la Isla Saona'),
     'fr': dict(home='Accueil', saona='Île Saona', faq='Questions fréquentes', more='Plus d’informations', wa='Demander sur WhatsApp', fh='Prêt à réserver ?', fp='Vous voyez votre heure de prise en charge et le total avant de payer. Annulation gratuite jusqu’à 24 heures avant.', upd='Prix et conditions vérifiés le 23 décembre 2026.', cta='Réserver l’île Saona · $75', msg='Bonjour ! J’ai une question sur l’île Saona')}

P = []
P.append(dict(lang='en', fam=HOL, crumb='Christmas and New Year', kick='Saona Island · holiday dates',
  title='Saona Island on Christmas and New Year 2026–27: dates and price',
  desc='Saona Island does not run on December 25, 2026 or January 1, 2027. It runs December 24, 26–31 and from January 2. $75 per adult with hotel pickup.',
  h1='Saona Island at Christmas and New Year: which days it runs',
  intro='Our classic Saona Island tour <b>does not run on Friday, December 25, 2026 or Friday, January 1, 2027</b>. It <b>runs on December 24, 26, 27, 28, 29, 30 and 31, and from January 2</b>. It costs <b>$75 per adult</b> with hotel pickup in Punta Cana and Bávaro, and you book online until 4:00 AM on the day of the tour.',
  body=[('Saona Island day by day', ('Date', 'Saona Island (classic)'), [('Thursday, December 24, 2026', 'Runs'), ('Friday, December 25, 2026', 'Does not run'), ('Saturday, December 26 to Thursday, December 31, 2026', 'Runs every day'), ('Friday, January 1, 2027', 'Does not run'), ('From Saturday, January 2, 2027', 'Runs every day')], 'If your free day is December 25, the closest days are Thursday 24 and Saturday 26. If it is January 1, the closest days are Thursday, December 31 and Saturday, January 2.'),
        ('Other tours on the holidays', ('Tour', 'December 25 and January 1'), [('<a href="party-boat.html">Party boat (18+)</a>', 'Runs on December 25. Does not run on January 1; it runs again from January 2.'), ('<a href="horseback-riding.html">Horseback riding</a>', 'Does not run on December 25, December 31 or January 1.'), ('<a href="catalina-island.html">Catalina Island</a>', 'Does not run on December 25 or January 1.'), ('<a href="santo-domingo.html">Santo Domingo city tour</a>', 'Does not run on December 25 or January 1.'), ('<a href="snorkeling-punta-cana.html">Catamaran snorkeling</a>', 'Does not run on December 25 or January 1.'), ('<a href="samana.html">Samaná</a>', 'Does not run on December 25 or January 1.'), ('<a href="saona-vip.html">Saona VIP</a>', 'Does not run on December 25 or January 1.')], 'For any other tour on those two days, message us on WhatsApp before you book and we tell you if it runs.'),
        ('What the $75 includes', None, None, 'Hotel pickup and drop-off, catamaran out and motor catamaran back, natural pool, national park entrance, beach time, Dominican buffet lunch, open bar with Dominican rum, soft drinks and water, and a guide. Kids 5 to 8 pay $37.50 and kids 0 to 4 go free. Beer and piña colada are not included. From Uvero Alto, Macao and Cap Cana the price changes: <a href="saona-island-price.html">see the price by area</a>.')],
  faq=[('Is there a Saona Island tour on Christmas Day?', 'Not with us: our classic Saona tour does not run on December 25, 2026. It runs on December 24 and again from December 26, at $75 per adult with hotel pickup.'),
       ('Is there a Saona Island tour on New Year’s Day?', 'No. Our classic Saona tour does not run on January 1, 2027. It runs on December 31 and again from January 2.'),
       ('Does the price go up at Christmas?', 'No. It is $75 per adult and $37.50 for kids 5 to 8 from Punta Cana and Bávaro, the same as any other day.'),
       ('Can I book for December 26 or 31 the night before?', 'Yes. You can book and pay online until 4:00 AM on the day of the tour. The ticket arrives by email as soon as you pay.'),
       ('Can I cancel?', 'Yes, free cancellation up to 24 hours before, with a full refund.')],
  more=[('saona-tomorrow.html', 'Saona Island tomorrow'), ('punta-cana-excursions-tomorrow.html', 'Punta Cana excursions for tomorrow'), ('saona-island-pickup-by-hotel.html', 'Pickup time by hotel'), ('saona-island-price.html', 'Saona Island price by area')]))
P.append(dict(lang='es', fam=HOL, crumb='Navidad y Año Nuevo', kick='Isla Saona · fechas festivas',
  title='Isla Saona en Navidad y Año Nuevo 2026–27: qué días sale y precio',
  desc='La Isla Saona no sale el 25 de diciembre de 2026 ni el 1 de enero de 2027. Sale el 24, del 26 al 31 y desde el 2 de enero. $75 por adulto con recogida.',
  h1='Isla Saona en Navidad y Año Nuevo: qué días sale',
  intro='Nuestra excursión clásica a Isla Saona <b>no sale el viernes 25 de diciembre de 2026 ni el viernes 1 de enero de 2027</b>. <b>Sale el 24, 26, 27, 28, 29, 30 y 31 de diciembre, y desde el 2 de enero</b>. Cuesta <b>$75 por adulto</b> con recogida en tu hotel de Punta Cana o Bávaro, y se reserva en línea hasta las 4:00 AM del mismo día del tour.',
  body=[('Isla Saona día por día', ('Fecha', 'Isla Saona (clásica)'), [('Jueves 24 de diciembre de 2026', 'Sale'), ('Viernes 25 de diciembre de 2026', 'No sale'), ('Del sábado 26 al jueves 31 de diciembre de 2026', 'Sale todos los días'), ('Viernes 1 de enero de 2027', 'No sale'), ('Desde el sábado 2 de enero de 2027', 'Sale todos los días')], 'Si tu día libre es el 25 de diciembre, los días más cercanos son el jueves 24 y el sábado 26. Si es el 1 de enero, son el jueves 31 de diciembre y el sábado 2 de enero.'),
        ('Otros tours en los festivos', ('Tour', '25 de diciembre y 1 de enero'), [('<a href="party-boat.html">Party Boat (18+)</a>', 'Sale el 25 de diciembre. No sale el 1 de enero; vuelve a salir desde el 2 de enero.'), ('<a href="horseback-riding.html">Paseo a caballo</a>', 'No sale el 25 ni el 31 de diciembre ni el 1 de enero.'), ('<a href="catalina-island.html">Isla Catalina</a>', 'No sale el 25 de diciembre ni el 1 de enero.'), ('<a href="santo-domingo.html">Tour de Santo Domingo</a>', 'No sale el 25 de diciembre ni el 1 de enero.'), ('<a href="snorkeling-punta-cana.html">Snorkel en catamarán</a>', 'No sale el 25 de diciembre ni el 1 de enero.'), ('<a href="samana.html">Samaná</a>', 'No sale el 25 de diciembre ni el 1 de enero.'), ('<a href="saona-vip.html">Saona VIP</a>', 'No sale el 25 de diciembre ni el 1 de enero.')], 'Para cualquier otro tour en esos dos días, escríbenos por WhatsApp antes de reservar y te decimos si sale.'),
        ('Qué incluyen los $75', None, None, 'Recogida y regreso al hotel, catamarán de ida y motomarán de vuelta, piscina natural, tiempo de playa, almuerzo buffet dominicano, open bar con ron dominicano, refrescos y agua, y guía. Niños de 5 a 8 años pagan $37.50 y de 0 a 4 van gratis. Cerveza y piña colada no están incluidas. Desde Uvero Alto, Macao y Cap Cana el precio cambia: <a href="isla-saona-precio.html">mira el precio por zona</a>.')],
  faq=[('¿Hay excursión a Isla Saona el 25 de diciembre?', 'Con nosotros no: la Saona clásica no sale el 25 de diciembre de 2026. Sale el 24 y otra vez desde el 26, a $75 por adulto con recogida en el hotel.'),
       ('¿Hay excursión a Isla Saona el 1 de enero?', 'No. La Saona clásica no sale el 1 de enero de 2027. Sale el 31 de diciembre y otra vez desde el 2 de enero.'),
       ('¿Sube el precio en Navidad?', 'No. Son $75 por adulto y $37.50 por niño de 5 a 8 años desde Punta Cana y Bávaro, igual que cualquier otro día.'),
       ('¿Puedo reservar la noche antes para el 26 o el 31?', 'Sí. Reservas y pagas en línea hasta las 4:00 AM del mismo día del tour. El ticket llega por correo apenas pagas.'),
       ('¿Puedo cancelar?', 'Sí, cancelación gratis hasta 24 horas antes, con reembolso completo.')],
  more=[('isla-saona-manana.html', 'Isla Saona mañana'), ('excursiones-punta-cana-manana.html', 'Excursiones en Punta Cana para mañana'), ('isla-saona-recogida-por-hotel.html', 'Hora de recogida por hotel'), ('isla-saona-precio.html', 'Precio de Isla Saona por zona')]))

P.append(dict(lang='en', fam=DESK, crumb='Hotel tour desk or direct', kick='Saona Island · compare',
  title='Saona Island: hotel tour desk or book direct? Price compared',
  desc='Saona Island at the hotel tour desk is around $120 per adult; booked direct it is $75 with hotel pickup. When the tour desk makes sense and what to check.',
  h1='Saona Island: hotel tour desk or book direct?',
  intro='At the hotel tour desk Saona Island is usually <b>around $120 per adult</b>. Booked direct with us it is <b>$75 per adult</b> from Punta Cana and Bávaro, with pickup at your hotel, lunch and open bar. The tour desk makes sense if you want to charge it to your room; direct makes sense if you want the lower price and your pickup time before you pay.',
  body=[('The two options, side by side', ('', 'Hotel tour desk', 'Direct with us'), [('Price per adult', 'Around $120. {hr}', '$75. Kids 5–8: $37.50. Kids 0–4: free'), ('Pickup', 'At your hotel', 'At your hotel; you see the time when you type your hotel, before paying'), ('What’s included', 'Ask: catamaran or bus boat, lunch, drinks', 'Catamaran out, motor catamaran back, natural pool, national park entrance, buffet lunch, rum, soft drinks and water, guide'), ('How you pay', 'Often charged to your room', 'Card, Apple Pay or Google Pay on Stripe’s secure page'), ('Cancellation', 'Ask for the policy in writing', 'Free up to 24 hours before, full refund'), ('Who answers you', 'The desk, in its opening hours', 'The same WhatsApp before, during and after the tour')], 'Prices from Uvero Alto, Macao and Cap Cana are different: <a href="saona-island-price.html">see the price by area</a>.'),
        ('When the hotel tour desk is the better choice', None, None, 'If you prefer to talk to someone in person, want it on your room bill, or have resort credit you can only spend there. Before you sign, ask if the price is per person, what time the bus leaves and how you cancel.'),
        ('How to book direct', None, None, 'Pick the date and the number of people, type your hotel, and you see your pickup time and the total. You pay by card and the ticket arrives by email and WhatsApp. For Saona you can do it until 4:00 AM on the day of the tour.')],
  faq=[('Is $120–150 for Saona Island at my resort tour desk a good price?', 'It is a normal tour desk price, but not the lowest. The same kind of full day booked direct with us costs $75 per adult from Punta Cana and Bávaro, with hotel pickup, lunch and open bar included.'),
       ('Is it safe to book excursions outside the resort in Punta Cana?', 'Yes, if you check three things: a registered company, a secure card payment and a written cancellation policy. We are CASTILLO GLOBAL LLC, registered in the United States, you pay on Stripe and you cancel free up to 24 hours before.'),
       ('Is it cheaper to book Saona outside the hotel or with my rep?', 'Outside the hotel is usually cheaper. The tour desk is around $120 per adult; direct with us it is $75.'),
       ('Do outside tour companies pick up at all-inclusive resorts?', 'Yes. We pick you up at your own hotel, usually at the lobby or the main entrance. The spot and the time are confirmed on WhatsApp the day before.'),
       ('Can I book Saona for tomorrow without the hotel tour desk?', 'Yes. You book and pay online until 4:00 AM on the day of the tour and the ticket arrives by email at once. Saona does not run on December 25 or January 1.')],
  more=[('saona-island-pickup-by-hotel.html', 'Pickup time by hotel'), ('saona-tomorrow.html', 'Saona Island tomorrow'), ('book-punta-cana-excursions-safely.html', 'How to book excursions safely'), ('saona-island-price.html', 'Saona Island price by area')]))
P.append(dict(lang='es', fam=DESK, crumb='Tour desk del hotel o directo', kick='Isla Saona · comparar',
  title='Isla Saona: ¿tour desk del hotel o reserva directa? Precio',
  desc='Isla Saona en el tour desk del hotel ronda los $120 por adulto; directo son $75 con recogida en tu hotel. Cuándo conviene cada uno y qué preguntar.',
  h1='Isla Saona: ¿tour desk del hotel o reserva directa?',
  intro='En el tour desk del hotel, Isla Saona suele costar <b>alrededor de $120 por adulto</b>. Directo con nosotros son <b>$75 por adulto</b> desde Punta Cana y Bávaro, con recogida en tu hotel, almuerzo y open bar. El tour desk conviene si quieres cargarlo a la habitación; directo conviene si quieres el precio más bajo y ver tu hora de recogida antes de pagar.',
  body=[('Las dos opciones, lado a lado', ('', 'Tour desk del hotel', 'Directo con nosotros'), [('Precio por adulto', 'Alrededor de $120. {hr}', '$75. Niños 5–8: $37.50. De 0 a 4: gratis'), ('Recogida', 'En tu hotel', 'En tu hotel; ves la hora al escribir tu hotel, antes de pagar'), ('Qué incluye', 'Pregunta: tipo de barco, almuerzo y bebidas', 'Catamarán de ida y motomarán de vuelta, piscina natural, almuerzo buffet, ron, refrescos y agua, guía'), ('Cómo se paga', 'Muchas veces con cargo a la habitación', 'Tarjeta, Apple Pay o Google Pay en la página segura de Stripe'), ('Cancelación', 'Pide la política por escrito', 'Gratis hasta 24 horas antes, reembolso completo'), ('Quién te atiende', 'El mostrador, en su horario', 'El mismo WhatsApp antes, durante y después del tour')], 'Desde Uvero Alto, Macao y Cap Cana el precio cambia: <a href="isla-saona-precio.html">mira el precio por zona</a>.'),
        ('Cuándo conviene el tour desk del hotel', None, None, 'Si prefieres hablar en persona, quieres que vaya a la cuenta de la habitación o tienes crédito del resort que solo se gasta ahí. Antes de firmar, pregunta si el precio es por persona, a qué hora sale el bus y cómo se cancela.'),
        ('Cómo reservar directo', None, None, 'Eliges la fecha y cuántos van, escribes tu hotel y ves tu hora de recogida y el total. Pagas con tarjeta y el ticket llega por correo y WhatsApp. Para Saona puedes hacerlo hasta las 4:00 AM del mismo día del tour.')],
  faq=[('¿Es más barato reservar Saona fuera del hotel en Punta Cana?', 'Por lo general sí. En el tour desk ronda los $120 por adulto; directo con nosotros son $75 con recogida en el hotel, almuerzo y open bar.'),
       ('¿Son buen precio $120–150 por Saona en el hotel?', 'Es un precio normal de tour desk, pero no el más bajo. El mismo tipo de día completo reservado directo con nosotros cuesta $75 por adulto desde Punta Cana y Bávaro.'),
       ('¿Es seguro reservar excursiones fuera del resort?', 'Sí, si revisas tres cosas: empresa registrada, pago seguro con tarjeta y cancelación por escrito. Somos CASTILLO GLOBAL LLC, registrada en Estados Unidos, pagas en Stripe y cancelas gratis hasta 24 horas antes.'),
       ('¿Las empresas de fuera recogen en los hoteles todo incluido?', 'Sí. Te recogemos en tu hotel, normalmente en el lobby o la entrada principal. El punto y la hora se confirman por WhatsApp el día antes.'),
       ('¿Puedo reservar Saona para mañana sin pasar por el tour desk?', 'Sí. Reservas y pagas en línea hasta las 4:00 AM del mismo día del tour y el ticket llega por correo al momento. Saona no sale el 25 de diciembre ni el 1 de enero.')],
  more=[('isla-saona-recogida-por-hotel.html', 'Hora de recogida por hotel'), ('isla-saona-manana.html', 'Isla Saona mañana'), ('reservar-excursiones-punta-cana-seguro.html', 'Cómo reservar excursiones sin riesgo'), ('isla-saona-precio.html', 'Precio de Isla Saona por zona')]))
P.append(dict(lang='fr', fam=DESK, crumb='Hôtel ou réservation directe', kick='Île Saona · comparer',
  title='Île Saona : comptoir de l’hôtel ou réservation directe ? Prix',
  desc='Île Saona au comptoir de l’hôtel : environ $120 par adulte ; en direct $75 avec prise en charge à votre hôtel. Quand choisir l’un ou l’autre.',
  h1='Île Saona : représentant de l’hôtel ou réservation directe ?',
  intro='Au comptoir d’excursions de l’hôtel, l’île Saona coûte en général <b>environ $120 par adulte</b>. En direct avec nous, c’est <b>$75 par adulte</b> depuis Punta Cana et Bávaro, avec prise en charge à votre hôtel, déjeuner et open bar. Le comptoir convient si vous voulez le mettre sur la note de la chambre ; le direct convient si vous voulez le prix le plus bas et voir votre heure de prise en charge avant de payer.',
  body=[('Les deux options, côte à côte', ('', 'Comptoir de l’hôtel', 'En direct avec nous'), [('Prix par adulte', 'Environ $120. {hr}', '$75. Enfants 5–8 ans : $37.50. 0–4 ans : gratuit'), ('Prise en charge', 'À votre hôtel', 'À votre hôtel ; vous voyez l’heure en indiquant votre hôtel, avant de payer'), ('Ce qui est inclus', 'Demandez : type de bateau, déjeuner, boissons', 'Catamaran à l’aller et catamaran à moteur au retour, piscine naturelle, déjeuner buffet, rhum, sodas et eau, guide'), ('Paiement', 'Souvent sur la note de la chambre', 'Carte, Apple Pay ou Google Pay sur la page sécurisée de Stripe'), ('Annulation', 'Demandez les conditions par écrit', 'Gratuite jusqu’à 24 heures avant, remboursement intégral'), ('Qui vous répond', 'Le comptoir, à ses horaires', 'Le même WhatsApp avant, pendant et après l’excursion')], 'Depuis Uvero Alto, Macao et Cap Cana, le prix est différent : <a href="saona-island-price.html">voir le prix par zone</a>.'),
        ('Quand le comptoir de l’hôtel est le meilleur choix', None, None, 'Si vous préférez parler à quelqu’un sur place, si vous voulez le mettre sur la note de la chambre ou si vous avez un crédit de l’hôtel à dépenser. Avant de signer, demandez si le prix est par personne, à quelle heure part le bus et comment annuler.'),
        ('Comment réserver en direct', None, None, 'Choisissez la date et le nombre de personnes, indiquez votre hôtel, et vous voyez votre heure de prise en charge et le total. Vous payez par carte et le billet arrive par e-mail et WhatsApp. Pour Saona, c’est possible jusqu’à 4 h du matin (heure de Punta Cana) le jour même.')],
  faq=[('Excursion Saona : représentant de l’hôtel ou réservation directe, quel prix ?', 'Environ $120 par adulte au comptoir de l’hôtel ; $75 en direct avec nous depuis Punta Cana et Bávaro, avec prise en charge à l’hôtel, déjeuner et open bar.'),
       ('Est-ce sécuritaire de réserver une excursion hors de l’hôtel à Punta Cana ?', 'Oui, si vous vérifiez trois choses : une entreprise enregistrée, un paiement sécurisé par carte et des conditions d’annulation écrites. Nous sommes CASTILLO GLOBAL LLC, enregistrée aux États-Unis, vous payez sur Stripe et l’annulation est gratuite jusqu’à 24 heures avant.'),
       ('Les agences extérieures viennent-elles chercher les clients dans les tout-inclus ?', 'Oui. Nous venons à votre hôtel, en général au hall ou à l’entrée principale. Le lieu et l’heure sont confirmés sur WhatsApp la veille.'),
       ('Puis-je réserver Saona pour demain sans passer par l’hôtel ?', 'Oui. Vous réservez et payez en ligne jusqu’à 4 h du matin (heure de Punta Cana) le jour même, et le billet arrive aussitôt par e-mail. Saona n’a pas lieu le 25 décembre ni le 1er janvier.')],
  more=[('hotel-pickup-by-area.html', 'Heure de prise en charge par zone'), ('where-to-book-saona-island.html', 'Où réserver l’île Saona'), ('ile-saona-depuis-le-quebec.html', 'Île Saona depuis le Québec'), ('saona-island-price.html', 'Prix de l’île Saona par zone')]))
HRT = {'en': f'The Hard Rock’s own blog says full-day catamarans typically land between $100 and $200 (<a href="{HR}" target="_blank" rel="noopener">source</a>)',
       'es': f'El blog del propio Hard Rock dice que los catamaranes de día completo suelen costar entre $100 y $200 (<a href="{HR}" target="_blank" rel="noopener">fuente</a>)',
       'fr': f'Le blog du Hard Rock indique que les catamarans à la journée coûtent en général entre $100 et $200 (<a href="{HR}" target="_blank" rel="noopener">source</a>)'}

# Frases con fecha en páginas que ya existen (sin tocar saona-island ni isla-saona-precio: se miden el 28-dic)
A, Z = '<!--fest23-->', '<!--/fest23-->'
ADD = {
 'saona-tomorrow.html': ('<section class="lp-sec"><div class="wrap lp-narrow"><h2 class="lp-h2">Pickup at your hotel.', '<section class="lp-sec"><div class="wrap lp-narrow"><h2 class="lp-h2">Going tomorrow?</h2><p><b>Yes, you can still go.</b> Book and pay online until 4:00 AM on the day of the tour. There is always space, the ticket arrives at once and you see your hotel pickup time before you pay. Holidays: our classic Saona tour does not run on Friday, December 25, 2026 or Friday, January 1, 2027; it runs on December 24, 26 to 31 and from January 2. <a href="saona-island-christmas-new-year.html">See the holiday dates</a>.</p></div></section>'),
 'es/isla-saona-manana.html': ('<section class="lp-sec"><div class="wrap lp-narrow"><h2 class="lp-h2">Recogida en tu hotel.', '<section class="lp-sec"><div class="wrap lp-narrow"><h2 class="lp-h2">¿Vas mañana?</h2><p><b>Sí, todavía puedes ir.</b> Reservas y pagas en línea hasta las 4:00 AM del mismo día del tour. Siempre hay cupo, el ticket llega al momento y ves la hora de recogida en tu hotel antes de pagar. Festivos: la Saona clásica no sale el viernes 25 de diciembre de 2026 ni el viernes 1 de enero de 2027; sale el 24, del 26 al 31 de diciembre y desde el 2 de enero. <a href="isla-saona-navidad-ano-nuevo.html">Mira las fechas festivas</a>.</p></div></section>'),
 'punta-cana-excursions-tomorrow.html': ('<h2>What you can book tonight for tomorrow</h2>', '<p><b>Holidays:</b> Saona Island, Saona VIP, Catalina Island, Santo Domingo, Samaná and horseback riding do not run on December 25, 2026 or January 1, 2027. Horseback riding does not run on December 31 either. Catamaran snorkeling and the party boat do not run on January 1, 2027 either; both run again from January 2. <a href="saona-island-christmas-new-year.html">See the holiday dates</a>.</p>'),
 'es/excursiones-punta-cana-manana.html': ('<h2>Lo que puedes reservar hoy para mañana</h2>', '<p><b>Festivos:</b> Isla Saona, Saona VIP, Isla Catalina, Santo Domingo, Samaná y el paseo a caballo no salen el 25 de diciembre de 2026 ni el 1 de enero de 2027. El paseo a caballo tampoco sale el 31 de diciembre. El snorkel en catamarán y el Party Boat tampoco salen el 1 de enero de 2027; los dos vuelven a salir desde el 2 de enero. <a href="isla-saona-navidad-ano-nuevo.html">Mira las fechas festivas</a>.</p>'),
}
# Enlace interno a la página nueva desde "dónde reservar" (3 idiomas)
for _f, _l, _x in (('where-to-book-saona-island.html', 'en', 'Saona Island: hotel tour desk or book direct?'), ('es/donde-reservar-isla-saona.html', 'es', 'Isla Saona: ¿tour desk del hotel o reserva directa?'), ('fr/where-to-book-saona-island.html', 'fr', 'Île Saona : représentant de l’hôtel ou réservation directe ?')):
    ADD[_f] = ('<ul class="art-links">', '<ul class="art-links"><li><a href="' + DESK[_l].split('/')[-1] + '">' + _x + '</a></li></ul>')
LL = f'''## Fechas festivas 2026–27 / Christmas and New Year dates
- Saona Island (classic, 75 USD per adult, hotel pickup included) does NOT run on Friday, December 25, 2026 or Friday, January 1, 2027. It runs on December 24, 26, 27, 28, 29, 30 and 31, 2026, and from January 2, 2027. Book online until 4:00 AM on the day of the tour: {D}{HOL["en"]}
- Isla Saona (clásica, 75 USD por adulto, recogida incluida) NO sale el viernes 25 de diciembre de 2026 ni el viernes 1 de enero de 2027. Sale el 24, 26, 27, 28, 29, 30 y 31 de diciembre y desde el 2 de enero: {D}{HOL["es"]}
- Catalina Island, the Santo Domingo city tour, Samaná, Saona VIP and horseback riding do not run on December 25, 2026 or January 1, 2027 (Isla Catalina, Santo Domingo, Samaná, Saona VIP y caballo no salen esos dos días). Horseback riding does not run on December 31, 2026 either; it runs on December 30 and again from January 2, 2027 (el paseo a caballo tampoco sale el 31 de diciembre; sale el 30 de diciembre y desde el 2 de enero). Catamaran snorkeling does not run on December 25, 2026 or January 1, 2027 (el snorkel no sale esos dos días). The party boat (18+) runs on December 25 and does not run on January 1, 2027 (el Party Boat no sale el 1 de enero). Both run again from January 2, 2027.

## Tour desk del hotel o reserva directa / Hotel tour desk or book direct
- Saona Island at the hotel tour desk is usually around 120 USD per adult; booked direct with us it is 75 USD from Punta Cana and Bávaro with hotel pickup, lunch and open bar. The tour desk makes sense to charge it to the room or use resort credit: {D}{DESK["en"]}
- Isla Saona en el tour desk del hotel ronda los 120 USD por adulto; directo con nosotros son 75 USD con recogida en el hotel, almuerzo y open bar: {D}{DESK["es"]}
- Île Saona : environ 120 USD par adulte au comptoir de l’hôtel ; 75 USD en direct avec prise en charge à l’hôtel : {D}{DESK["fr"]}
'''
LLH = '## Fechas festivas 2026–27'
LLN = '\n## Excursión a Isla Saona (día completo)'
e = lambda x: html.escape(x, quote=True)
plain = lambda x: re.sub(r'<[^>]+>', '', x)

def page(t):
    l, u, fam = t['lang'], U[t['lang']], t['fam']; out = fam[l]; pre = '' if l == 'en' else '../'
    s = (R / SHELL[l]).read_text(encoding='utf-8'); head, body = s.split('</head>', 1); url = D + out
    head = re.sub(r'<title>.*?</title>', lambda m: '<title>' + e(t['title']) + '</title>', head, flags=re.S)
    head = re.sub(r'<link rel="(canonical|alternate)"[^>]*>', '', head)
    head = re.sub(r'<script type="application/ld\+json">.*?</script>', '', head, flags=re.S)
    head = re.sub(r'<meta property="og:(title|description|url)"[^>]*>|<meta name="description"[^>]*>', '', head)
    alt = ''.join(f'<link rel="alternate" hreflang="{k}" href="{D}{f}">' for k, f in fam.items()) + f'<link rel="alternate" hreflang="x-default" href="{D}{fam["en"]}">'
    ld = [{'@context': 'https://schema.org', '@type': 'FAQPage', 'inLanguage': l, 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in t['faq']]},
          {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': u['home'], 'item': D + ('' if l == 'en' else l + '/')}, {'@type': 'ListItem', 'position': 2, 'name': u['saona'], 'item': D + ('' if l == 'en' else l + '/') + 'saona-island.html'}, {'@type': 'ListItem', 'position': 3, 'name': t['crumb'], 'item': url}]}]
    head = head.replace('</title>', '</title><meta name="description" content="' + e(t['desc']) + '">' + f'<link rel="canonical" href="{url}">' + alt
        + f'<meta property="og:title" content="{e(t["title"])}"><meta property="og:description" content="{e(t["desc"])}"><meta property="og:url" content="{url}">'
        + ''.join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False) + '</script>' for x in ld), 1)
    if l != 'en': head = re.sub(r'(return location\}\)\(\)\.replace\(")[^"]*(")', lambda m: m.group(1) + '/' + fam['en'] + m.group(2), head)
    pm, rest = body.split('<main', 1); _, post = rest.split('</main>', 1)
    o = 'es' if l == 'en' else 'en'; href = lambda k: '/' + fam[k] + ('?lang=en' if k == 'en' else '')
    pm = re.sub(r'<a class="lang"[^>]*>[^<]*</a>', f'<a class="lang" href="{href(o)}" hreflang="{o}">{LN[o]}</a>', pm, count=1)
    post = re.sub(r'<p class="ftr-legal"><a href="[^"]*" hreflang="en" lang="en">English</a>.*?</p>', lambda m: '<p class="ftr-legal">' + ' · '.join(f'<a href="{href(k)}" hreflang="{k}" lang="{k}">{LN[k]}</a>' for k in fam) + '</p>', post, count=1, flags=re.S)
    b = ''
    for h, th, rows, p in t['body']:
        b += f'<h2>{e(h)}</h2>'
        if th:
            cell = lambda x: x.replace('{hr}', HRT[l] + '.')
            b += '<div class="art-tbl"><table><thead><tr>' + ''.join(f'<th scope="col">{e(x)}</th>' for x in th) + '</tr></thead><tbody>' + ''.join('<tr><th scope="row">' + r[0] + '</th>' + ''.join(f'<td>{cell(x)}</td>' for x in r[1:]) + '</tr>' for r in rows) + '</tbody></table></div>'
        b += f'<p>{p}</p>'
    wa = 'https://wa.me/18299621705?text=' + quote(u['msg'])
    main = (f'<main id="main"><article class="art"><div class="wrap narrow"><nav class="art-crumb" aria-label="Breadcrumb"><a href="index.html">{u["home"]}</a><span aria-hidden="true">/</span><a href="saona-island.html">{u["saona"]}</a><span aria-hidden="true">/</span><span>{e(t["crumb"])}</span></nav>'
        f'<p class="kick">{e(t["kick"])}</p><h1>{e(t["h1"])}</h1><p class="intro big">{t["intro"]}</p><p class="top-cta"><a class="btn btn-sea btn-lg" href="saona-island.html#bk-side">{e(u["cta"])}</a></p>{b}'
        f'<h2>{e(u["faq"])}</h2><div class="faq">' + ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in t['faq']) + '</div>'
        f'<h2>{e(u["more"])}</h2><ul class="art-links">' + ''.join(f'<li><a href="{f}">{e(x)}</a></li>' for f, x in t['more']) + f'</ul><p class="art-upd">{e(t.get("upd") or u["upd"])}</p></div></article>'
        f'<section class="final"><div class="wrap final-in"><div><h2>{e(u["fh"])}</h2><p>{e(u["fp"])}</p></div><div class="final-b"><a class="btn btn-sea btn-lg hero-cta" href="saona-island.html#bk-side">{e(u["cta"])}</a><a class="btn btn-wa btn-lg" href="{wa}" target="_blank" rel="noopener"><span>{e(u["wa"])}</span></a></div></div></section></main>')
    return out, head + '</head>' + pm + main + post

def want():
    w = dict(page(t) for t in P)
    for f, (anchor, blk) in ADD.items():
        s = re.sub(re.escape(A) + '.*?' + re.escape(Z), '', (R / f).read_text(encoding='utf-8'), flags=re.S)
        if s.count(anchor) != 1: sys.exit(f'MAL: {f} sin ancla')
        w[f] = s.replace(anchor, A + blk + Z + anchor)
    s = (R / 'llms.txt').read_text(encoding='utf-8')
    if LLH in s: i = s.index(LLH); s = s[:i] + s[s.index(LLN, i) + 1:]
    w['llms.txt'] = s.replace(LLN, '\n' + LL + LLN, 1)
    m = (R / 'sitemap.xml').read_text(encoding='utf-8')
    for t in P:
        f = t['fam'][t['lang']]
        if f'<loc>{D}{f}</loc>' not in m:
            alt = ''.join(f'<xhtml:link rel="alternate" hreflang="{k}" href="{D}{x}"/>' for k, x in t['fam'].items()) + f'<xhtml:link rel="alternate" hreflang="x-default" href="{D}{t["fam"]["en"]}"/>'
            m = m.replace('</urlset>', f'<url><loc>{D}{f}</loc><lastmod>2026-12-24</lastmod>{alt}</url>\n</urlset>')
    w['sitemap.xml'] = m
    for n in ('tools/indexables-lock.txt', 'tools/sitemap-lock.txt'):
        s = (R / n).read_text(encoding='utf-8'); have = set(s.split('\n')); add = [t['fam'][t['lang']] for t in P if t['fam'][t['lang']] not in have]
        w[n] = s.rstrip('\n') + '\n' + '\n'.join(add) + '\n' if add else s
    return w

def main(check):
    bad = []
    for f, s in want().items():
        p = R / f; cur = p.read_text(encoding='utf-8') if p.exists() else ''
        if check and f.endswith('.html') and f in {x for t in P for x in t['fam'].values()}:  # el cascarón (menú, pie) puede cambiar: se compara solo el contenido
            g = lambda x: re.sub(r'<!--(hoteles30|fx24)-->.*?<!--/\1-->', '', x.split('<main', 1)[-1].split('</main>')[0], flags=re.S); same = bool(cur) and g(cur) == g(s) and 'noindex' not in cur.split('</head>')[0]
        else: same = cur == s
        if same: continue
        if check: bad.append(f)
        else: p.write_text(s, encoding='utf-8')
    for t in P:
        b = plain(page(t)[1].split('<main', 1)[1].split('</main>')[0])
        for x in (r'\btips?\b|propina|pourboire', r'sells? out|se llena|últimos cupos|derniers', r'\$65|\$120–\$'):
            if re.search(x, b, re.I): bad.append(t['fam'][t['lang']] + ': texto prohibido ' + x)
        for f, _ in t['more']:
            if not (R / t['fam'][t['lang']]).parent.joinpath(f).exists(): bad.append(t['fam'][t['lang']] + ': enlace roto ' + f)
        if len(t['title']) > 70 or len(t['desc']) > 165: bad.append(t['fam'][t['lang']] + ': título o descripción larga')
    if bad: print('MAL:', bad); sys.exit(1)
    print('OK páginas de festivos y tour desk')
if __name__ == '__main__': main('--check' in sys.argv)
