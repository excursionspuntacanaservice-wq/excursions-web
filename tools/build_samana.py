#!/usr/bin/env python3
"""Genera samana.html (EN) y es/de/fr/it/samana.html con reserva web completa.
Esqueleto: santo-domingo.html de cada idioma (mismos formularios, modal, pie y scripts).
Precio: $110 adulto, $55 niño 5–8, 0–4 gratis. No sale los domingos (app.js bloquea el día).
El cobro va a Make 7323348 (SAM_HOOK en app.js). Editar AQUÍ, no las páginas a mano.
"""
import json, re, html, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = 'https://excursionspuntacana.net/'
LANGS = ['en', 'es', 'de', 'fr', 'it']
def url(l): return BASE + ('' if l == 'en' else l + '/') + 'samana.html'
def src_path(l): return os.path.join(ROOT, 'santo-domingo.html' if l == 'en' else l + '/santo-domingo.html')
def out_path(l): return os.path.join(ROOT, 'samana.html' if l == 'en' else l + '/samana.html')

IC = {
 'bus': '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><rect x="4" y="3.5" width="16" height="14" rx="2.5"/><path d="M4 11h16M8 17.5V20M16 17.5V20M8 14.5h.01M16 14.5h.01"/></svg>',
 'person': '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="8" r="3.6"/><path d="M5 20a7 7 0 0 1 14 0"/></svg>',
 'fork': '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 3v8M4.8 3v5a2.2 2.2 0 0 0 4.4 0V3M7 11v10M17.5 3c-1.9 0-3.3 2.2-3.3 5.5V13h3.3v8"/></svg>',
 'pin': '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s-6.5-5.6-6.5-11a6.5 6.5 0 0 1 13 0c0 5.4-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.4"/></svg>',
 'clock': '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
 'kids': '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><circle cx="9" cy="7.5" r="3"/><path d="M3.5 19a5.5 5.5 0 0 1 11 0"/><circle cx="17" cy="9.5" r="2.3"/><path d="M15.6 14.1A4.5 4.5 0 0 1 21 18.5"/></svg>',
 'home': '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M3.5 11 12 4l8.5 7M6 9.5V20h12V9.5M10 20v-5h4v5"/></svg>',
 'wave': '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M2.5 15c2 0 2-1.5 4-1.5s2 1.5 4 1.5 2-1.5 4-1.5 2 1.5 4 1.5 2-1.5 3-1.5M2.5 19c2 0 2-1.5 4-1.5s2 1.5 4 1.5 2-1.5 4-1.5 2 1.5 4 1.5 2-1.5 3-1.5M12 3v7M9 7l3 3 3-3"/></svg>',
}
ITI_IC = ['bus', 'wave', 'person', 'wave', 'fork', 'wave', 'home']

C = {}
C['en'] = dict(
 tour_l='Samaná & Cayo Levantado',
 title='Samaná & Cayo Levantado Tour from Punta Cana – $110, Book Online',
 desc='Full day: boat to the Samaná peninsula, horseback ride to El Limón waterfall, Dominican lunch and Cayo Levantado. $110 per adult, hotel pickup. Every day except Sunday.',
 crumb='Tours', alt_hero='Cayo Levantado beach in Samaná', eyebrow='Waterfall · horseback · island',
 h1='Samaná &amp; Cayo Levantado from Punta Cana',
 lede='El Limón waterfall on horseback, a typical Dominican lunch and an afternoon on the white sand of Cayo Levantado.',
 per='per adult', kids='Kids 5–8 $55<br>0–4 free · 9+ adult price', kids1='Kids 5–8 $55 · 0–4 free · 9+ adult price',
 trust='Every day except Sunday · Nothing to pay at pickup · WhatsApp in English',
 inc=[('person','El Limón waterfall on horseback','Safari truck up the mountain, then horses'),('wave','Cayo Levantado','1 h 30 min on the island, by catamaran'),('fork','Typical Dominican lunch','Included'),('pin','Hotel pickup included','Punta Cana &amp; Bávaro · guide in your language')],
 tom='Samaná runs every day except Sunday. Book online until 10:00 PM the day before.',
 pk_trust=('Hotel pickup included','Punta Cana &amp; Bávaro · time confirmed the day before'),
 gal=['El Limón waterfall in Samaná','Cayo Levantado beach','Horseback ride to El Limón waterfall'],
 k_over='Overview', h_over='Waterfall, horses and an island in one day',
 intro='We pick you up at your hotel and drive through Miches to La Cañita, where a boat takes you across to the Samaná peninsula. A safari truck climbs the mountain and you ride on horseback to El Limón waterfall, one of the tallest in the Caribbean, to swim and take photos. After a typical Dominican lunch, a catamaran takes you to Cayo Levantado for 1 h 30 min of white sand and turquoise water. Then back to your hotel.',
 book_btn='Book Samaná · $110',
 glance=[('clock','Full day','Early pickup, time confirmed the day before'),('bus','Transport and guide','Included, guide in your language'),('fork','Lunch included','Typical Dominican food'),('kids','Kids welcome','5–8 half price, 0–4 free')],
 k_facts='Quick facts', h_facts='Samaná tour: the key facts',
 facts=[('Price','$110 per adult (9+) · $55 kids 5–8 · 0–4 free'),('Days','Every day except Sunday'),('Duration','Full day; early pickup. The exact time is confirmed the day before, once the operator confirms it'),('Included','Hotel pickup and drop-off, transport, guide in your language, boat ride, safari truck, horseback ride to El Limón waterfall, typical Dominican lunch, Cayo Levantado'),('Not included','Tips (optional)'),('Booking','Online until 10:00 PM Punta Cana time the day before; ticket by email right after paying'),('Cancellation','Free up to 24 hours before, full refund; one free date change up to 24 hours before'),('Payment','Card on Stripe&#x27;s secure checkout, in USD; nothing to pay at pickup')],
 k_iti='Itinerary', h_iti='How the day goes',
 iti=[('Early','Pickup at your hotel','Drive through Miches and Dominican villages to La Cañita. We confirm your pickup time the day before.'),('Morning','Boat to Samaná','From La Cañita across the bay to the Samaná peninsula.'),('Late morning','El Limón waterfall','Safari truck up the mountain, then on horseback to the waterfall: swim, photos and nature.'),('Midday','Back to the dock','On horseback and by safari truck.'),('Lunch','Typical Dominican lunch','Included.'),('Afternoon','Cayo Levantado','Catamaran to the island: white sand and turquoise water, 1 h 30 min.'),('Evening','Back to your hotel','Boat to La Cañita and the drive back.')],
 k_gtk='Good to know',
 gtk=[('Long day?','Yes, it is a full day with an early start. It is the most complete day trip from Punta Cana.'),('Sunday?','Samaná does not run on Sundays. Pick Saturday or Monday instead.'),('Kids?','0–4 free, 5–8 half price, 9+ adult price.'),('Extra costs?','None. Transport, boats, horses, lunch and Cayo Levantado are included; tips are optional.')],
 k_inc='What’s included', h_inc='One price, no surprises', inc_h='What\'s included', notinc_h='Not included',
 inc_list=[('bus','Hotel pickup and drop-off'),('person','Guide in your language'),('wave','Boat ride and catamaran'),('bus','Safari truck'),('person','Horseback ride to El Limón waterfall'),('fork','Typical Dominican lunch'),('wave','Cayo Levantado')],
 notinc=['Tips (optional)'], bring_h='What to bring', bring=['Swimsuit and towel','Sunscreen and a cap','Shoes that can get wet'],
 know_h='Good to know', know=['Not staying in Punta Cana or Bávaro? Ask us on WhatsApp before booking.'],
 faq_h='Questions and policies', faq_more='Guide: <a href="samana-tour-price.html">Samaná tour price and what’s included</a> · <a href="how-to-book-and-pay.html">how to book and pay from your country</a>',
 faq=[('Can I book Samaná online?','Yes. Pick your date, pay securely by card on Stripe and get your ticket by email right away. No WhatsApp needed.'),('How much is the Samaná tour from Punta Cana?','$110 per adult and $55 per child aged 5 to 8, with hotel pickup in Punta Cana and Bávaro, transport, guide, boats, horseback ride, lunch and Cayo Levantado. Children 0 to 4 go free and from age 9 they pay the adult price.'),('Which days does it run?','Every day except Sunday.'),('What time is pickup?','Early in the morning; it is a full day. We confirm your exact pickup time the day before, once the operator confirms it.'),('Is the horseback ride included?','Yes. A safari truck takes you up the mountain and you ride on horseback to El Limón waterfall and back.'),('How do I pay? Is it safe?','By card, on a secure Stripe checkout page. Stripe emails your receipt right away and we email your ticket right after. We don&#x27;t take cash at pickup.'),('Can I cancel or change the date?','Cancel up to 24 hours before for a full refund. You can also move your date once, free, up to 24 hours before. Less than 24 hours before, there&#x27;s no refund.'),('Do I need my room number?','No. Your hotel name is enough to book.')],
 final_h='Ready for Samaná?', final_p='Pick your date, pay securely and get your ticket by email. Free cancellation up to 24 hours before.',
 wa_book="Hi! I'd like to book the Samaná & Cayo Levantado tour", wa_q='Hi! I have a question about the Samaná & Cayo Levantado tour',
 bc='Samaná & Cayo Levantado', adult_o='Adult (9+)', child_o='Child 5–8', locale='en_US')

C['es'] = dict(
 tour_l='Samaná y Cayo Levantado',
 title='Tour a Samaná y Cayo Levantado desde Punta Cana – $110, reserva online',
 desc='Día completo: barco a la península de Samaná, caballo al Salto del Limón, almuerzo dominicano y Cayo Levantado. $110 por adulto, recogida en tu hotel. Todos los días menos el domingo.',
 crumb='Excursiones', alt_hero='Playa de Cayo Levantado en Samaná', eyebrow='Salto · caballos · isla',
 h1='Samaná y Cayo Levantado desde Punta Cana',
 lede='El Salto del Limón a caballo, almuerzo típico dominicano y una tarde en la arena blanca de Cayo Levantado.',
 per='por adulto', kids='Niños 5–8 $55<br>0–4 gratis · 9+ precio adulto', kids1='Niños 5–8 $55 · 0–4 gratis · 9+ precio adulto',
 trust='Todos los días menos el domingo · Nada que pagar en la recogida · WhatsApp en español',
 inc=[('person','Salto del Limón a caballo','Camión safari a la montaña y luego caballos'),('wave','Cayo Levantado','1 h 30 min en la isla, en catamarán'),('fork','Almuerzo típico dominicano','Incluido'),('pin','Recogida en tu hotel','Punta Cana y Bávaro · guía en tu idioma')],
 tom='Samaná sale todos los días menos el domingo. Reserva online hasta las 10:00 PM del día antes.',
 pk_trust=('Recogida en tu hotel','Punta Cana y Bávaro · hora confirmada el día antes'),
 gal=['Salto del Limón en Samaná','Playa de Cayo Levantado','Paseo a caballo al Salto del Limón'],
 k_over='Resumen', h_over='Salto, caballos e isla en un solo día',
 intro='Te recogemos en tu hotel y vamos por Miches hasta La Cañita, donde un barco cruza a la península de Samaná. Un camión safari sube la montaña y sigues a caballo hasta el Salto del Limón, uno de los más altos del Caribe, para bañarte y tomar fotos. Tras un almuerzo típico dominicano, un catamarán te lleva a Cayo Levantado: 1 h 30 min de arena blanca y agua turquesa. Luego, regreso a tu hotel.',
 book_btn='Reservar Samaná · $110',
 glance=[('clock','Día completo','Recogida temprano, hora confirmada el día antes'),('bus','Transporte y guía','Incluidos, guía en tu idioma'),('fork','Almuerzo incluido','Comida típica dominicana'),('kids','Niños bienvenidos','5–8 mitad de precio, 0–4 gratis')],
 k_facts='Datos clave', h_facts='Tour a Samaná: lo esencial',
 facts=[('Precio','$110 por adulto (9+) · $55 niños 5–8 · 0–4 gratis'),('Días','Todos los días menos el domingo'),('Duración','Día completo; recogida temprano. La hora exacta se confirma el día antes, cuando la confirma el operador'),('Incluye','Recogida y regreso al hotel, transporte, guía en tu idioma, paseo en barco, camión safari, caballo al Salto del Limón, almuerzo típico dominicano, Cayo Levantado'),('No incluye','Propinas (opcionales)'),('Reserva','Online hasta las 10:00 PM (hora de Punta Cana) del día antes; ticket por correo al pagar'),('Cancelación','Gratis hasta 24 horas antes, reembolso completo; un cambio de fecha gratis hasta 24 horas antes'),('Pago','Con tarjeta en la página segura de Stripe, en USD; nada que pagar en la recogida')],
 k_iti='Itinerario', h_iti='Así es el día',
 iti=[('Temprano','Recogida en tu hotel','Por Miches y pueblos dominicanos hasta La Cañita. Te confirmamos la hora el día antes.'),('Mañana','Barco a Samaná','De La Cañita, cruzando la bahía, a la península de Samaná.'),('Media mañana','Salto del Limón','Camión safari a la montaña y luego a caballo hasta el salto: baño, fotos y naturaleza.'),('Mediodía','Vuelta al muelle','A caballo y en camión safari.'),('Almuerzo','Almuerzo típico dominicano','Incluido.'),('Tarde','Cayo Levantado','Catamarán a la isla: arena blanca y agua turquesa, 1 h 30 min.'),('Al final','Regreso al hotel','Barco a La Cañita y transporte de vuelta.')],
 k_gtk='Bueno saber',
 gtk=[('¿Día largo?','Sí, es un día completo y se sale temprano. Es la excursión más completa desde Punta Cana.'),('¿Domingo?','Samaná no sale los domingos. Elige el sábado o el lunes.'),('¿Niños?','0–4 gratis, 5–8 mitad de precio, 9+ precio adulto.'),('¿Costos extra?','Ninguno. Transporte, barcos, caballos, almuerzo y Cayo Levantado incluidos; propinas opcionales.')],
 k_inc='Qué incluye', h_inc='Un precio, sin sorpresas', inc_h='Incluye', notinc_h='No incluye',
 inc_list=[('bus','Recogida y regreso al hotel'),('person','Guía en tu idioma'),('wave','Paseo en barco y catamarán'),('bus','Camión safari'),('person','Caballo al Salto del Limón'),('fork','Almuerzo típico dominicano'),('wave','Cayo Levantado')],
 notinc=['Propinas (opcionales)'], bring_h='Qué llevar', bring=['Traje de baño y toalla','Protector solar y gorra','Calzado que se pueda mojar'],
 know_h='Bueno saber', know=['¿No te alojas en Punta Cana o Bávaro? Escríbenos por WhatsApp antes de reservar.'],
 faq_h='Preguntas y condiciones', faq_more='Guía: <a href="tour-samana-precio.html">precio del tour a Samaná y qué incluye</a>',
 faq=[('¿Puedo reservar Samaná online?','Sí. Eliges la fecha, pagas con tarjeta en la página segura de Stripe y recibes tu ticket por correo al momento. No hace falta WhatsApp.'),('¿Cuánto cuesta el tour a Samaná desde Punta Cana?','$110 por adulto y $55 por niño de 5 a 8 años, con recogida en hoteles de Punta Cana y Bávaro, transporte, guía, barcos, caballo, almuerzo y Cayo Levantado. De 0 a 4 años gratis y desde 9 años pagan como adulto.'),('¿Qué días sale?','Todos los días menos el domingo.'),('¿A qué hora es la recogida?','Temprano en la mañana; es un día completo. Te confirmamos la hora exacta el día antes, cuando la confirma el operador.'),('¿El paseo a caballo está incluido?','Sí. Un camión safari sube la montaña y vas a caballo hasta el Salto del Limón y de vuelta.'),('¿Cómo pago? ¿Es seguro?','Con tarjeta, en la página segura de Stripe. Stripe te envía el recibo al momento y nosotros el ticket justo después. No cobramos en efectivo en la recogida.'),('¿Puedo cancelar o cambiar la fecha?','Cancela hasta 24 horas antes con reembolso completo. También puedes cambiar la fecha una vez, gratis, hasta 24 horas antes. Con menos de 24 horas no hay reembolso.'),('¿Necesito el número de habitación?','No. Con el nombre del hotel basta para reservar.')],
 final_h='¿Listo para Samaná?', final_p='Elige tu fecha, paga seguro y recibe tu ticket por correo. Cancelación gratis hasta 24 horas antes.',
 wa_book='¡Hola! Quiero reservar el tour a Samaná y Cayo Levantado', wa_q='¡Hola! Tengo una pregunta sobre el tour a Samaná y Cayo Levantado',
 bc='Samaná y Cayo Levantado', adult_o='Adulto (9+)', child_o='Niño 5–8', locale='es_ES')

C['de'] = dict(
 tour_l='Samaná & Cayo Levantado',
 title='Samaná & Cayo Levantado ab Punta Cana – $110, online buchen',
 desc='Ganzer Tag: Boot zur Halbinsel Samaná, Ausritt zum Wasserfall El Limón, dominikanisches Mittagessen und Cayo Levantado. $110 pro Erwachsenem, Abholung am Hotel. Täglich außer sonntags.',
 crumb='Ausflüge', alt_hero='Strand von Cayo Levantado in Samaná', eyebrow='Wasserfall · Pferde · Insel',
 h1='Samaná &amp; Cayo Levantado ab Punta Cana',
 lede='Zu Pferd zum Wasserfall El Limón, typisch dominikanisches Mittagessen und ein Nachmittag am weißen Sand von Cayo Levantado.',
 per='pro Erwachsenem', kids='Kinder 5–8 $55<br>0–4 gratis · ab 9 Erwachsenenpreis', kids1='Kinder 5–8 $55 · 0–4 gratis · ab 9 Erwachsenenpreis',
 trust='Täglich außer sonntags · Bei Abholung nichts zu zahlen · WhatsApp auf Deutsch',
 inc=[('person','Wasserfall El Limón zu Pferd','Safari-Truck auf den Berg, dann zu Pferd'),('wave','Cayo Levantado','1 Std. 30 Min. auf der Insel, per Katamaran'),('fork','Dominikanisches Mittagessen','Inklusive'),('pin','Abholung am Hotel inklusive','Punta Cana &amp; Bávaro · Guide in Ihrer Sprache')],
 tom='Samaná fährt täglich außer sonntags. Online buchbar bis 22:00 Uhr am Vortag.',
 pk_trust=('Abholung am Hotel inklusive','Punta Cana &amp; Bávaro · Uhrzeit am Vortag bestätigt'),
 gal=['Wasserfall El Limón in Samaná','Strand von Cayo Levantado','Ausritt zum Wasserfall El Limón'],
 k_over='Überblick', h_over='Wasserfall, Pferde und Insel an einem Tag',
 intro='Wir holen Sie am Hotel ab und fahren über Miches nach La Cañita, wo ein Boot Sie zur Halbinsel Samaná bringt. Ein Safari-Truck fährt auf den Berg, und zu Pferd geht es zum Wasserfall El Limón, einem der höchsten der Karibik – zum Baden und für Fotos. Nach einem typisch dominikanischen Mittagessen bringt Sie ein Katamaran nach Cayo Levantado: 1 Std. 30 Min. weißer Sand und türkisfarbenes Wasser. Danach zurück zum Hotel.',
 book_btn='Samaná buchen · $110',
 glance=[('clock','Ganzer Tag','Frühe Abholung, Uhrzeit am Vortag bestätigt'),('bus','Transport und Guide','Inklusive, Guide in Ihrer Sprache'),('fork','Mittagessen inklusive','Typisch dominikanisch'),('kids','Kinder willkommen','5–8 halber Preis, 0–4 gratis')],
 k_facts='Kurz und knapp', h_facts='Samaná-Ausflug: das Wichtigste',
 facts=[('Preis','$110 pro Erwachsenem (ab 9) · $55 Kinder 5–8 · 0–4 gratis'),('Tage','Täglich außer sonntags'),('Dauer','Ganzer Tag; frühe Abholung. Die genaue Uhrzeit wird am Vortag bestätigt, sobald der Veranstalter sie bestätigt'),('Inklusive','Abholung und Rückfahrt zum Hotel, Transport, Guide in Ihrer Sprache, Bootsfahrt, Safari-Truck, Ausritt zum Wasserfall El Limón, dominikanisches Mittagessen, Cayo Levantado'),('Nicht inklusive','Trinkgeld (freiwillig)'),('Buchung','Online bis 22:00 Uhr (Ortszeit Punta Cana) am Vortag; Ticket per E-Mail direkt nach der Zahlung'),('Stornierung','Kostenlos bis 24 Stunden vorher, volle Rückerstattung; eine kostenlose Datumsänderung bis 24 Stunden vorher'),('Zahlung','Per Karte auf der sicheren Stripe-Seite, in USD; bei Abholung nichts zu zahlen')],
 k_iti='Ablauf', h_iti='So läuft der Tag',
 iti=[('Früh','Abholung am Hotel','Über Miches und dominikanische Dörfer nach La Cañita. Die Uhrzeit bestätigen wir am Vortag.'),('Morgens','Boot nach Samaná','Von La Cañita über die Bucht zur Halbinsel Samaná.'),('Vormittag','Wasserfall El Limón','Mit dem Safari-Truck auf den Berg, dann zu Pferd zum Wasserfall: baden, Fotos, Natur.'),('Mittag','Zurück zum Steg','Zu Pferd und mit dem Safari-Truck.'),('Essen','Dominikanisches Mittagessen','Inklusive.'),('Nachmittag','Cayo Levantado','Katamaran zur Insel: weißer Sand und türkisfarbenes Wasser, 1 Std. 30 Min.'),('Abends','Zurück zum Hotel','Boot nach La Cañita und Rückfahrt.')],
 k_gtk='Gut zu wissen',
 gtk=[('Langer Tag?','Ja, ein ganzer Tag mit frühem Start – der vollständigste Tagesausflug ab Punta Cana.'),('Sonntag?','Samaná fährt sonntags nicht. Wählen Sie Samstag oder Montag.'),('Kinder?','0–4 gratis, 5–8 halber Preis, ab 9 Erwachsenenpreis.'),('Extrakosten?','Keine. Transport, Boote, Pferde, Mittagessen und Cayo Levantado sind inklusive; Trinkgeld freiwillig.')],
 k_inc='Inklusive', h_inc='Ein Preis, keine Überraschungen', inc_h='Inklusive', notinc_h='Nicht inklusive',
 inc_list=[('bus','Abholung und Rückfahrt zum Hotel'),('person','Guide in Ihrer Sprache'),('wave','Bootsfahrt und Katamaran'),('bus','Safari-Truck'),('person','Ausritt zum Wasserfall El Limón'),('fork','Dominikanisches Mittagessen'),('wave','Cayo Levantado')],
 notinc=['Trinkgeld (freiwillig)'], bring_h='Mitbringen', bring=['Badesachen und Handtuch','Sonnencreme und Kappe','Schuhe, die nass werden dürfen'],
 know_h='Gut zu wissen', know=['Nicht in Punta Cana oder Bávaro? Fragen Sie uns vor der Buchung auf WhatsApp.'],
 faq_h='Fragen und Bedingungen', faq_more='',
 faq=[('Kann ich Samaná online buchen?','Ja. Datum wählen, sicher per Karte auf Stripe zahlen und das Ticket sofort per E-Mail erhalten. Kein WhatsApp nötig.'),('Was kostet der Samaná-Ausflug ab Punta Cana?','$110 pro Erwachsenem und $55 pro Kind von 5 bis 8 Jahren, mit Abholung an Hotels in Punta Cana und Bávaro, Transport, Guide, Booten, Ausritt, Mittagessen und Cayo Levantado. Kinder von 0 bis 4 gratis, ab 9 Jahren Erwachsenenpreis.'),('An welchen Tagen?','Täglich außer sonntags.'),('Wann ist die Abholung?','Früh am Morgen; es ist ein ganzer Tag. Die genaue Uhrzeit bestätigen wir am Vortag, sobald der Veranstalter sie bestätigt.'),('Ist der Ausritt inklusive?','Ja. Ein Safari-Truck fährt auf den Berg, und zu Pferd geht es zum Wasserfall El Limón und zurück.'),('Wie zahle ich? Ist das sicher?','Per Karte auf der sicheren Stripe-Seite. Stripe schickt sofort die Quittung, wir direkt danach das Ticket. Bei Abholung kein Bargeld.'),('Kann ich stornieren oder das Datum ändern?','Bis 24 Stunden vorher stornieren, volle Rückerstattung. Das Datum können Sie einmal kostenlos bis 24 Stunden vorher ändern. Weniger als 24 Stunden vorher keine Rückerstattung.'),('Brauche ich meine Zimmernummer?','Nein. Der Hotelname reicht für die Buchung.')],
 final_h='Bereit für Samaná?', final_p='Datum wählen, sicher zahlen und das Ticket per E-Mail erhalten. Kostenlose Stornierung bis 24 Stunden vorher.',
 wa_book='Hallo! Ich möchte den Ausflug Samaná & Cayo Levantado buchen', wa_q='Hallo! Ich habe eine Frage zum Ausflug Samaná & Cayo Levantado',
 bc='Samaná & Cayo Levantado', adult_o='Erwachsene (ab 9)', child_o='Kind 5–8', locale='de_DE')

C['fr'] = dict(
 tour_l='Samaná et Cayo Levantado',
 title='Excursion Samaná et Cayo Levantado depuis Punta Cana – 110 $, réservation en ligne',
 desc='Journée complète : bateau vers la péninsule de Samaná, balade à cheval jusqu’à la cascade El Limón, déjeuner dominicain et Cayo Levantado. 110 $ par adulte, prise en charge à l’hôtel. Tous les jours sauf le dimanche.',
 crumb='Excursions', alt_hero='Plage de Cayo Levantado à Samaná', eyebrow='Cascade · cheval · île',
 h1='Samaná et Cayo Levantado depuis Punta Cana',
 lede='La cascade El Limón à cheval, un déjeuner typique dominicain et un après-midi sur le sable blanc de Cayo Levantado.',
 per='par adulte', kids='Enfants 5–8 ans $55<br>0–4 ans gratuit · dès 9 ans prix adulte', kids1='Enfants 5–8 ans $55 · 0–4 ans gratuit · dès 9 ans prix adulte',
 trust='Tous les jours sauf le dimanche · Rien à payer à la prise en charge · WhatsApp en français',
 inc=[('person','Cascade El Limón à cheval','Camion safari dans la montagne, puis à cheval'),('wave','Cayo Levantado','1 h 30 sur l’île, en catamaran'),('fork','Déjeuner typique dominicain','Inclus'),('pin','Prise en charge à l’hôtel incluse','Punta Cana et Bávaro · guide dans votre langue')],
 tom='Samaná part tous les jours sauf le dimanche. Réservation en ligne jusqu’à 22 h la veille.',
 pk_trust=('Prise en charge à l’hôtel incluse','Punta Cana et Bávaro · heure confirmée la veille'),
 gal=['Cascade El Limón à Samaná','Plage de Cayo Levantado','Balade à cheval vers la cascade El Limón'],
 k_over='En bref', h_over='Cascade, chevaux et île en une journée',
 intro='Nous venons vous chercher à votre hôtel et passons par Miches jusqu’à La Cañita, où un bateau traverse vers la péninsule de Samaná. Un camion safari grimpe la montagne, puis vous montez à cheval jusqu’à la cascade El Limón, l’une des plus hautes des Caraïbes, pour vous baigner et prendre des photos. Après un déjeuner typique dominicain, un catamaran vous emmène à Cayo Levantado : 1 h 30 de sable blanc et d’eau turquoise. Puis retour à l’hôtel.',
 book_btn='Réserver Samaná · 110 $',
 glance=[('clock','Journée complète','Départ tôt, heure confirmée la veille'),('bus','Transport et guide','Inclus, guide dans votre langue'),('fork','Déjeuner inclus','Cuisine typique dominicaine'),('kids','Enfants bienvenus','5–8 ans demi-tarif, 0–4 ans gratuit')],
 k_facts='L’essentiel', h_facts='Excursion à Samaná : les points clés',
 facts=[('Prix','110 $ par adulte (9 ans et +) · 55 $ enfants 5–8 ans · 0–4 ans gratuit'),('Jours','Tous les jours sauf le dimanche'),('Durée','Journée complète ; départ tôt. L’heure exacte est confirmée la veille, dès que l’opérateur la confirme'),('Inclus','Prise en charge et retour à l’hôtel, transport, guide dans votre langue, bateau, camion safari, balade à cheval jusqu’à la cascade El Limón, déjeuner typique dominicain, Cayo Levantado'),('Non inclus','Pourboires (facultatifs)'),('Réservation','En ligne jusqu’à 22 h (heure de Punta Cana) la veille ; billet par e-mail dès le paiement'),('Annulation','Gratuite jusqu’à 24 heures avant, remboursement total ; un changement de date gratuit jusqu’à 24 heures avant'),('Paiement','Par carte sur la page sécurisée de Stripe, en USD ; rien à payer à la prise en charge')],
 k_iti='Programme', h_iti='Déroulé de la journée',
 iti=[('Tôt','Prise en charge à l’hôtel','Route par Miches et des villages dominicains jusqu’à La Cañita. Heure confirmée la veille.'),('Matin','Bateau vers Samaná','De La Cañita, à travers la baie, jusqu’à la péninsule de Samaná.'),('Fin de matinée','Cascade El Limón','Camion safari dans la montagne, puis à cheval jusqu’à la cascade : baignade, photos, nature.'),('Midi','Retour au quai','À cheval et en camion safari.'),('Déjeuner','Déjeuner typique dominicain','Inclus.'),('Après-midi','Cayo Levantado','Catamaran vers l’île : sable blanc et eau turquoise, 1 h 30.'),('Soir','Retour à l’hôtel','Bateau jusqu’à La Cañita et route du retour.')],
 k_gtk='Bon à savoir',
 gtk=[('Longue journée ?','Oui, une journée complète avec un départ tôt : l’excursion la plus complète depuis Punta Cana.'),('Dimanche ?','Samaná ne part pas le dimanche. Choisissez le samedi ou le lundi.'),('Enfants ?','0–4 ans gratuit, 5–8 ans demi-tarif, dès 9 ans prix adulte.'),('Frais en plus ?','Aucun. Transport, bateaux, chevaux, déjeuner et Cayo Levantado inclus ; pourboires facultatifs.')],
 k_inc='Ce qui est inclus', h_inc='Un prix, sans surprise', inc_h='Inclus', notinc_h='Non inclus',
 inc_list=[('bus','Prise en charge et retour à l’hôtel'),('person','Guide dans votre langue'),('wave','Bateau et catamaran'),('bus','Camion safari'),('person','Balade à cheval jusqu’à la cascade El Limón'),('fork','Déjeuner typique dominicain'),('wave','Cayo Levantado')],
 notinc=['Pourboires (facultatifs)'], bring_h='À emporter', bring=['Maillot de bain et serviette','Crème solaire et casquette','Chaussures qui peuvent être mouillées'],
 know_h='Bon à savoir', know=['Vous n’êtes pas à Punta Cana ou Bávaro ? Écrivez-nous sur WhatsApp avant de réserver.'],
 faq_h='Questions et conditions', faq_more='',
 faq=[('Puis-je réserver Samaná en ligne ?','Oui. Choisissez la date, payez par carte sur la page sécurisée de Stripe et recevez votre billet par e-mail tout de suite. Pas besoin de WhatsApp.'),('Combien coûte l’excursion à Samaná depuis Punta Cana ?','110 $ par adulte et 55 $ par enfant de 5 à 8 ans, avec prise en charge dans les hôtels de Punta Cana et Bávaro, transport, guide, bateaux, balade à cheval, déjeuner et Cayo Levantado. Gratuit de 0 à 4 ans, prix adulte dès 9 ans.'),('Quels jours ?','Tous les jours sauf le dimanche.'),('À quelle heure est la prise en charge ?','Tôt le matin ; c’est une journée complète. Nous confirmons l’heure exacte la veille, dès que l’opérateur la confirme.'),('La balade à cheval est-elle incluse ?','Oui. Un camion safari monte la montagne et vous allez à cheval jusqu’à la cascade El Limón, aller et retour.'),('Comment payer ? Est-ce sûr ?','Par carte, sur la page sécurisée de Stripe. Stripe vous envoie le reçu tout de suite et nous le billet juste après. Pas d’espèces à la prise en charge.'),('Puis-je annuler ou changer de date ?','Annulation jusqu’à 24 heures avant, remboursement total. Vous pouvez aussi changer de date une fois, gratuitement, jusqu’à 24 heures avant. À moins de 24 heures, pas de remboursement.'),('Faut-il mon numéro de chambre ?','Non. Le nom de l’hôtel suffit pour réserver.')],
 final_h='Prêt pour Samaná ?', final_p='Choisissez la date, payez en sécurité et recevez votre billet par e-mail. Annulation gratuite jusqu’à 24 heures avant.',
 wa_book='Bonjour ! Je voudrais réserver l’excursion Samaná et Cayo Levantado', wa_q='Bonjour ! J’ai une question sur l’excursion Samaná et Cayo Levantado',
 bc='Samaná et Cayo Levantado', adult_o='Adulte (9 ans et +)', child_o='Enfant 5–8 ans', locale='fr_FR')

C['it'] = dict(
 tour_l='Samaná e Cayo Levantado',
 title='Escursione Samaná e Cayo Levantado da Punta Cana – $110, prenota online',
 desc='Giornata intera: barca verso la penisola di Samaná, cavallo fino alla cascata El Limón, pranzo dominicano e Cayo Levantado. $110 a persona (adulto), pick-up in hotel. Tutti i giorni tranne la domenica.',
 crumb='Escursioni', alt_hero='Spiaggia di Cayo Levantado a Samaná', eyebrow='Cascata · cavallo · isola',
 h1='Samaná e Cayo Levantado da Punta Cana',
 lede='La cascata El Limón a cavallo, un pranzo tipico dominicano e un pomeriggio sulla sabbia bianca di Cayo Levantado.',
 per='a persona (adulto)', kids='Bambini 5–8 anni $55<br>0–4 gratis · da 9 anni prezzo adulto', kids1='Bambini 5–8 anni $55 · 0–4 gratis · da 9 anni prezzo adulto',
 trust='Tutti i giorni tranne la domenica · Niente da pagare al pick-up · WhatsApp in italiano',
 inc=[('person','Cascata El Limón a cavallo','Camion safari in montagna, poi a cavallo'),('wave','Cayo Levantado','1 h 30 sull’isola, in catamarano'),('fork','Pranzo tipico dominicano','Incluso'),('pin','Pick-up in hotel incluso','Punta Cana e Bávaro · guida nella tua lingua')],
 tom='Samaná parte tutti i giorni tranne la domenica. Prenota online fino alle 22:00 del giorno prima.',
 pk_trust=('Pick-up in hotel incluso','Punta Cana e Bávaro · orario confermato il giorno prima'),
 gal=['Cascata El Limón a Samaná','Spiaggia di Cayo Levantado','A cavallo verso la cascata El Limón'],
 k_over='In breve', h_over='Cascata, cavalli e isola in un giorno',
 intro='Ti veniamo a prendere in hotel e passiamo per Miches fino a La Cañita, dove una barca attraversa verso la penisola di Samaná. Un camion safari sale in montagna e prosegui a cavallo fino alla cascata El Limón, una delle più alte dei Caraibi, per fare il bagno e scattare foto. Dopo un pranzo tipico dominicano, un catamarano ti porta a Cayo Levantado: 1 h 30 di sabbia bianca e acqua turchese. Poi rientro in hotel.',
 book_btn='Prenota Samaná · $110',
 glance=[('clock','Giornata intera','Pick-up presto, orario confermato il giorno prima'),('bus','Trasporto e guida','Inclusi, guida nella tua lingua'),('fork','Pranzo incluso','Cucina tipica dominicana'),('kids','Bambini benvenuti','5–8 metà prezzo, 0–4 gratis')],
 k_facts='In sintesi', h_facts='Escursione a Samaná: le cose essenziali',
 facts=[('Prezzo','$110 a persona (da 9 anni) · $55 bambini 5–8 · 0–4 gratis'),('Giorni','Tutti i giorni tranne la domenica'),('Durata','Giornata intera; pick-up presto. L’orario esatto si conferma il giorno prima, quando lo conferma l’operatore'),('Incluso','Pick-up e rientro in hotel, trasporto, guida nella tua lingua, barca, camion safari, cavallo fino alla cascata El Limón, pranzo tipico dominicano, Cayo Levantado'),('Non incluso','Mance (facoltative)'),('Prenotazione','Online fino alle 22:00 (ora di Punta Cana) del giorno prima; biglietto via e-mail subito dopo il pagamento'),('Cancellazione','Gratis fino a 24 ore prima, rimborso totale; un cambio data gratuito fino a 24 ore prima'),('Pagamento','Con carta sulla pagina sicura di Stripe, in USD; niente da pagare al pick-up')],
 k_iti='Programma', h_iti='Com’è la giornata',
 iti=[('Presto','Pick-up in hotel','Per Miches e paesi dominicani fino a La Cañita. L’orario lo confermiamo il giorno prima.'),('Mattina','Barca verso Samaná','Da La Cañita, attraverso la baia, fino alla penisola di Samaná.'),('Tarda mattina','Cascata El Limón','Camion safari in montagna, poi a cavallo fino alla cascata: bagno, foto e natura.'),('Mezzogiorno','Ritorno al molo','A cavallo e in camion safari.'),('Pranzo','Pranzo tipico dominicano','Incluso.'),('Pomeriggio','Cayo Levantado','Catamarano verso l’isola: sabbia bianca e acqua turchese, 1 h 30.'),('Sera','Rientro in hotel','Barca fino a La Cañita e viaggio di ritorno.')],
 k_gtk='Buono a sapersi',
 gtk=[('Giornata lunga?','Sì, una giornata intera con partenza presto: l’escursione più completa da Punta Cana.'),('Domenica?','Samaná non parte la domenica. Scegli sabato o lunedì.'),('Bambini?','0–4 gratis, 5–8 metà prezzo, da 9 anni prezzo adulto.'),('Costi extra?','Nessuno. Trasporto, barche, cavalli, pranzo e Cayo Levantado inclusi; mance facoltative.')],
 k_inc='Cosa è incluso', h_inc='Un prezzo, nessuna sorpresa', inc_h='Incluso', notinc_h='Non incluso',
 inc_list=[('bus','Pick-up e rientro in hotel'),('person','Guida nella tua lingua'),('wave','Barca e catamarano'),('bus','Camion safari'),('person','Cavallo fino alla cascata El Limón'),('fork','Pranzo tipico dominicano'),('wave','Cayo Levantado')],
 notinc=['Mance (facoltative)'], bring_h='Cosa portare', bring=['Costume e asciugamano','Crema solare e cappellino','Scarpe che si possono bagnare'],
 know_h='Buono a sapersi', know=['Non alloggi a Punta Cana o Bávaro? Scrivici su WhatsApp prima di prenotare.'],
 faq_h='Domande e condizioni', faq_more='',
 faq=[('Posso prenotare Samaná online?','Sì. Scegli la data, paga con carta sulla pagina sicura di Stripe e ricevi subito il biglietto via e-mail. Non serve WhatsApp.'),('Quanto costa l’escursione a Samaná da Punta Cana?','$110 a persona (adulto) e $55 per bambino da 5 a 8 anni, con pick-up negli hotel di Punta Cana e Bávaro, trasporto, guida, barche, cavallo, pranzo e Cayo Levantado. Da 0 a 4 anni gratis, da 9 anni prezzo adulto.'),('In quali giorni?','Tutti i giorni tranne la domenica.'),('A che ora è il pick-up?','Presto la mattina; è una giornata intera. Confermiamo l’orario esatto il giorno prima, quando lo conferma l’operatore.'),('Il giro a cavallo è incluso?','Sì. Un camion safari sale in montagna e vai a cavallo fino alla cascata El Limón, andata e ritorno.'),('Come pago? È sicuro?','Con carta, sulla pagina sicura di Stripe. Stripe ti invia subito la ricevuta e noi il biglietto subito dopo. Niente contanti al pick-up.'),('Posso cancellare o cambiare data?','Cancella fino a 24 ore prima con rimborso totale. Puoi anche cambiare data una volta, gratis, fino a 24 ore prima. Con meno di 24 ore niente rimborso.'),('Serve il numero di camera?','No. Basta il nome dell’hotel per prenotare.')],
 final_h='Pronto per Samaná?', final_p='Scegli la data, paga in sicurezza e ricevi il biglietto via e-mail. Cancellazione gratuita fino a 24 ore prima.',
 wa_book='Ciao! Vorrei prenotare l’escursione Samaná e Cayo Levantado', wa_q='Ciao! Ho una domanda sull’escursione Samaná e Cayo Levantado',
 bc='Samaná e Cayo Levantado', adult_o='Adulto (da 9 anni)', child_o='Bambino 5–8', locale='it_IT')

from urllib.parse import quote
def wa(t): return 'https://wa.me/18299621705?text=' + quote(t, safe='')
def pic(name, alt, P, sizes, lazy=True, hero=False):
    extra = ' fetchpriority="high" decoding="async"' if hero else ' loading="lazy" decoding="async"'
    return (f'<picture class="{"th-img" if hero else "g"}"><source type="image/webp" srcset="{P}img/{name}-800.webp 800w, {P}img/{name}-1600.webp 1600w" sizes="{sizes}">'
            f'<img src="{P}img/{name}-1600.jpg" alt="{alt}" width="1600" height="1000"{extra}></picture>')

def build(l):
    c = C[l]; P = '' if l == 'en' else '../'
    s = open(src_path(l), encoding='utf-8').read()
    lines = s.split('\n'); assert len(lines) >= 74, l
    E = html.escape
    # ---- head
    if l == 'en':
        lines[1] = re.sub(r'\(es\|fr\|pt\|de\|it\|pl\)', '(es|fr|de|it)', lines[1])
        lines[1] = lines[1].replace('(g==="es"?"santo-domingo":"santo-domingo")', '"samana"')
        assert '"samana"' in lines[1] and '(es|fr|de|it)' in lines[1]
    lines[3] = f'<title>{E(c["title"])}</title><meta name="description" content="{E(c["desc"])}"><link rel="canonical" href="{url(l)}">'
    hl = ''.join(f'<link rel="alternate" hreflang="{x}" href="{url(x)}">' for x in LANGS) + f'<link rel="alternate" hreflang="x-default" href="{url("en")}">'
    lines[4] = hl
    lines[5] = (f'<meta property="og:type" content="website"><meta property="og:title" content="{E(c["title"])}"><meta property="og:description" content="{E(c["desc"])}">'
                f'<meta property="og:url" content="{url(l)}"><meta property="og:image" content="{BASE}img/samana_cayo2-1600.jpg"><meta property="og:locale" content="{c["locale"]}"><meta name="twitter:card" content="summary_large_image">')
    ld = json.loads(re.search(r'<script type="application/ld\+json">(.*)</script>', lines[9]).group(1))
    g = ld['@graph']; img = BASE + 'img/samana_cayo2-1600.jpg'
    def offer(n, p): return {"@type": "Offer", "name": n, "price": p, "priceCurrency": "USD", "availability": "https://schema.org/InStock", "url": url(l)}
    for it in g:
        t = it.get('@type')
        if t == 'TouristTrip':
            it.update(name=c['bc'], description=c['desc'], url=url(l), image=img, offers=[offer(c['adult_o'], '110'), offer(c['child_o'], '55')])
        elif t == 'Product':
            it.update(name=c['bc'], description=c['desc'], url=url(l), image=img)
            it['offers'].update(lowPrice='55', highPrice='110', offerCount='2', url=url(l))
        elif t == 'FAQPage':
            it['mainEntity'] = [{"@type": "Question", "name": html.unescape(q), "acceptedAnswer": {"@type": "Answer", "text": html.unescape(a)}} for q, a in c['faq']]
        elif t == 'BreadcrumbList':
            it['itemListElement'][-1].update(name=c['bc'], item=url(l))
    lines[9] = '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>'
    # header language link
    for i in range(10, 17):
        if 'class="lang"' in lines[i]:
            lines[i] = lines[i].replace('santo-domingo.html', 'samana.html')
    # ---- hero
    lines[16] = (f'<main id="main"><section class="th th-tour th-v2">{pic("samana_cayo2", c["alt_hero"], P, "100vw", hero=True)}<div class="wrap th-in">'
                 f'<nav class="crumb" aria-label="Breadcrumb"><a href="index.html#tours">{c["crumb"]}</a><span aria-hidden="true">/</span><span>{E(c["bc"])}</span></nav>'
                 f'<p class="eyebrow">{c["eyebrow"]}</p><h1>{c["h1"]}</h1><p class="lede">{c["lede"]}</p>'
                 + re.search(r'<a class="th-rate".*?</a>', s).group(0) + '</div></section>')
    # ---- offer
    o = lines[17]
    o = re.sub(r'<div class="v2-strip">.*?</div>', f'<div class="v2-strip"><img src="{P}img/samana_limon-800.webp" alt=""><img src="{P}img/samana_cayo2-800.webp" alt=""><img src="{P}img/samana_caballos-800.webp" alt=""></div>', o, count=1)
    o = re.sub(r'(<div class="offer-p"><b>)\$75(</b>)', r'\g<1>$110\2', o, count=1)
    o = re.sub(r'<p class="offer-kids">.*?</p>', f'<p class="offer-kids">{c["kids"]}</p>', o, count=1)
    o = re.sub(r'<p class="v2-trust">.*?</p>', f'<p class="v2-trust">{c["trust"]}</p>', o, count=1)
    inc = ''.join(f'<li>{IC[i]}<span>{a}<small>{b}</small></span></li>' for i, a, b in c['inc'])
    o = re.sub(r'<ul class="offer-inc">.*?</ul>', f'<ul class="offer-inc">{inc}</ul>', o, count=1)
    o = re.sub(r'(qk-desk" href="#bk-side">[^<]*?)(?:\$75|75 \$)', lambda x: x.group(1) + ('$110' if '$75' in x.group(0) else '110 $'), o, count=1)
    o = re.sub(r'<p class="v2-tom">.*?</p>', f'<p class="v2-tom">{c["tom"]}</p>', o, count=1)
    o = re.sub(r'<span class="qk-t">\$150</span>', '<span class="qk-t">$220</span>', o)
    lines[17] = o
    # ---- main column
    m = '\n'.join(lines[19:22])
    m = re.sub(r'(<div class="ti">(?:(?!<div class="ti">).)*?<b>)[^<]*(</b><span>)[^<]*\$85[^<]*(</span>)', lambda x: x.group(1) + c['pk_trust'][0] + x.group(2) + c['pk_trust'][1] + x.group(3), m, count=1, flags=re.S)
    gal = ''.join(pic(n, a, P, '(min-width:720px) 25vw, 50vw') for n, a in zip(['samana_salto', 'samana_cayo2', 'samana_caballos'], c['gal']))
    head, rest = m.split('<div class="gal gal-tour">', 1)
    revs = re.search(r'<section class="blk revs" id="reviews">.*</section></div>', rest, re.S).group(0)
    glance = ''.join(f'<li>{IC[i].replace("class=\"ic\" ", "class=\"ic\" ")}<div><b>{a}</b><span>{b}</span></div></li>' for i, a, b in c['glance'])
    facts = ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td></tr>' for a, b in c['facts'])
    iti = ''.join(f'<li><span class="iti-t">{t}</span><span class="iti-i">{IC[ITI_IC[k]]}</span><div class="iti-c"><b>{a}</b><span>{b}</span></div></li>' for k, (t, a, b) in enumerate(c['iti']))
    gtk = ''.join(f'<li><b>{a}</b> {b}</li>' for a, b in c['gtk'])
    incl = ''.join(f'<li>{IC[i]}{t}</li>' for i, t in c['inc_list'])
    body = (f'<div class="gal gal-tour">{gal}</div>'
        f'<section class="blk"><div class="sec-h"><p class="kick">{c["k_over"]}</p><h2>{c["h_over"]}</h2></div><p class="intro big">{c["intro"]}</p><p class="top-cta"><a class="btn btn-sea btn-lg" href="#bk-side">{c["book_btn"]}</a></p><ul class="glance glance-in">{glance}</ul></section>'
        f'<section class="blk cmp" id="facts"><div class="sec-h"><p class="kick">{c["k_facts"]}</p><h2>{c["h_facts"]}</h2></div><div class="tbl"><table><tbody>{facts}</tbody></table></div></section>'
        f'<section class="blk"><div class="sec-h"><p class="kick">{c["k_iti"]}</p><h2>{c["h_iti"]}</h2></div><ol class="iti">{iti}</ol></section>'
        f'<div class="gtk"><p class="kick">{c["k_gtk"]}</p><ul>{gtk}</ul></div>'
        f'<section class="blk"><div class="sec-h"><p class="kick">{c["k_inc"]}</p><h2>{c["h_inc"]}</h2></div><div class="inc"><div class="inc-y"><h3>{c["inc_h"]}</h3><ul class="ici">{incl}</ul></div>\n'
        f'<div class="inc-n"><h3>{c["notinc_h"]}</h3><ul class="xx">' + ''.join(f'<li>{x}</li>' for x in c['notinc']) + '</ul></div></div>'
        f'<div class="lists lists-2"><div><h3>{c["bring_h"]}</h3><ul class="dt">' + ''.join(f'<li>{x}</li>' for x in c['bring']) + '</ul></div>\n'
        f'<div><h3>{c["know_h"]}</h3><ul class="dt">' + ''.join(f'<li>{x}</li>' for x in c['know']) + '</ul></div></div></section>'
        + revs)
    lines[19:22] = (head + body).split('\n')
    s2 = '\n'.join(lines)
    # ---- owner + FAQ
    s2 = s2.replace('img/sd_alcazar-800.webp 800w, ' + P + 'img/sd_alcazar-1600.webp', 'img/samana_rancho-800.webp 800w, ' + P + 'img/samana_rancho-1600.webp')
    s2 = s2.replace(P + 'img/sd_alcazar-1600.jpg" alt=""', P + 'img/samana_rancho-1600.jpg" alt=""')
    faq = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in c['faq'])
    more = f'<p class="faq-more">{c["faq_more"]}</p>' if c['faq_more'] else ''
    s2 = re.sub(r'(<section class="sec" id="faq"><div class="wrap narrow"><h2>)[^<]*(</h2><div class="faq">).*?(</div></div></section>)',
                lambda x: x.group(1) + c['faq_h'] + x.group(2) + more + faq + x.group(3), s2, count=1, flags=re.S)
    # ---- final
    s2 = s2.replace(P + 'img/sd_cathedral-800.webp 800w, ' + P + 'img/sd_cathedral-1600.webp', P + 'img/samana_salto-800.webp 800w, ' + P + 'img/samana_salto-1600.webp')
    s2 = s2.replace(P + 'img/sd_cathedral-1600.jpg" alt=""', P + 'img/samana_salto-1600.jpg" alt=""')
    s2 = re.sub(r'(<div class="wrap final-in"><div><h2>)[^<]*(</h2><p>)[^<]*(</p>)', lambda x: x.group(1) + c['final_h'] + x.group(2) + c['final_p'] + x.group(3), s2, count=1)
    s2 = re.sub(r'(<div class="final-b"><a class="btn btn-sea btn-lg hero-cta" href="#bk-side">)[^<]*(<)', lambda x: x.group(1) + c['book_btn'] + x.group(2), s2, count=1)
    # ---- forms (side + modal) and price bits
    s2 = re.sub(r'data-tour="[^"]*Santo Domingo[^"]*"', 'data-tour="Samaná &amp; Cayo Levantado"', s2)
    s2 = re.sub(r'data-tour-l="[^"]*"', f'data-tour-l="{E(c["tour_l"])}"', s2)
    s2 = s2.replace('data-slug="santo-domingo"', 'data-slug="samana"').replace('data-adult="75"', 'data-adult="110"').replace('data-child="37.5"', 'data-child="55"')
    s2 = re.sub(r'(<div class="(?:bk-price|mbar-p)"><span class="(?:bk|mbar)-from">[^<]*</span><b>)\$75(</b>)', r'\g<1>$110\2', s2)
    s2 = re.sub(r'<p class="bk-kids bk-zone">.*?</p>', '', s2)
    s2 = re.sub(r'<p class="bk-kids">.*?</p>', f'<p class="bk-kids">{c["kids1"]}</p>', s2)
    s2 = s2.replace('class="btn btn-wa btn-lg btn-block qk-wa" href="', 'class="btn btn-wa btn-lg btn-block qk-wa" href="\x00')
    s2 = re.sub(r'\x00https://wa\.me/18299621705\?text=[^"]*', wa(c['wa_book']), s2)
    s2 = re.sub(r'https://wa\.me/18299621705\?text=[^"]*', lambda x: x.group(0) if x.group(0).startswith(wa(c['wa_book'])) else wa(c['wa_q']), s2)
    # leftovers check
    vis = re.sub(r'<script type="application/ld\+json">.*?</script>', '', s2, flags=re.S)
    vis_body = vis.split('<main id="main">', 1)[1].split('<footer', 1)[0]
    bad = [w for w in ['Santo Domingo', 'Saint-Domingue', 'Santo-Domingo', '$85', '$37.50', '$75</b>', 'santo-domingo', 'Colonial', 'Alcázar', 'sd_'] if w in vis_body]
    # "More tours" tiles legitimately show $75 for Saona/Catalina
    more_tiles = re.search(r'<section class="sec"><div class="wrap"><h2>[^<]*</h2><div class="tiles.*?</section>', vis_body, re.S)
    if more_tiles:
        rest_body = vis_body.replace(more_tiles.group(0), '')
        bad = [w for w in bad if w in rest_body]
    if bad: sys.exit(f'{l}: restos de Santo Domingo: {bad}')
    open(out_path(l), 'w', encoding='utf-8').write(s2)
    print('ok', out_path(l), len(s2))

if __name__ == '__main__':
    for l in LANGS: build(l)
