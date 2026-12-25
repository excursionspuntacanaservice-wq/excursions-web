#!/usr/bin/env python3
"""Páginas "Isla Saona desde <país>" (8-dic-2026).

Copia el patrón de es/isla-saona-desde-argentina.html, que sin ningún enlace interno
ya sale en posición 5,6 en Google. Cada página usa como cascarón la página
"Saona desde un Airbnb" de su idioma (cabecera, pie, scripts y JSON-LD de la empresa)
y cambia solo el artículo. Sin hreflang: cada país es una página distinta.
Datos: $75 adulto, 5–8 años $37.50, 0–4 gratis, Cap Cana/Uvero Alto $85 mín. 4,
regreso ~6:00 PM, cancelación gratis 24 h, cambio de fecha gratis, pago Stripe en USD.
"""
import json, re, pathlib, urllib.parse
root = pathlib.Path(__file__).resolve().parent.parent
BASE = 'https://excursionspuntacana.net/'

L = {
 'es': dict(shell='es/saona-desde-airbnb.html', crumb_home='Inicio', crumb_mid='Isla Saona',
   title='Isla Saona desde {c}: precio en dólares, pago con tarjeta y recogida',
   desc='¿Viajas desde {c} a Punta Cana? Isla Saona a $75 por adulto con recogida en tu hotel. Pagas con tarjeta en dólares, cancelas gratis hasta 24 h antes y te atendemos en español.',
   kick='Isla Saona · viajeros de {c}', h1='Isla Saona desde {c}: reserva desde casa y paga en dólares',
   intro='Si viajas desde {c} a Punta Cana, puedes dejar Isla Saona reservada antes de salir. Cuesta <b>$75 por adulto</b> con recogida en tu hotel de Punta Cana o Bávaro. En el tour desk del hotel la misma excursión cuesta alrededor de $120. Pagas en línea con tarjeta, en dólares, y cancelas gratis hasta 24 horas antes. Te atendemos por WhatsApp en español.',
   cta='Reservar Isla Saona · $75', steps_h='Cómo reservar desde {c}, en 3 pasos',
   steps=['Eliges la fecha y cuántos van (adultos y niños).','Pones tu hotel y tus datos de contacto.','Pagas con tarjeta en la página segura de Stripe. El ticket con tu hora de recogida te llega por WhatsApp y por correo.'],
   price_h='Precio en dólares', th=('Quién','Precio'),
   rows=[('Adulto (9 años o más)','$75'),('Niños de 5 a 8 años','$37.50'),('Bebés de 0 a 4 años','Gratis'),('Desde Cap Cana o Uvero Alto','$85 por adulto · mínimo 4 personas')],
   example='Ejemplo: 2 adultos y un niño de 6 años pagan $187.50 en total, sin cargos extra de nuestra parte.',
   pay_h='Pagar con tarjeta de {c}',
   pay='Funciona cualquier tarjeta de crédito o débito habilitada para compras en el exterior. El cobro es en dólares estadounidenses y lo procesa Stripe; nosotros no vemos ni guardamos los datos de tu tarjeta. {conv} Si el pago es rechazado, lo más común es que la tarjeta no tenga habilitadas las compras internacionales: se activa desde la app del banco y vuelves a intentar con el mismo link.',
   conv='Tu banco convierte el monto a {cur} y, según tu banco, puede cobrar una comisión por compras en el exterior.',
   conv_usd='Como en {c} se usa el dólar, pagas el monto exacto sin conversión de moneda.',
   change_h='Si cambian tus vuelos', change='Puedes cambiar la fecha una vez, gratis, hasta 24 horas antes. Si no puedes ir, cancelas gratis hasta 24 horas antes del tour y te devolvemos el total.',
   inc_h='Qué incluye', inc='Recogida en tu hotel y regreso (vuelves hacia las 6:00 PM), catamarán de ida con música y open bar, regreso en motomarán (catamarán con motor), parada en la piscina natural, entrada al parque nacional, almuerzo buffet dominicano en la playa y guía. El open bar incluye ron dominicano, refrescos y agua. No incluye propinas, cerveza, piña colada ni bebidas premium.',
   more_h='Más información', more=[('saona-island.html','Excursión a Isla Saona: fotos, itinerario y reserva'),('isla-saona-recogida-por-hotel.html','Hora de recogida de Isla Saona por hotel'),('isla-saona-precio.html','Precio de Isla Saona por zona'),('isla-saona-con-ninos.html','Isla Saona con niños: precio por edad'),('como-reservar-y-pagar.html','Cómo reservar y pagar desde tu país')],
   faq_h='Preguntas frecuentes',
   faq=[('¿Puedo pagar con una tarjeta de {c}?','Sí, con cualquier tarjeta de crédito o débito habilitada para compras en el exterior. El cobro se hace en dólares estadounidenses (USD) en una página segura de Stripe. {conv}'),
        ('¿Puedo reservar desde {c} antes de viajar?','Sí. Puedes reservar con semanas o meses de anticipación desde tu casa. Eliges la fecha, pagas en línea y el ticket te llega por WhatsApp y por correo.'),
        ('¿Qué pasa si cambian mis vuelos?','Puedes cambiar la fecha una vez, gratis, hasta 24 horas antes. Y si no puedes ir, cancelas gratis hasta 24 horas antes del tour con reembolso completo.'),
        ('¿Cuánto pagan los niños?','Bebés de 0 a 4 años no pagan. De 5 a 8 años pagan $37.50. Desde los 9 años pagan precio de adulto.'),
        ('¿Me atienden en español?','Sí. Te atendemos por WhatsApp en español, antes y después de reservar.'),
        ('¿Qué pasa si hay mal tiempo el día de mi excursión?','La lluvia suave no detiene el tour. Si el mal tiempo nos obliga a cancelar de nuestro lado, eliges otra fecha o el reembolso completo.')],
   upd='Precios, horarios de recogida y políticas revisados el 8 de diciembre de 2026.',
   fin_h='¿Viajas pronto desde {c}?', fin='Deja Saona reservada antes de salir y cancela gratis hasta 24 horas antes si algo cambia.',
   wa_btn='Escríbenos por WhatsApp', wa_txt='¡Hola! Viajo desde {c} y quiero reservar Isla Saona.',
   hub_h='Reservar Isla Saona desde tu país'),
 'en': dict(shell='saona-from-airbnb.html', crumb_home='Home', crumb_mid='Saona Island',
   title='Saona Island for travelers from {c}: price, card payment and hotel pickup',
   desc='Traveling from {c} to Punta Cana? Saona Island is $75 per adult with hotel pickup. Pay by card in US dollars, cancel free up to 24 h before, and get answers on WhatsApp in minutes.',
   kick='Saona Island · travelers from {c}', h1='Saona Island from {c}: book from home, pay in US dollars',
   intro='If you are flying from {c} to Punta Cana, you can have Saona Island booked before you leave. It costs <b>$75 per adult</b> with pickup at your hotel in Punta Cana or Bávaro. The same trip at the hotel tour desk is around $120. You pay online by card, in US dollars, and cancel free up to 24 hours before. We answer on WhatsApp in English.',
   cta='Book Saona Island · $75', steps_h='How to book from {c}, in 3 steps',
   steps=['Pick the date and how many people (adults and kids).','Enter your hotel and contact details.','Pay by card on the secure Stripe page. Your ticket with your pickup time arrives by WhatsApp and email.'],
   price_h='Price in US dollars', th=('Who','Price'),
   rows=[('Adult (9 and older)','$75'),('Kids 5 to 8','$37.50'),('Babies 0 to 4','Free'),('From Cap Cana or Uvero Alto','$85 per adult · 4 people minimum')],
   example='Example: 2 adults and a 6-year-old pay $187.50 in total, with no extra fees from us.',
   pay_h='Paying with a card from {c}',
   pay='Any credit or debit card enabled for online or international purchases works, plus Apple Pay and Google Pay. The charge is in US dollars and processed by Stripe; we never see or store your card details. {conv} If a payment is declined, the usual reason is that the card blocks international purchases: turn them on in your bank app and try again with the same link.',
   conv='Your bank converts the amount to {cur} and, depending on your card, may add a foreign transaction fee.',
   conv_usd='The charge is in US dollars, so there is no currency conversion: you pay the exact price.',
   change_h='If your flights change', change='You can move your date once, free, up to 24 hours before. If you can’t go, cancel free up to 24 hours before the tour for a full refund.',
   inc_h='What’s included', inc='Hotel pickup and drop-off (back around 6:00 PM), catamaran ride out with music and open bar, motor catamaran back, stop at the natural pool, national park entrance, Dominican buffet lunch on the beach and a guide. The open bar includes Dominican rum, soft drinks and water. Not included: tips, beer, piña colada or premium drinks.',
   more_h='More information', more=[('saona-island.html','Saona Island tour: photos, itinerary and booking'),('saona-island-pickup-by-hotel.html','Saona Island pickup time by hotel'),('saona-island-price.html','Saona Island price by area'),('saona-island-with-kids.html','Saona Island with kids: price by age'),('how-to-book-and-pay.html','How to book and pay from your country')],
   faq_h='Frequently asked questions',
   faq=[('Can I pay with a card from {c}?','Yes, with any credit or debit card enabled for international purchases, or Apple Pay / Google Pay. The charge is in US dollars (USD) on a secure Stripe page. {conv}'),
        ('Can I book from {c} before my trip?','Yes. You can book weeks or months ahead from home. Pick the date, pay online and your ticket arrives by WhatsApp and email.'),
        ('What if my flights change?','You can move your date once, free, up to 24 hours before. If you can’t go, cancel free up to 24 hours before the tour for a full refund.'),
        ('How much do kids pay?','Babies 0 to 4 go free. Kids 5 to 8 pay $37.50. From age 9 they pay the adult price.'),
        ('Who runs the booking?','Excursions Punta Cana, operated by CASTILLO GLOBAL LLC, a company registered in the United States. Payments go through Stripe.'),
        ('What if the weather is bad on my tour day?','Light rain does not stop the tour. If bad weather forces us to cancel, you choose another date or a full refund.')],
   upd='Prices, pickup times and policies checked on December 8, 2026.',
   fin_h='Flying from {c} soon?', fin='Book Saona before you leave and cancel free up to 24 hours before if anything changes.',
   wa_btn='Message us on WhatsApp', wa_txt='Hi! I am traveling from {c} and want to book Saona Island.',
   hub_h='Book Saona Island from your country'),
 'fr': dict(shell='fr/saona-from-airbnb.html', crumb_home='Accueil', crumb_mid='Île Saona',
   title='Île Saona {p} : prix en dollars, paiement par carte et prise en charge',
   desc='Vous partez {p} à Punta Cana ? L’île Saona à 75 $ par adulte avec prise en charge à votre hôtel. Paiement par carte en dollars, annulation gratuite jusqu’à 24 h avant, réponse sur WhatsApp.',
   kick='Île Saona · voyageurs {p}', h1='Île Saona {p} : réservez de chez vous, payez en dollars',
   intro='Si vous partez {p} à Punta Cana, vous pouvez réserver l’île Saona avant le départ. Elle coûte <b>75 $ par adulte</b> avec prise en charge à votre hôtel de Punta Cana ou Bávaro. Au comptoir d’excursions de l’hôtel, la même sortie coûte environ 120 $. Vous payez en ligne par carte, en dollars américains, et annulez gratuitement jusqu’à 24 heures avant. Nous répondons sur WhatsApp en français.',
   cta='Réserver l’île Saona · 75 $', steps_h='Réserver {p}, en 3 étapes',
   steps=['Choisissez la date et le nombre de personnes (adultes et enfants).','Indiquez votre hôtel et vos coordonnées.','Payez par carte sur la page sécurisée de Stripe. Votre billet avec l’heure de prise en charge arrive par WhatsApp et par e-mail.'],
   price_h='Prix en dollars américains', th=('Qui','Prix'),
   rows=[('Adulte (9 ans et plus)','75 $'),('Enfant de 5 à 8 ans','37,50 $'),('Bébé de 0 à 4 ans','Gratuit'),('Depuis Cap Cana ou Uvero Alto','85 $ par adulte · 4 personnes minimum')],
   example='Exemple : 2 adultes et un enfant de 6 ans paient 187,50 $ au total, sans frais supplémentaires de notre part.',
   pay_h='Payer avec une carte {pa}',
   pay='Toute carte de crédit ou de débit autorisée pour les achats à l’étranger fonctionne, ainsi qu’Apple Pay et Google Pay. Le paiement est en dollars américains et traité par Stripe ; nous ne voyons ni ne gardons vos données de carte. {conv} Si le paiement est refusé, la cause la plus fréquente est que la carte bloque les achats internationaux : activez-les dans l’application de votre banque et réessayez avec le même lien.',
   conv='Votre banque convertit le montant en {cur} et, selon votre carte, peut ajouter des frais de change.',
   conv_usd='',
   change_h='Si vos vols changent', change='Vous pouvez changer la date une fois, gratuitement, jusqu’à 24 heures avant. Si vous ne pouvez pas venir, annulez gratuitement jusqu’à 24 heures avant l’excursion : remboursement total.',
   inc_h='Ce qui est inclus', inc='Prise en charge à l’hôtel et retour (vers 18 h), aller en catamaran avec musique et open bar, retour en catamaran à moteur, arrêt à la piscine naturelle, entrée du parc national, déjeuner buffet dominicain sur la plage et guide. L’open bar comprend rhum dominicain, sodas et eau. Non inclus : pourboires, bière, piña colada et boissons premium.',
   more_h='Plus d’informations', more=[('saona-island.html','Excursion à l’île Saona : photos, itinéraire et réservation'),('hotel-pickup-by-area.html','Heure de prise en charge par hôtel'),('saona-island-price.html','Prix de l’île Saona par zone'),('saona-island-with-kids.html','Île Saona avec des enfants : prix par âge'),('how-to-book-and-pay.html','Comment réserver et payer depuis votre pays')],
   faq_h='Questions fréquentes',
   faq=[('Puis-je payer avec une carte {pa} ?','Oui, avec toute carte de crédit ou de débit autorisée pour les achats à l’étranger, ou Apple Pay / Google Pay. Le paiement est en dollars américains (USD) sur une page sécurisée de Stripe. {conv}'),
        ('Puis-je réserver {p} avant mon voyage ?','Oui. Vous pouvez réserver des semaines ou des mois à l’avance depuis chez vous. Choisissez la date, payez en ligne et votre billet arrive par WhatsApp et par e-mail.'),
        ('Et si mes vols changent ?','Vous pouvez changer la date une fois, gratuitement, jusqu’à 24 heures avant. Si vous ne pouvez pas venir, annulez gratuitement jusqu’à 24 heures avant l’excursion pour un remboursement total.'),
        ('Combien paient les enfants ?','Les bébés de 0 à 4 ans ne paient pas. De 5 à 8 ans : 37,50 $. À partir de 9 ans : prix adulte.'),
        ('Le guide parle-t-il français ?','Nous répondons sur WhatsApp en français. Indiquez-le en réservant et nous faisons notre possible pour vous placer avec un guide francophone.'),
        ('Et s’il fait mauvais le jour de l’excursion ?','Une pluie légère n’arrête pas l’excursion. Si le mauvais temps nous oblige à annuler, vous choisissez une autre date ou le remboursement total.')],
   upd='Prix, heures de prise en charge et conditions vérifiés le 8 décembre 2026.',
   fin_h='Vous partez bientôt ?', fin='Réservez Saona avant le départ et annulez gratuitement jusqu’à 24 heures avant si quelque chose change.',
   wa_btn='Écrivez-nous sur WhatsApp', wa_txt='Bonjour ! Je pars {p} et je veux réserver l’île Saona.',
   hub_h='Réserver l’île Saona depuis votre pays'),
 'pt': dict(shell='pt/saona-from-airbnb.html', crumb_home='Início', crumb_mid='Ilha Saona',
   title='Ilha Saona saindo {p}: preço em dólar, pagamento com cartão e busca no hotel',
   desc='Vai {p} para Punta Cana? Ilha Saona por US$ 75 por adulto com busca no seu hotel. Pague com cartão em dólar, cancele grátis até 24 h antes e fale conosco pelo WhatsApp.',
   kick='Ilha Saona · viajantes {p}', h1='Ilha Saona {p}: reserve de casa e pague em dólar',
   intro='Se você vai {p} para Punta Cana, pode deixar a Ilha Saona reservada antes de viajar. Custa <b>US$ 75 por adulto</b> com busca no seu hotel em Punta Cana ou Bávaro. No balcão de passeios do hotel, o mesmo passeio custa cerca de US$ 120. Você paga online com cartão, em dólar, e cancela grátis até 24 horas antes. Respondemos pelo WhatsApp em português.',
   cta='Reservar Ilha Saona · US$ 75', steps_h='Como reservar {p}, em 3 passos',
   steps=['Escolha a data e quantas pessoas vão (adultos e crianças).','Informe seu hotel e seus dados de contato.','Pague com cartão na página segura da Stripe. O ticket com o horário de busca chega por WhatsApp e por e-mail.'],
   price_h='Preço em dólar', th=('Quem','Preço'),
   rows=[('Adulto (9 anos ou mais)','US$ 75'),('Crianças de 5 a 8 anos','US$ 37,50'),('Bebês de 0 a 4 anos','Grátis'),('Saindo de Cap Cana ou Uvero Alto','US$ 85 por adulto · mínimo 4 pessoas')],
   example='Exemplo: 2 adultos e uma criança de 6 anos pagam US$ 187,50 no total, sem taxas extras da nossa parte.',
   pay_h='Pagar com cartão {pa}',
   pay='Funciona qualquer cartão de crédito ou débito habilitado para compras internacionais, além de Apple Pay e Google Pay. A cobrança é em dólar americano e processada pela Stripe; nós não vemos nem guardamos os dados do seu cartão. {conv} Se o pagamento for recusado, o mais comum é o cartão não estar liberado para compras internacionais: libere no app do banco e tente de novo com o mesmo link.',
   conv='Seu banco converte o valor para {cur} e, conforme o banco, pode cobrar impostos ou tarifas de compra internacional.',
   conv_usd='',
   change_h='Se seus voos mudarem', change='Você pode mudar a data uma vez, grátis, até 24 horas antes. Se não puder ir, cancela grátis até 24 horas antes do passeio com reembolso total.',
   inc_h='O que inclui', inc='Busca no hotel e volta (retorno por volta das 18h), ida de catamarã com música e open bar, volta de catamarã a motor, parada na piscina natural, entrada do parque nacional, almoço buffet dominicano na praia e guia. O open bar inclui rum dominicano, refrigerantes e água. Não inclui gorjetas, cerveja, piña colada nem bebidas premium.',
   more_h='Mais informações', more=[('saona-island.html','Passeio à Ilha Saona: fotos, roteiro e reserva'),('hotel-pickup-by-area.html','Horário de busca por hotel'),('saona-island-price.html','Preço da Ilha Saona por região'),('saona-island-with-kids.html','Ilha Saona com crianças: preço por idade'),('how-to-book-and-pay.html','Como reservar e pagar do seu país')],
   faq_h='Perguntas frequentes',
   faq=[('Posso pagar com cartão {pa}?','Sim, com qualquer cartão de crédito ou débito habilitado para compras internacionais, ou Apple Pay / Google Pay. A cobrança é em dólar americano (USD) numa página segura da Stripe. {conv}'),
        ('Posso reservar {p} antes de viajar?','Sim. Você pode reservar com semanas ou meses de antecedência. Escolha a data, pague online e o ticket chega por WhatsApp e por e-mail.'),
        ('E se meus voos mudarem?','Você pode mudar a data uma vez, grátis, até 24 horas antes. Se não puder ir, cancela grátis até 24 horas antes do passeio com reembolso total.'),
        ('Quanto pagam as crianças?','Bebês de 0 a 4 anos não pagam. De 5 a 8 anos pagam US$ 37,50. A partir de 9 anos pagam preço de adulto.'),
        ('Vocês atendem em português?','Sim. Respondemos pelo WhatsApp em português, antes e depois da reserva.'),
        ('E se o tempo estiver ruim no dia do passeio?','Chuva fraca não cancela o passeio. Se o mau tempo nos obrigar a cancelar, você escolhe outra data ou o reembolso total.')],
   upd='Preços, horários de busca e políticas revisados em 8 de dezembro de 2026.',
   fin_h='Vai viajar em breve?', fin='Deixe a Saona reservada antes de sair e cancele grátis até 24 horas antes se algo mudar.',
   wa_btn='Fale conosco no WhatsApp', wa_txt='Olá! Vou {p} e quero reservar a Ilha Saona.',
   hub_h='Reservar a Ilha Saona do seu país'),
 'de': dict(shell='de/saona-from-airbnb.html', crumb_home='Startseite', crumb_mid='Isla Saona',
   title='Isla Saona {p}: Preis in Dollar, Kartenzahlung und Hotelabholung',
   desc='Sie reisen {p} nach Punta Cana? Isla Saona für 75 $ pro Erwachsenem mit Abholung am Hotel. Zahlung per Karte in US-Dollar, kostenlose Stornierung bis 24 h vorher, Antwort per WhatsApp.',
   kick='Isla Saona · Reisende {p}', h1='Isla Saona {p}: von zu Hause buchen, in Dollar zahlen',
   intro='Wenn Sie {p} nach Punta Cana fliegen, können Sie die Isla Saona schon vor der Abreise buchen. Sie kostet <b>75 $ pro Erwachsenem</b> mit Abholung an Ihrem Hotel in Punta Cana oder Bávaro. Am Ausflugsschalter im Hotel kostet derselbe Ausflug rund 120 $. Sie zahlen online per Karte in US-Dollar und stornieren bis 24 Stunden vorher kostenlos. Wir antworten per WhatsApp.',
   cta='Isla Saona buchen · 75 $', steps_h='So buchen Sie {p}, in 3 Schritten',
   steps=['Datum und Personenzahl wählen (Erwachsene und Kinder).','Hotel und Kontaktdaten eingeben.','Per Karte auf der sicheren Stripe-Seite zahlen. Ihr Ticket mit Abholzeit kommt per WhatsApp und E-Mail.'],
   price_h='Preis in US-Dollar', th=('Wer','Preis'),
   rows=[('Erwachsene (ab 9 Jahren)','75 $'),('Kinder von 5 bis 8 Jahren','37,50 $'),('Babys von 0 bis 4 Jahren','Kostenlos'),('Ab Cap Cana oder Uvero Alto','85 $ pro Erwachsenem · mindestens 4 Personen')],
   example='Beispiel: 2 Erwachsene und ein 6-jähriges Kind zahlen insgesamt 187,50 $, ohne Zusatzgebühren von uns.',
   pay_h='Mit einer Karte {pa} zahlen',
   pay='Jede Kredit- oder Debitkarte, die für Zahlungen im Ausland freigeschaltet ist, funktioniert, dazu Apple Pay und Google Pay. Die Zahlung erfolgt in US-Dollar über Stripe; wir sehen und speichern Ihre Kartendaten nicht. {conv} Wird die Zahlung abgelehnt, sind meist Auslandszahlungen gesperrt: in der Banking-App freischalten und mit demselben Link erneut versuchen.',
   conv='Ihre Bank rechnet den Betrag in {cur} um und kann je nach Karte eine Auslandseinsatzgebühr berechnen.',
   conv_usd='',
   change_h='Wenn sich Ihre Flüge ändern', change='Sie können das Datum einmal kostenlos bis 24 Stunden vorher ändern. Wenn Sie nicht teilnehmen können, stornieren Sie bis 24 Stunden vor dem Ausflug kostenlos mit voller Erstattung.',
   inc_h='Was inklusive ist', inc='Abholung am Hotel und Rückfahrt (zurück gegen 18 Uhr), Hinfahrt im Katamaran mit Musik und Open Bar, Rückfahrt im Motorkatamaran, Stopp am natürlichen Pool, Eintritt in den Nationalpark, dominikanisches Buffet-Mittagessen am Strand und Guide. Die Open Bar umfasst dominikanischen Rum, Softdrinks und Wasser. Nicht inklusive: Trinkgeld, Bier, Piña Colada und Premium-Getränke.',
   more_h='Mehr Informationen', more=[('saona-island.html','Ausflug zur Isla Saona: Fotos, Ablauf und Buchung'),('hotel-pickup-by-area.html','Abholzeit nach Hotel'),('saona-island-price.html','Preis der Isla Saona nach Gebiet'),('saona-island-with-kids.html','Isla Saona mit Kindern: Preis nach Alter'),('how-to-book-and-pay.html','Buchen und zahlen aus Ihrem Land')],
   faq_h='Häufige Fragen',
   faq=[('Kann ich mit einer Karte {pa} zahlen?','Ja, mit jeder Kredit- oder Debitkarte, die für Auslandszahlungen freigeschaltet ist, oder mit Apple Pay / Google Pay. Die Zahlung erfolgt in US-Dollar (USD) auf einer sicheren Stripe-Seite. {conv}'),
        ('Kann ich {p} schon vor der Reise buchen?','Ja. Sie können Wochen oder Monate im Voraus von zu Hause buchen. Datum wählen, online zahlen, das Ticket kommt per WhatsApp und E-Mail.'),
        ('Was passiert, wenn sich meine Flüge ändern?','Sie können das Datum einmal kostenlos bis 24 Stunden vorher ändern. Wenn Sie nicht teilnehmen können, stornieren Sie bis 24 Stunden vorher kostenlos mit voller Erstattung.'),
        ('Was zahlen Kinder?','Babys von 0 bis 4 Jahren sind kostenlos. Kinder von 5 bis 8 Jahren zahlen 37,50 $. Ab 9 Jahren gilt der Erwachsenenpreis.'),
        ('Gibt es einen deutschsprachigen Guide?','Geben Sie es bei der Buchung an: In der Regel finden wir einen deutschsprachigen Guide für Sie. Per WhatsApp antworten wir vor und nach der Buchung.'),
        ('Was passiert bei schlechtem Wetter?','Leichter Regen stoppt den Ausflug nicht. Wenn wir wegen schlechten Wetters absagen müssen, wählen Sie ein anderes Datum oder die volle Erstattung.')],
   upd='Preise, Abholzeiten und Bedingungen geprüft am 8. Dezember 2026.',
   fin_h='Bald auf dem Weg nach Punta Cana?', fin='Buchen Sie Saona vor der Abreise und stornieren Sie bis 24 Stunden vorher kostenlos, falls sich etwas ändert.',
   wa_btn='Schreiben Sie uns auf WhatsApp', wa_txt='Hallo! Ich reise {p} an und möchte die Isla Saona buchen.',
   hub_h='Isla Saona aus Ihrem Land buchen'),
 'it': dict(shell='it/saona-from-airbnb.html', crumb_home='Home', crumb_mid='Isola Saona',
   title='Isola Saona {p}: prezzo in dollari, pagamento con carta e prelievo in hotel',
   desc='Parti {p} per Punta Cana? Isola Saona a 75 $ per adulto con prelievo in hotel. Paghi con carta in dollari, cancellazione gratuita fino a 24 h prima e risposte su WhatsApp.',
   kick='Isola Saona · viaggiatori {p}', h1='Isola Saona {p}: prenota da casa e paga in dollari',
   intro='Se parti {p} per Punta Cana, puoi prenotare l’Isola Saona prima della partenza. Costa <b>75 $ per adulto</b> con prelievo nel tuo hotel di Punta Cana o Bávaro. Al banco escursioni dell’hotel la stessa gita costa circa 120 $. Paghi online con carta, in dollari americani, e cancelli gratis fino a 24 ore prima. Rispondiamo su WhatsApp.',
   cta='Prenota l’Isola Saona · 75 $', steps_h='Come prenotare {p}, in 3 passi',
   steps=['Scegli la data e quante persone (adulti e bambini).','Inserisci il tuo hotel e i tuoi contatti.','Paga con carta sulla pagina sicura di Stripe. Il biglietto con l’orario di prelievo arriva via WhatsApp ed e-mail.'],
   price_h='Prezzo in dollari americani', th=('Chi','Prezzo'),
   rows=[('Adulto (da 9 anni)','75 $'),('Bambini da 5 a 8 anni','37,50 $'),('Neonati da 0 a 4 anni','Gratis'),('Da Cap Cana o Uvero Alto','85 $ per adulto · minimo 4 persone')],
   example='Esempio: 2 adulti e un bambino di 6 anni pagano 187,50 $ in totale, senza costi extra da parte nostra.',
   pay_h='Pagare con una carta {pa}',
   pay='Funziona qualsiasi carta di credito o di debito abilitata agli acquisti all’estero, oltre ad Apple Pay e Google Pay. L’addebito è in dollari americani ed è gestito da Stripe; noi non vediamo né conserviamo i dati della tua carta. {conv} Se il pagamento viene rifiutato, di solito la carta blocca gli acquisti internazionali: abilitali dall’app della banca e riprova con lo stesso link.',
   conv='La tua banca converte l’importo in {cur} e, secondo la carta, può applicare una commissione sui pagamenti esteri.',
   conv_usd='',
   change_h='Se cambiano i tuoi voli', change='Puoi cambiare la data una volta, gratis, fino a 24 ore prima. Se non puoi venire, cancelli gratis fino a 24 ore prima dell’escursione con rimborso totale.',
   inc_h='Cosa include', inc='Prelievo in hotel e ritorno (rientro verso le 18:00), andata in catamarano con musica e open bar, ritorno in catamarano a motore, sosta alla piscina naturale, ingresso al parco nazionale, pranzo a buffet dominicano in spiaggia e guida. L’open bar include rum dominicano, bibite e acqua. Non inclusi: mance, birra, piña colada e bevande premium.',
   more_h='Altre informazioni', more=[('saona-island.html','Escursione all’Isola Saona: foto, itinerario e prenotazione'),('hotel-pickup-by-area.html','Orario di prelievo per hotel'),('saona-island-price.html','Prezzo dell’Isola Saona per zona'),('saona-island-with-kids.html','Isola Saona con bambini: prezzo per età'),('how-to-book-and-pay.html','Come prenotare e pagare dal tuo paese')],
   faq_h='Domande frequenti',
   faq=[('Posso pagare con una carta {pa}?','Sì, con qualsiasi carta di credito o di debito abilitata agli acquisti all’estero, oppure Apple Pay / Google Pay. L’addebito è in dollari americani (USD) su una pagina sicura di Stripe. {conv}'),
        ('Posso prenotare {p} prima del viaggio?','Sì. Puoi prenotare settimane o mesi prima da casa. Scegli la data, paghi online e il biglietto arriva via WhatsApp ed e-mail.'),
        ('E se cambiano i miei voli?','Puoi cambiare la data una volta, gratis, fino a 24 ore prima. Se non puoi venire, cancelli gratis fino a 24 ore prima con rimborso totale.'),
        ('Quanto pagano i bambini?','I neonati da 0 a 4 anni non pagano. Da 5 a 8 anni pagano 37,50 $. Da 9 anni pagano il prezzo adulto.'),
        ('C’è una guida che parla italiano?','Indicalo quando prenoti e facciamo il possibile per metterti con una guida che parla italiano. Su WhatsApp rispondiamo prima e dopo la prenotazione.'),
        ('E se il giorno dell’escursione fa brutto tempo?','La pioggia leggera non ferma l’escursione. Se il maltempo ci costringe ad annullare, scegli un’altra data o il rimborso totale.')],
   upd='Prezzi, orari di prelievo e condizioni verificati l’8 dicembre 2026.',
   fin_h='Parti presto?', fin='Prenota Saona prima di partire e cancella gratis fino a 24 ore prima se qualcosa cambia.',
   wa_btn='Scrivici su WhatsApp', wa_txt='Ciao! Parto {p} e voglio prenotare l’Isola Saona.',
   hub_h='Prenota l’Isola Saona dal tuo paese'),
 'pl': dict(shell='pl/saona-from-airbnb.html', crumb_home='Strona główna', crumb_mid='Wyspa Saona',
   title='Wyspa Saona z Polski: cena w dolarach, płatność kartą i odbiór z hotelu',
   desc='Lecisz z Polski do Punta Cana? Wyspa Saona za 75 $ od osoby dorosłej z odbiorem z hotelu. Płatność kartą w dolarach, darmowe anulowanie do 24 h przed i odpowiedź na WhatsAppie.',
   kick='Wyspa Saona · podróżni z Polski', h1='Wyspa Saona z Polski: zarezerwuj z domu, zapłać w dolarach',
   intro='Jeśli lecisz z Polski do Punta Cana, możesz zarezerwować wyspę Saona przed wyjazdem. Kosztuje <b>75 $ od osoby dorosłej</b> z odbiorem z hotelu w Punta Cana lub Bávaro. W biurze wycieczek w hotelu ta sama wycieczka kosztuje około 120 $. Płacisz online kartą, w dolarach amerykańskich, i anulujesz za darmo do 24 godzin przed. Odpowiadamy na WhatsAppie.',
   cta='Zarezerwuj Saonę · 75 $', steps_h='Jak zarezerwować z Polski, w 3 krokach',
   steps=['Wybierz datę i liczbę osób (dorośli i dzieci).','Podaj hotel i dane kontaktowe.','Zapłać kartą na bezpiecznej stronie Stripe. Bilet z godziną odbioru przyjdzie na WhatsApp i e-mail.'],
   price_h='Cena w dolarach amerykańskich', th=('Kto','Cena'),
   rows=[('Dorosły (od 9 lat)','75 $'),('Dzieci od 5 do 8 lat','37,50 $'),('Niemowlęta od 0 do 4 lat','Za darmo'),('Z Cap Cana lub Uvero Alto','85 $ od dorosłego · minimum 4 osoby')],
   example='Przykład: 2 dorosłych i dziecko w wieku 6 lat płacą razem 187,50 $, bez dodatkowych opłat z naszej strony.',
   pay_h='Płatność polską kartą',
   pay='Działa każda karta kredytowa lub debetowa z włączonymi płatnościami zagranicznymi, a także Apple Pay i Google Pay. Płatność jest w dolarach amerykańskich i obsługuje ją Stripe; nie widzimy ani nie przechowujemy danych Twojej karty. {conv} Jeśli płatność zostanie odrzucona, najczęściej karta blokuje transakcje zagraniczne: włącz je w aplikacji banku i spróbuj ponownie tym samym linkiem.',
   conv='Twój bank przelicza kwotę na {cur} i, zależnie od karty, może doliczyć opłatę za transakcję zagraniczną.',
   conv_usd='',
   change_h='Jeśli zmienią się loty', change='Możesz raz zmienić datę za darmo do 24 godzin przed. Jeśli nie możesz jechać, anulujesz za darmo do 24 godzin przed wycieczką z pełnym zwrotem.',
   inc_h='Co jest w cenie', inc='Odbiór z hotelu i powrót (około 18:00), rejs katamaranem z muzyką i open barem, powrót katamaranem motorowym, przystanek przy naturalnym basenie, wstęp do parku narodowego, dominikański lunch w formie bufetu na plaży i przewodnik. Open bar obejmuje dominikański rum, napoje i wodę. W cenie nie ma napiwków, piwa, piña colady ani napojów premium.',
   more_h='Więcej informacji', more=[('saona-island.html','Wycieczka na wyspę Saona: zdjęcia, plan i rezerwacja'),('hotel-pickup-by-area.html','Godzina odbioru według hotelu'),('saona-island-price.html','Cena wyspy Saona według strefy'),('saona-island-with-kids.html','Saona z dziećmi: cena według wieku'),('how-to-book-and-pay.html','Jak zarezerwować i zapłacić ze swojego kraju')],
   faq_h='Najczęstsze pytania',
   faq=[('Czy mogę zapłacić polską kartą?','Tak, każdą kartą kredytową lub debetową z włączonymi płatnościami zagranicznymi albo Apple Pay / Google Pay. Płatność jest w dolarach amerykańskich (USD) na bezpiecznej stronie Stripe. {conv}'),
        ('Czy mogę zarezerwować z Polski przed wyjazdem?','Tak. Możesz zarezerwować z wyprzedzeniem tygodni lub miesięcy. Wybierasz datę, płacisz online, a bilet przychodzi na WhatsApp i e-mail.'),
        ('Co jeśli zmienią się moje loty?','Możesz raz zmienić datę za darmo do 24 godzin przed. Jeśli nie możesz jechać, anulujesz za darmo do 24 godzin przed wycieczką z pełnym zwrotem.'),
        ('Ile płacą dzieci?','Niemowlęta od 0 do 4 lat nie płacą. Dzieci od 5 do 8 lat płacą 37,50 $. Od 9 lat obowiązuje cena dla dorosłych.'),
        ('Czy jest przewodnik mówiący po polsku?','Nie możemy zagwarantować przewodnika mówiącego po polsku. Napisz o tym przy rezerwacji, a na WhatsAppie odpowiemy przed i po rezerwacji.'),
        ('Co jeśli w dniu wycieczki jest zła pogoda?','Lekki deszcz nie odwołuje wycieczki. Jeśli musimy odwołać z powodu pogody, wybierasz inny termin albo pełny zwrot.')],
   upd='Ceny, godziny odbioru i zasady sprawdzone 8 grudnia 2026.',
   fin_h='Lecisz wkrótce?', fin='Zarezerwuj Saonę przed wyjazdem i anuluj za darmo do 24 godzin przed, jeśli coś się zmieni.',
   wa_btn='Napisz do nas na WhatsAppie', wa_txt='Dzień dobry! Lecę z Polski i chcę zarezerwować wyspę Saona.',
   hub_h='Zarezerwuj Saonę ze swojego kraju'),
}

# (idioma, archivo, nombre país para {c}, {p} "desde/aus", {pa} adjetivo de tarjeta, moneda, usd?)
P = [
 ('es','es/isla-saona-desde-colombia.html','Colombia','','','pesos colombianos',False),
 ('es','es/isla-saona-desde-chile.html','Chile','','','pesos chilenos',False),
 ('es','es/isla-saona-desde-mexico.html','México','','','pesos mexicanos',False),
 ('es','es/isla-saona-desde-peru.html','Perú','','','soles',False),
 ('es','es/isla-saona-desde-uruguay.html','Uruguay','','','pesos uruguayos',False),
 ('es','es/isla-saona-desde-paraguay.html','Paraguay','','','guaraníes',False),
 ('es','es/isla-saona-desde-ecuador.html','Ecuador','','','dólares',True),
 ('es','es/isla-saona-desde-espana.html','España','','','euros',False),
 ('en','saona-island-for-us-travelers.html','the United States','','','',True),
 ('en','saona-island-for-canadian-travelers.html','Canada','','','Canadian dollars',False),
 ('en','saona-island-for-uk-travelers.html','the UK','','','pounds',False),
 ('fr','fr/ile-saona-depuis-le-quebec.html','Québec','depuis le Québec','québécoise','dollars canadiens',False),
 ('fr','fr/ile-saona-depuis-la-france.html','France','depuis la France','française','euros',False),
 ('fr','fr/ile-saona-depuis-la-belgique.html','Belgique','depuis la Belgique','belge','euros',False),
 ('fr','fr/ile-saona-depuis-la-suisse.html','Suisse','depuis la Suisse','suisse','francs suisses',False),
 ('pt','pt/ilha-saona-saindo-do-brasil.html','Brasil','do Brasil','brasileiro','reais',False),
 ('pt','pt/ilha-saona-saindo-de-portugal.html','Portugal','de Portugal','português','euros',False),
 ('de','de/saona-aus-deutschland.html','Deutschland','aus Deutschland','aus Deutschland','Euro',False),
 ('de','de/saona-aus-der-schweiz.html','Schweiz','aus der Schweiz','aus der Schweiz','Franken',False),
 ('de','de/saona-aus-oesterreich.html','Österreich','aus Österreich','aus Österreich','Euro',False),
 ('it','it/isola-saona-dall-italia.html','Italia','dall’Italia','italiana','euro',False),
 ('pl','pl/saona-z-polski.html','Polska','z Polski','polską','złote',False),
]

def fmt(s, c, p, pa, conv):
    return s.replace('{c}', c).replace('{p}', p).replace('{pa}', pa).replace('{conv}', conv)

def esc(s):
    return s.replace('&', '&amp;').replace('"', '&quot;')

def build(lang, f, c, p, pa, cur, usd):
    T = L[lang]
    shell = (root / T['shell']).read_text()
    conv = (T['conv_usd'].replace('{c}', c) if usd else T['conv'].replace('{cur}', cur))
    F = lambda s: fmt(s, c, p, pa, conv)
    url = BASE + f
    title, desc = F(T['title']), F(T['desc'])
    # Inglés "from the United States" en breadcrumb
    cap = lambda x: x[:1].upper() + x[1:]
    crumb_last = {'es':'Desde '+c,'en':'From '+c,'fr':cap(p),'pt':cap(p),'de':cap(p),'it':cap(p),'pl':cap(p)}[lang]
    h = shell
    h = re.sub(r'<title>.*?</title>', '<title>'+title+'</title>', h, count=1)
    h = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="'+esc(desc)+'">', h, count=1)
    h = re.sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="'+esc(title)+'">', h, count=1)
    h = re.sub(r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="'+esc(desc)+'">', h, count=1)
    h = re.sub(r'<meta property="og:url" content="[^"]*">', '<meta property="og:url" content="'+url+'">', h, count=1)
    h = re.sub(r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="'+url+'">', h, count=1)
    h = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">\n?', '', h)
    # JSON-LD: conservar TravelAgency, nuevo FAQ + breadcrumb
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', h, re.S)
    d = json.loads(m.group(1))
    ta = [g for g in d['@graph'] if g['@type'] == 'TravelAgency']
    faq = [(F(q), F(a)) for q, a in T['faq']]
    home = BASE + ('' if lang == 'en' else lang + '/') + 'index.html'
    mid = BASE + ('' if lang == 'en' else lang + '/') + 'saona-island.html'
    g = ta + [{'@type':'FAQPage','inLanguage':lang,'mainEntity':[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':a}} for q,a in faq]},
              {'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':1,'name':T['crumb_home'],'item':home},{'@type':'ListItem','position':2,'name':T['crumb_mid'],'item':mid},{'@type':'ListItem','position':3,'name':crumb_last,'item':url}]}]
    h = h[:m.start(1)] + json.dumps({'@context':'https://schema.org','@graph':g}, ensure_ascii=False) + h[m.end(1):]
    # Artículo
    crumb = re.search(r'<nav class="art-crumb".*?</nav>', h, re.S).group(0)
    crumb = re.sub(r'<span>[^<]*</span></nav>$', '<span>'+crumb_last+'</span></nav>', crumb)
    rows = ''.join('<tr><th scope="row">%s</th><td>%s</td></tr>' % r for r in T['rows'])
    more = ''.join('<li><a href="%s">%s</a></li>' % m2 for m2 in T['more'])
    faqh = ''.join('<details><summary>%s</summary><p>%s</p></details>' % qa for qa in faq)
    art = ('<article class="art"><div class="wrap narrow">' + crumb +
      '<p class="kick">'+F(T['kick'])+'</p><h1>'+F(T['h1'])+'</h1><p class="intro big">'+F(T['intro'])+'</p>'
      '<p class="top-cta"><a class="btn btn-sea btn-lg" href="saona-island.html#bk-side">'+T['cta']+'</a></p>\n'
      '<h2>'+F(T['steps_h'])+'</h2><ol>'+''.join('<li>'+s+'</li>' for s in T['steps'])+'</ol>\n'
      '<h2>'+T['price_h']+'</h2><div class="art-tbl"><table><thead><tr><th scope="col">'+T['th'][0]+'</th><th scope="col">'+T['th'][1]+'</th></tr></thead><tbody>'+rows+'</tbody></table></div><p>'+T['example']+'</p>\n'
      '<h2>'+F(T['pay_h'])+'</h2><p>'+F(T['pay'])+'</p>\n'
      '<h2>'+T['change_h']+'</h2><p>'+T['change']+'</p>\n'
      '<h2>'+T['inc_h']+'</h2><p>'+T['inc']+'</p>\n'
      '<h2>'+T['more_h']+'</h2><ul class="art-links">'+more+'</ul>\n'
      '<h2>'+T['faq_h']+'</h2><div class="faq">'+faqh+'</div><p class="art-upd">'+T['upd']+'</p></div></article>')
    h = re.sub(r'<article class="art">.*?</article>', lambda _: art, h, count=1, flags=re.S)
    wa = 'https://wa.me/18299621705?text=' + urllib.parse.quote(F(T['wa_txt']), safe='')
    fin = ('<section class="final"><div class="wrap final-in"><div><h2>'+F(T['fin_h'])+'</h2><p>'+T['fin']+'</p></div><div class="final-b">'
      '<a class="btn btn-sea btn-lg hero-cta" href="saona-island.html#bk-side">'+T['cta']+'</a>'
      '<a class="btn btn-wa btn-lg" href="'+wa+'" target="_blank" rel="noopener"><svg class="wa-i" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2z"/></svg><span>'+T['wa_btn']+'</span></a></div></div></section>')
    h = re.sub(r'<section class="final">.*?</section>', lambda _: fin, h, count=1, flags=re.S)
    # Enlaces de idioma (nav y pie): a la página de Saona de cada idioma, no al Airbnb
    h = re.sub(r'<a (class="lang" )?href="[^"]*saona-(?:from|desde)-airbnb\.html([^"]*)"([^>]*hreflang=)',
               lambda m: '<a ' + (m.group(1) or '') + 'href="' + m.group(0).split('href="')[1].split('"')[0].replace('saona-from-airbnb', 'saona-island').replace('saona-desde-airbnb', 'saona-island') + '"' + m.group(3), h)
    # Sin redirección automática por idioma del navegador (la página es para un país, no tiene traducción)
    h = re.sub(r'<script>(?:(?!</script>).)*?location\.replace\((?:(?!</script>).)*</script>', '', h, flags=re.S)
    assert 'location.replace' not in h, f
    (root / f).write_text(h)
    return f, title

if __name__ == '__main__':
    for row in P:
        print(*build(*row), sep='  |  ')


# Hub: sección "desde tu país" en la página de cómo reservar y pagar de cada idioma (idempotente)
HUB = {'en':'how-to-book-and-pay.html','es':'es/como-reservar-y-pagar.html','fr':'fr/how-to-book-and-pay.html',
       'pt':'pt/how-to-book-and-pay.html','de':'de/how-to-book-and-pay.html','it':'it/how-to-book-and-pay.html','pl':'pl/how-to-book-and-pay.html'}

def hubs():
    for lang, hf in HUB.items():
        items = [(f, c, p) for (lg, f, c, p, pa, cur, usd) in P if lg == lang]
        if lang == 'es':
            items = [('es/isla-saona-desde-argentina.html', 'Argentina', '')] + items
        links = ''.join('<li><a href="%s">%s</a></li>' % (
            (f.split('/', 1)[1] if lang != 'en' else f),
            fmt(L[lang]['title'], c, p, '', '').split(':')[0].strip()) for f, c, p in items)
        block = '<!--paises--><h2>' + L[lang]['hub_h'] + '</h2><ul class="art-links">' + links + '</ul><!--/paises-->'
        path = root / hf
        h = path.read_text()
        h = re.sub(r'<!--paises-->.*?<!--/paises-->', '', h, flags=re.S)
        h = h.replace('<p class="art-upd">', block + '<p class="art-upd">', 1)
        path.write_text(h)
        print('hub', hf, len(items))

if __name__ == '__main__':
    hubs()
