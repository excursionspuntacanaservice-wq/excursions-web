#!/usr/bin/env python3
"""22-dic: páginas "Isla Saona desde <HOTEL EXACTO>" en FR, DE, PT, IT y PL (plan de la semana 21-dic).

Clarity muestra entradas de ChatGPT/Bing en FR, IT y PT a páginas de hotel, y las páginas de hotel exacto
(tools/saona_hotel_exacto_19dic.py) solo existían en EN y ES. Aquí se crean para 25 hoteles de precio estándar.

Datos (nada inventado, todo sale de lo ya publicado y revisado):
- Hotel, punto y precio: conf() del generador EN/ES (tabla PK.isl y ZONE85 de app.js).
- Nombre, zona, hora y punto en cada idioma: la página de zona <idioma>/tours-from-<slug>.html del mismo hotel
  (su fila de Isla Saona). --check falla si esa hora o ese precio no coinciden con los del generador EN/ES.
- Frases: el mismo vocabulario de <idioma>/saona-island-from-riu.html (plantilla).
Fuera de este lote: Uvero Alto y Cap Cana (precio según personas). Las páginas EN/ES no se tocan (tope de
páginas cambiadas por push); cada página nueva enlaza a sus 7 idiomas.
Enlace de entrada: bloque en <idioma>/hotel-pickup-by-area.html. Idempotente.
Uso: python3 tools/saona_hotel_exacto_idiomas_22dic.py [--check]
"""
import html, json, re, sys, pathlib, urllib.parse
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
_argv, sys.argv = sys.argv, sys.argv[:1]
import saona_hotel_exacto_19dic as H
sys.argv = _argv
R, D, MARK = H.R, H.D, H.MARK
LANGS = ('fr', 'de', 'pt', 'it', 'pl')
TPL = 'saona-island-from-riu.html'
ISO = '2026-12-22'
LOTE = ['riu-republica', 'riu-palace-bavaro', 'barcelo-bavaro-palace', 'hard-rock-punta-cana', 'dreams-macao',
        'majestic-colonial', 'occidental-caribe', 'royalton-bavaro', 'lopesan-costa-bavaro', 'melia-caribe-beach',
        'barcelo-bavaro-beach', 'impressive-punta-cana', 'riu-palace-punta-cana', 'occidental-punta-cana',
        'sunscape-coco-punta-cana', 'lopesan-serenity-bay', 'iberostar-dominicana', 'bavaro-princess',
        'catalonia-bavaro', 'riu-bambu', 'riu-palace-macao', 'ocean-blue-and-sand', 'majestic-elegance',
        'royalton-punta-cana', 'vista-sol-punta-cana',
        # 22-dic noche: 20 hoteles más de precio estándar (100 páginas; tope 150 por push). Falta lopesan-punta-cana: no tiene página de zona en estos idiomas
        'caribe-deluxe-princess', 'punta-cana-princess', 'be-live-collection', 'catalonia-royal-bavaro',
        'club-med-punta-cana', 'dreams-palm-beach', 'four-points-punta-cana', 'iberostar-punta-cana',
        'iberostar-selection-bavaro', 'lopesan-caoba-lagoon', 'lopesan-splash-cove',
        'majestic-mirage', 'natura-park', 'radisson-blu-punta-cana', 'riu-naiboa', 'serenade-punta-cana',
        'the-westin-puntacana', 'tortuga-bay', 'vik-arena-blanca', 'whala-bavaro']

# {n} hotel, {a} zona, {t} hora, {p} adulto, {k} niño, {sp} " (punto)", {spb} " (punto: <b>…</b>)", {mac} nota Macao, {cf} "punto exacto por WhatsApp"
T = {
 'fr': dict(
    title='Île Saona depuis {n} : prise en charge {t}{sp}, ${p}',
    desc='Excursion à l’île Saona avec prise en charge à {n} ({a}) : vers {t}{sp}, ${p} par adulte, ${k} pour les enfants de 5 à 8 ans, paiement par carte, annulation gratuite jusqu’à 24 h avant.',
    kick='Île Saona · {n}', h1='Île Saona depuis {n} : prise en charge {t}{sp}, ${p} par adulte',
    intro='Si vous logez à <b>{n}</b>, à {a}, nous venons vous chercher vers <b>{t}</b>{spb} pour l’île Saona et vous êtes de retour vers 18 h. Prix : <b>${p} par adulte</b>{mac}, ${k} pour les enfants de 5 à 8 ans, gratuit de 0 à 4 ans. <b>Annulation gratuite jusqu’à 24 heures avant.</b>{cf}',
    tmrw='<b>Vous partez demain ?</b> Oui. Vous pouvez réserver et payer en ligne jusqu’à 4 h (heure de Punta Cana) le jour même de l’excursion. Prise en charge à {n} vers {t}, ${p} par adulte ; le billet arrive par e-mail et WhatsApp juste après le paiement, et nous confirmons l’heure exacte sur WhatsApp la veille.',
    btn='Réserver l’île Saona · ${p}', h2='Votre prise en charge à {n}', spl='point de prise en charge', mac=' (prix de la zone de Macao)',
    cf=' Nous confirmons l’endroit exact sur WhatsApp la veille.', nospot='Entrée ou hall de l’hôtel',
    rows=['Hôtel', 'Zone', 'Prise en charge (approx.)', 'Point de prise en charge', 'Retour à l’hôtel', 'Prix par adulte', 'Enfants', 'Paiement', 'Annulation'],
    back='vers 18 h', kids='5 à 8 ans : ${k} · 0 à 4 ans : gratuit · 9 ans et plus : prix adulte',
    pay='Carte, en dollars américains, sur Stripe. Pas d’espèces.', can='Gratuite jusqu’à 24 heures avant',
    how='<h2>Comment se passe la prise en charge</h2><p>Le bus attend 10 minutes au point de prise en charge. Nous confirmons votre heure exacte sur WhatsApp la veille de l’excursion ; l’heure indiquée ici est l’heure approximative de notre tableau de prises en charge pour cet hôtel.</p>'
        '<h2>Ce qui est inclus</h2><p>Prise en charge et retour à l’hôtel, catamaran à l’aller avec musique et open bar (rhum dominicain, sodas et eau), retour en catamaran à moteur, arrêt à la piscine naturelle, entrée du parc national, déjeuner buffet dominicain et guide. Non inclus : pourboires, bière, piña colada ou boissons premium.</p>',
    see='Voir les photos, l’itinéraire et réserver l’île Saona',
    more='Toutes les excursions avec prise en charge à {n} : <a href="{zone}">excursions depuis {n}</a>.', chain=' Autres hôtels de la même chaîne : <a href="{chainf}">île Saona depuis votre hôtel</a>.',
    other=' Un autre hôtel ? Consultez la <a href="hotel-pickup-by-area.html">prise en charge par zone et par hôtel</a>. Nous ne sommes pas affiliés à {n} ; nous sommes une agence indépendante qui vient vous chercher à l’hôtel. <a href="about-us.html">Qui sommes-nous</a>.',
    faqh='Questions fréquentes',
    faq=[('Puis-je réserver l’île Saona pour demain depuis {n} ?', 'Oui. Vous pouvez réserver et payer en ligne jusqu’à 4 h (heure de Punta Cana) le jour même de l’excursion. La prise en charge à {n} est vers {t}{sp}, ${p} par adulte, annulation gratuite jusqu’à 24 heures avant.'),
         ('À quelle heure est la prise en charge à {n} pour l’île Saona ?', 'Vers {t}. L’heure exacte est confirmée sur WhatsApp la veille, et le bus attend 10 minutes.'),
         ('Où est le point de prise en charge à {n} ?', '{spot}.{cf}'),
         ('Combien coûte l’île Saona depuis {n} ?', '${p} par adulte et ${k} par enfant de 5 à 8 ans ; gratuit de 0 à 4 ans. Le prix comprend la prise en charge, le catamaran à l’aller, le catamaran à moteur au retour, le déjeuner et l’open bar de rhum, sodas et eau.'),
         ('Comment payer et puis-je annuler ?', 'Par carte sur une page Stripe, en dollars américains. Annulation gratuite jusqu’à 24 heures avant, avec remboursement complet.')],
    upd='Prix et heure de prise en charge vérifiés avec notre tableau de prises en charge le 22 décembre 2026.',
    home='Accueil', saona='Île Saona', wa='Bonjour ! Je voudrais faire l’île Saona. Mon hôtel est {n}',
    hub='Une page par hôtel : heure, point de prise en charge et prix'),
 'de': dict(
    title='Insel Saona ab {n}: Abholung {t}{sp}, ${p}',
    desc='Ausflug zur Insel Saona mit Abholung am {n} ({a}): gegen {t}{sp}, ${p} pro Erwachsenem, ${k} für Kinder von 5 bis 8 Jahren, Zahlung per Karte, kostenlose Stornierung bis 24 Stunden vorher.',
    kick='Insel Saona · {n}', h1='Insel Saona ab {n}: Abholung {t}{sp}, ${p} pro Erwachsenem',
    intro='Wenn Sie im <b>{n}</b> in {a} wohnen, holen wir Sie gegen <b>{t}</b>{spb} für die Insel Saona ab, zurück sind Sie gegen 18 Uhr. Preis: <b>${p} pro Erwachsenem</b>{mac}, ${k} für Kinder von 5 bis 8 Jahren, 0 bis 4 Jahre kostenlos. <b>Kostenlose Stornierung bis 24 Stunden vorher.</b>{cf}',
    tmrw='<b>Morgen schon?</b> Ja. Sie können bis 4:00 Uhr (Ortszeit Punta Cana) am Tag des Ausflugs online buchen und bezahlen. Abholung am {n} gegen {t}, ${p} pro Erwachsenem; das Ticket kommt direkt nach der Zahlung per E-Mail und WhatsApp, und die genaue Uhrzeit bestätigen wir am Vortag per WhatsApp.',
    btn='Insel Saona buchen · ${p}', h2='Ihre Abholung am {n}', spl='Abholpunkt', mac=' (Preis für das Gebiet Macao)',
    cf=' Den genauen Ort bestätigen wir am Vortag per WhatsApp.', nospot='Eingang oder Lobby des Hotels',
    rows=['Hotel', 'Gebiet', 'Abholung (ca.)', 'Abholpunkt', 'Zurück im Hotel', 'Preis pro Erwachsenem', 'Kinder', 'Zahlung', 'Stornierung'],
    back='gegen 18 Uhr', kids='5 bis 8 Jahre: ${k} · 0 bis 4 Jahre: kostenlos · ab 9 Jahren: Erwachsenenpreis',
    pay='Karte, in US-Dollar, über Stripe. Kein Bargeld.', can='Kostenlos bis 24 Stunden vorher',
    how='<h2>So funktioniert die Abholung</h2><p>Der Bus wartet 10 Minuten am Abholpunkt. Die genaue Uhrzeit bestätigen wir am Vortag der Tour per WhatsApp; die Zeit auf dieser Seite ist die ungefähre aus unserer Abholtabelle für dieses Hotel.</p>'
        '<h2>Was inklusive ist</h2><p>Abholung und Rückfahrt zum Hotel, Hinfahrt im Katamaran mit Musik und Open Bar (dominikanischer Rum, Softdrinks und Wasser), Rückfahrt im Motorkatamaran, Stopp am Naturpool, Eintritt in den Nationalpark, dominikanisches Mittagsbuffet und Guide. Nicht inklusive: Trinkgeld, Bier, Piña Colada oder Premium-Getränke.</p>',
    see='Fotos und Ablauf ansehen und Insel Saona buchen',
    more='Alle Ausflüge mit Abholung am {n}: <a href="{zone}">Ausflüge ab {n}</a>.', chain=' Weitere Hotels derselben Kette: <a href="{chainf}">Insel Saona ab Ihrem Hotel</a>.',
    other=' Ein anderes Hotel? Siehe die <a href="hotel-pickup-by-area.html">Abholung nach Gebiet und Hotel</a>. Wir sind nicht mit {n} verbunden; wir sind eine unabhängige Agentur, die Sie im Hotel abholt. <a href="about-us.html">Über uns</a>.',
    faqh='Häufige Fragen',
    faq=[('Kann ich die Insel Saona ab {n} für morgen buchen?', 'Ja. Sie können bis 4:00 Uhr (Ortszeit Punta Cana) am Tag des Ausflugs online buchen und bezahlen. Die Abholung am {n} ist gegen {t}{sp}, ${p} pro Erwachsenem, kostenlose Stornierung bis 24 Stunden vorher.'),
         ('Wann ist die Abholung am {n} für die Insel Saona?', 'Gegen {t}. Die genaue Uhrzeit bestätigen wir am Vortag per WhatsApp, und der Bus wartet 10 Minuten.'),
         ('Wo ist der Abholpunkt am {n}?', '{spot}.{cf}'),
         ('Was kostet die Insel Saona ab {n}?', '${p} pro Erwachsenem und ${k} pro Kind von 5 bis 8 Jahren; 0 bis 4 Jahre kostenlos. Inklusive Abholung, Katamaran hin, Motorkatamaran zurück, Mittagessen und Open Bar mit Rum, Softdrinks und Wasser.'),
         ('Wie zahle ich und kann ich stornieren?', 'Per Karte auf einer Stripe-Seite, in US-Dollar. Stornierung bis 24 Stunden vorher kostenlos, mit voller Erstattung.')],
    upd='Preis und Abholzeit am 22. Dezember 2026 mit unserer Abholtabelle geprüft.',
    home='Start', saona='Insel Saona', wa='Hallo! Ich möchte zur Insel Saona. Mein Hotel ist {n}',
    hub='Eine Seite pro Hotel: Abholzeit, Abholpunkt und Preis'),
 'pt': dict(
    title='Ilha Saona saindo de {n}: busca {t}{sp}, ${p}',
    desc='Passeio à Ilha Saona com busca em {n} ({a}): por volta das {t}{sp}, ${p} por adulto, ${k} para crianças de 5 a 8 anos, pagamento com cartão, cancelamento grátis até 24 horas antes.',
    kick='Ilha Saona · {n}', h1='Ilha Saona saindo de {n}: busca {t}{sp}, ${p} por adulto',
    intro='Se você está hospedado em <b>{n}</b>, em {a}, buscamos você por volta das <b>{t}</b>{spb} para a Ilha Saona e você volta por volta das 18h. Preço: <b>${p} por adulto</b>{mac}, ${k} para crianças de 5 a 8 anos, de 0 a 4 anos grátis. <b>Cancelamento grátis até 24 horas antes.</b>{cf}',
    tmrw='<b>Vai amanhã?</b> Sim. Você pode reservar e pagar online até as 4h (horário de Punta Cana) do próprio dia do passeio. Busca em {n} por volta das {t}, ${p} por adulto; o ticket chega por e-mail e WhatsApp logo após o pagamento, e confirmamos o horário exato pelo WhatsApp na véspera.',
    btn='Reservar Ilha Saona · ${p}', h2='Sua busca em {n}', spl='ponto de busca', mac=' (preço da região de Macao)',
    cf=' Confirmamos o local exato pelo WhatsApp na véspera.', nospot='Entrada ou lobby do hotel',
    rows=['Hotel', 'Região', 'Busca (aprox.)', 'Ponto de busca', 'Volta ao hotel', 'Preço por adulto', 'Crianças', 'Pagamento', 'Cancelamento'],
    back='por volta das 18h', kids='5 a 8 anos: ${k} · 0 a 4 anos: grátis · 9 anos ou mais: preço de adulto',
    pay='Cartão, em dólares americanos, no Stripe. Sem dinheiro.', can='Grátis até 24 horas antes',
    how='<h2>Como funciona a busca</h2><p>O ônibus espera 10 minutos no ponto de busca. Confirmamos seu horário exato pelo WhatsApp na véspera do passeio; o horário desta página é o aproximado da nossa tabela de buscas para este hotel.</p>'
        '<h2>O que está incluído</h2><p>Busca e volta ao hotel, catamarã na ida com música e open bar (rum dominicano, refrigerantes e água), volta de catamarã a motor, parada na piscina natural, entrada do parque nacional, almoço buffet dominicano e guia. Não incluído: gorjetas, cerveja, piña colada ou bebidas premium.</p>',
    see='Ver fotos, roteiro e reservar a Ilha Saona',
    more='Todos os passeios com busca em {n}: <a href="{zone}">passeios saindo de {n}</a>.', chain=' Outros hotéis da mesma rede: <a href="{chainf}">Ilha Saona saindo do seu hotel</a>.',
    other=' Outro hotel? Veja a <a href="hotel-pickup-by-area.html">busca por região e por hotel</a>. Não somos afiliados a {n}; somos uma agência independente que busca você no hotel. <a href="about-us.html">Quem somos</a>.',
    faqh='Perguntas frequentes',
    faq=[('Posso reservar a Ilha Saona para amanhã saindo de {n}?', 'Sim. Você pode reservar e pagar online até as 4h (horário de Punta Cana) do próprio dia do passeio. A busca em {n} é por volta das {t}{sp}, ${p} por adulto, cancelamento grátis até 24 horas antes.'),
         ('Que horas é a busca em {n} para a Ilha Saona?', 'Por volta das {t}. O horário exato é confirmado pelo WhatsApp na véspera, e o ônibus espera 10 minutos.'),
         ('Onde é o ponto de busca em {n}?', '{spot}.{cf}'),
         ('Quanto custa a Ilha Saona saindo de {n}?', '${p} por adulto e ${k} por criança de 5 a 8 anos; de 0 a 4 anos grátis. Inclui busca, catamarã na ida, catamarã a motor na volta, almoço e open bar de rum, refrigerantes e água.'),
         ('Como pago e posso cancelar?', 'Com cartão em uma página do Stripe, em dólares americanos. O cancelamento é grátis até 24 horas antes, com reembolso total.')],
    upd='Preço e horário de busca conferidos com a nossa tabela de buscas em 22 de dezembro de 2026.',
    home='Início', saona='Ilha Saona', wa='Olá! Quero fazer a Ilha Saona. Meu hotel é {n}',
    hub='Uma página por hotel: horário, ponto de busca e preço'),
 'it': dict(
    title='Isola Saona da {n}: prelievo {t}{sp}, ${p}',
    desc='Escursione all’Isola Saona con prelievo a {n} ({a}): verso le {t}{sp}, ${p} per adulto, ${k} per i bambini da 5 a 8 anni, pagamento con carta, cancellazione gratuita fino a 24 ore prima.',
    kick='Isola Saona · {n}', h1='Isola Saona da {n}: prelievo {t}{sp}, ${p} per adulto',
    intro='Se alloggi a <b>{n}</b>, a {a}, passiamo a prenderti verso le <b>{t}</b>{spb} per l’Isola Saona e rientri verso le 18:00. Prezzo: <b>${p} per adulto</b>{mac}, ${k} per i bambini da 5 a 8 anni, da 0 a 4 anni gratis. <b>Cancellazione gratuita fino a 24 ore prima.</b>{cf}',
    tmrw='<b>Parti domani?</b> Sì. Puoi prenotare e pagare online fino alle 4:00 (ora di Punta Cana) del giorno stesso dell’escursione. Prelievo a {n} verso le {t}, ${p} per adulto; il biglietto arriva per e-mail e WhatsApp subito dopo il pagamento e l’orario esatto lo confermiamo su WhatsApp il giorno prima.',
    btn='Prenota l’Isola Saona · ${p}', h2='Il tuo prelievo a {n}', spl='punto di prelievo', mac=' (prezzo della zona di Macao)',
    cf=' Il punto esatto lo confermiamo su WhatsApp il giorno prima.', nospot='Ingresso o lobby dell’hotel',
    rows=['Hotel', 'Zona', 'Prelievo (circa)', 'Punto di prelievo', 'Rientro in hotel', 'Prezzo per adulto', 'Bambini', 'Pagamento', 'Cancellazione'],
    back='verso le 18:00', kids='5–8 anni: ${k} · 0–4 anni: gratis · dai 9 anni: prezzo adulto',
    pay='Carta, in dollari americani, su Stripe. Niente contanti.', can='Gratuita fino a 24 ore prima',
    how='<h2>Come funziona il prelievo</h2><p>Il bus attende 10 minuti al punto di prelievo. L’orario esatto lo confermiamo su WhatsApp il giorno prima dell’escursione; l’orario di questa pagina è quello approssimativo della nostra tabella dei prelievi per questo hotel.</p>'
        '<h2>Cosa è incluso</h2><p>Prelievo e rientro in hotel, catamarano all’andata con musica e open bar (rum dominicano, bibite e acqua), ritorno in catamarano a motore, sosta alla piscina naturale, ingresso al parco nazionale, pranzo a buffet dominicano e guida. Non incluso: mance, birra, piña colada o bevande premium.</p>',
    see='Vedi foto, itinerario e prenota l’Isola Saona',
    more='Tutte le escursioni con prelievo a {n}: <a href="{zone}">escursioni da {n}</a>.', chain=' Altri hotel della stessa catena: <a href="{chainf}">Isola Saona dal tuo hotel</a>.',
    other=' Un altro hotel? Vedi il <a href="hotel-pickup-by-area.html">prelievo per zona e per hotel</a>. Non siamo affiliati a {n}; siamo un’agenzia indipendente che ti preleva in hotel. <a href="about-us.html">Chi siamo</a>.',
    faqh='Domande frequenti',
    faq=[('Posso prenotare l’Isola Saona per domani da {n}?', 'Sì. Puoi prenotare e pagare online fino alle 4:00 (ora di Punta Cana) del giorno stesso dell’escursione. Il prelievo a {n} è verso le {t}{sp}, ${p} per adulto, cancellazione gratuita fino a 24 ore prima.'),
         ('A che ora è il prelievo a {n} per l’Isola Saona?', 'Verso le {t}. L’orario esatto viene confermato su WhatsApp il giorno prima e il bus attende 10 minuti.'),
         ('Dov’è il punto di prelievo a {n}?', '{spot}.{cf}'),
         ('Quanto costa l’Isola Saona da {n}?', '${p} per adulto e ${k} per bambino da 5 a 8 anni; da 0 a 4 anni gratis. Include prelievo, catamarano all’andata, catamarano a motore al ritorno, pranzo e open bar con rum, bibite e acqua.'),
         ('Come pago e posso cancellare?', 'Con carta su una pagina Stripe, in dollari americani. La cancellazione è gratuita fino a 24 ore prima, con rimborso completo.')],
    upd='Prezzo e orario di prelievo verificati con la nostra tabella dei prelievi il 22 dicembre 2026.',
    home='Home', saona='Isola Saona', wa='Ciao! Vorrei fare l’Isola Saona. Il mio hotel è {n}',
    hub='Una pagina per hotel: orario, punto di prelievo e prezzo'),
 'pl': dict(
    title='Wyspa Saona z hotelu {n}: odbiór {t}{sp}, ${p}',
    desc='Wycieczka na wyspę Saona z odbiorem z hotelu {n} ({a}): około {t}{sp}, ${p} za osobę dorosłą, ${k} za dzieci od 5 do 8 lat, płatność kartą, bezpłatne anulowanie do 24 godzin przed.',
    kick='Wyspa Saona · {n}', h1='Wyspa Saona z hotelu {n}: odbiór {t}{sp}, ${p} za osobę dorosłą',
    intro='Jeśli mieszkasz w hotelu <b>{n}</b> (strefa: {a}), odbieramy Cię około <b>{t}</b>{spb} na wyspę Saona, a wracasz około 18:00. Cena: <b>${p} za osobę dorosłą</b>{mac}, ${k} za dzieci od 5 do 8 lat, od 0 do 4 lat gratis. <b>Bezpłatne anulowanie do 24 godzin przed.</b>{cf}',
    tmrw='<b>Jedziesz jutro?</b> Tak. Rezerwujesz i płacisz online do 4:00 (czasu Punta Cana) w dniu wycieczki. Odbiór z hotelu {n} około {t}, ${p} za osobę dorosłą; bilet przychodzi e-mailem i na WhatsAppie zaraz po płatności, a dokładną godzinę potwierdzamy na WhatsAppie dzień wcześniej.',
    btn='Rezerwuj wyspę Saona · ${p}', h2='Twój odbiór z hotelu {n}', spl='miejsce odbioru', mac=' (cena dla strefy Macao)',
    cf=' Dokładne miejsce potwierdzamy na WhatsAppie dzień wcześniej.', nospot='Wejście lub lobby hotelu',
    rows=['Hotel', 'Strefa', 'Odbiór (ok.)', 'Miejsce odbioru', 'Powrót do hotelu', 'Cena za osobę dorosłą', 'Dzieci', 'Płatność', 'Anulowanie'],
    back='około 18:00', kids='5–8 lat: ${k} · 0–4 lata: gratis · od 9 lat: cena dla dorosłych',
    pay='Kartą, w dolarach amerykańskich, przez Stripe. Bez gotówki.', can='Bezpłatne do 24 godzin przed',
    how='<h2>Jak wygląda odbiór</h2><p>Autobus czeka 10 minut w miejscu odbioru. Dokładną godzinę potwierdzamy na WhatsAppie dzień przed wycieczką; godzina na tej stronie jest przybliżona i pochodzi z naszej tabeli odbiorów dla tego hotelu.</p>'
        '<h2>Co jest w cenie</h2><p>Odbiór i powrót do hotelu, katamaran w jedną stronę z muzyką i open barem (dominikański rum, napoje i woda), powrót katamaranem motorowym, postój przy naturalnym basenie, wstęp do parku narodowego, dominikański obiad w formie bufetu i przewodnik. Nie ma w cenie: napiwków, piwa, piña colady ani napojów premium.</p>',
    see='Zobacz zdjęcia, plan i zarezerwuj wyspę Saona',
    more='Wszystkie wycieczki z odbiorem z hotelu {n}: <a href="{zone}">wycieczki z hotelu {n}</a>.', chain=' Inne hotele tej samej sieci: <a href="{chainf}">wyspa Saona z Twojego hotelu</a>.',
    other=' Inny hotel? Zobacz <a href="hotel-pickup-by-area.html">odbiór według strefy i hotelu</a>. Nie jesteśmy powiązani z hotelem {n}; jesteśmy niezależną agencją, która odbiera Cię z hotelu. <a href="about-us.html">O nas</a>.',
    faqh='Najczęstsze pytania',
    faq=[('Czy mogę zarezerwować wyspę Saona na jutro z hotelu {n}?', 'Tak. Rezerwujesz i płacisz online do 4:00 (czasu Punta Cana) w dniu wycieczki. Odbiór z hotelu {n} jest około {t}{sp}, ${p} za osobę dorosłą, bezpłatne anulowanie do 24 godzin przed.'),
         ('O której jest odbiór z hotelu {n} na wyspę Saona?', 'Około {t}. Dokładną godzinę potwierdzamy na WhatsAppie dzień wcześniej, a autobus czeka 10 minut.'),
         ('Gdzie jest miejsce odbioru w hotelu {n}?', '{spot}.{cf}'),
         ('Ile kosztuje wyspa Saona z hotelu {n}?', '${p} za osobę dorosłą i ${k} za dziecko od 5 do 8 lat; od 0 do 4 lat gratis. W cenie odbiór, katamaran, łódź motorowa, obiad i open bar z rumem, napojami i wodą.'),
         ('Jak zapłacić i czy mogę anulować?', 'Kartą na stronie Stripe, w dolarach amerykańskich. Anulowanie jest bezpłatne do 24 godzin przed, z pełnym zwrotem.')],
    upd='Cena i godzina odbioru sprawdzone z naszą tabelą odbiorów 22 grudnia 2026.',
    home='Start', saona='Wyspa Saona', wa='Cześć! Chcę jechać na wyspę Saona. Mój hotel to {n}',
    hub='Jedna strona na hotel: godzina, miejsce odbioru i cena'),
}

def esc(s): return html.escape(s, quote=True)
def digits(s): return re.sub(r'\D', '', s)

def zone_lang(lang, zslug):
    f = f'{lang}/tours-from-{zslug}.html'
    s = (R / f).read_text(encoding='utf-8')
    name = html.unescape(re.search(r'<nav class="art-crumb"[^>]*>.*?<span>([^<]*)</span></nav>', s).group(1))
    area = html.unescape(re.search(r'<p class="kick">([^<]*)</p>', s).group(1)).split('·')[-1].strip()
    row = H.SA.search(s)
    return dict(file=f, name=name, area=area, row=[html.unescape(x) for x in row.groups()] if row else None)

def cfgs():
    out = []
    by = {z: (z, p, ch) for z, p, ch in H.HOTELS}
    for zslug in LOTE:
        z, pslug, chain = by[zslug]
        E, _S, _z = H.conf(z, pslug, chain)
        assert not E.get('var'), zslug
        for lang in LANGS:
            zi = zone_lang(lang, zslug)
            t, _, spot = (zi['row'][1] if zi['row'] else '').partition(' · ')
            out.append(dict(lang=lang, zslug=zslug, pslug=pslug, chain=chain, E=E, z=zi, name=zi['name'], area=zi['area'],
                            t=t.strip(), spot=spot.strip(), p=E['p'], k=E['k'], c=E['c'], out=f'{lang}/saona-island-from-{pslug}.html'))
    return out

def texts(c):
    L = T[c['lang']]; n = c['name']
    spot = c['spot']
    v = dict(n=n, a=c['area'], t=c['t'], p=c['p'], k=c['k'], sp=f' ({spot})' if spot else '', mac=L['mac'] if c['p'] == '85' else '', cf='' if spot else L['cf'])
    vh = dict(v, n=html.escape(n), spb=f' ({L["spl"]} : <b>{html.escape(spot)}</b>)'.replace(' :', ' :' if c['lang'] == 'fr' else ':') if spot else '')
    q = urllib.parse.quote(c['E']['name'])
    chainf = f'saona-island-from-{c["chain"]}.html' if c['chain'] and (R / c['lang'] / f'saona-island-from-{c["chain"]}.html').exists() else None
    spot_cap = (spot[0].upper() + spot[1:]) if spot else L['nospot']
    d = dict(title=L['title'].format(**v), desc=L['desc'].format(**v), kick=L['kick'].format(**v), h1=L['h1'].format(**v),
             intro=L['intro'].format(**vh), tmrw=L['tmrw'].format(**vh), btn=L['btn'].format(**v), h2=L['h2'].format(**vh),
             btnhref=f'saona-island.html?hotel={q}#bk-side',
             rows=list(zip(L['rows'], [n, c['area'], c['t'], spot_cap, L['back'], '$' + c['p'], L['kids'].format(**v), L['pay'], L['can']])),
             more='<p>' + L['more'].format(n=html.escape(n), zone=f'tours-from-{c["zslug"]}.html') + (L['chain'].format(chainf=chainf) if chainf else '') + L['other'].format(n=html.escape(n)) + '</p>',
             faq=[(qq.format(**v), aa.format(spot=spot_cap, **v)) for qq, aa in L['faq']], wa=L['wa'].format(**v))
    return L, d

def alts(pslug):
    en, es = f'saona-island-from-{pslug}.html', f'es/isla-saona-desde-{pslug}.html'
    a = [('en', en), ('es', es)] + [(l, f'{l}/saona-island-from-{pslug}.html') for l in ('fr', 'pt', 'de', 'it', 'pl')] + [('x-default', en)]
    return a

def _build(c):
    L, d = texts(c)
    s = (R / c['lang'] / TPL).read_text(encoding='utf-8')
    head, body = s.split('</head>', 1)
    i = body.index('<main id="main">'); pre, rest = body[:i], body[i:]
    url = D + c['out']; new = f'saona-island-from-{c["pslug"]}.html'
    for old, nw in (('isla-saona-desde-riu.html', f'isla-saona-desde-{c["pslug"]}.html'), (TPL, new)):
        head = head.replace(old, nw); pre = pre.replace(old, nw)
    head = re.sub(r'<title>[^<]*</title>', '<title>' + esc(d['title']) + '</title>', head, count=1)
    for a in ('name="description"', 'property="og:description"', 'name="twitter:description"'):
        head = re.sub(r'(<meta ' + a + r' content=")[^"]*', lambda m: m.group(1) + esc(d['desc']), head)
    for a in ('property="og:title"', 'name="twitter:title"'):
        head = re.sub(r'(<meta ' + a + r' content=")[^"]*', lambda m: m.group(1) + esc(d['title']), head)
    head = re.sub(r'<link rel="canonical" href="[^"]*"', f'<link rel="canonical" href="{url}"', head)
    head = re.sub(r'(<meta property="og:url" content=")[^"]*', lambda m: m.group(1) + url, head)
    head = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">', '', head)
    al = ''.join(f'<link rel="alternate" hreflang="{l}" href="{D}{f}">' for l, f in alts(c['pslug']))
    head = head.replace('<link rel="canonical"', al + '<link rel="canonical"', 1)
    faq = {"@type": "FAQPage", "inLanguage": c['lang'], "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in d['faq']]}
    pref = c['lang'] + '/'
    crumbs = {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": L['home'], "item": D + pref + 'index.html'},
        {"@type": "ListItem", "position": 2, "name": L['saona'], "item": D + pref + 'saona-island.html'},
        {"@type": "ListItem", "position": 3, "name": c['name'], "item": url}]}
    tr = H.trip(c['lang'], url, d['h1'], d['desc'])
    tr["offers"] = H.offer(c['p'], url, 'per adult, hotel pickup included, free cancellation up to 24 h before', ISO)
    m = re.search(r'(<script type="application/ld\+json">)(.*?)(</script>)', head, re.S)
    data = json.loads(m.group(2)); g = data['@graph'] if '@graph' in data else [data]
    g = [x for x in g if x.get('@type') not in ('FAQPage', 'BreadcrumbList', 'TouristTrip', 'Article', 'AggregateRating')] + [faq, crumbs, tr]
    head = head[:m.start(2)] + json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False) + head[m.end(2):]
    rows = ''.join(f'<tr><th scope="row">{esc(a)}</th><td>{esc(b)}</td></tr>' for a, b in d['rows'])
    fq = '<div class="faq">' + ''.join(f'<details><summary>{html.escape(q, quote=False)}</summary><p>{html.escape(a, quote=False)}</p></details>' for q, a in d['faq']) + '</div>'
    main = (f'<main id="main"><article class="art" {MARK}><div class="wrap narrow"><nav class="art-crumb" aria-label="Breadcrumb"><a href="index.html">{L["home"]}</a><span aria-hidden="true">/</span><a href="saona-island.html">{L["saona"]}</a><span aria-hidden="true">/</span><span>{esc(c["name"])}</span></nav>'
            f'<p class="kick">{esc(d["kick"])}</p><h1>{esc(d["h1"])}</h1><p class="intro big">{d["intro"]}</p>'
            f'<p class="tmrw">{d["tmrw"]}</p><p class="top-cta"><a class="btn btn-sea btn-lg" href="{d["btnhref"]}">{d["btn"]}</a></p>'
            f'<h2>{d["h2"]}</h2><div class="art-tbl"><table><tbody>{rows}</tbody></table></div>{L["how"]}'
            f'<p><a href="saona-island.html">{L["see"]}</a></p>'
            f'{d["more"]}<h2>{L["faqh"]}</h2>{fq}<p class="art-upd">{L["upd"]}</p></div></article>')
    j = rest.index('</article>') + len('</article>')
    tail = rest[j:]
    tail, n1 = re.subn(r'(class="btn btn-sea btn-lg hero-cta" href=")[^"]*(">[^<]*· )\$\d+', lambda m: m.group(1) + d['btnhref'] + m.group(2) + '$' + c['p'], tail, count=1)
    tail, n2 = re.subn(r'(https://wa\.me/18299621705\?text=)[^"]*', lambda m: m.group(1) + urllib.parse.quote(d['wa']), tail, count=1)
    out = head + '</head>' + pre + main + tail
    assert TPL not in out.split('<main')[0], c['out']
    return H.SM.apply(c['out'], out)

HUBF = 'hotel-pickup-by-area.html'
def hub(lang, cs):
    p = R / lang / HUBF; s = p.read_text(encoding='utf-8')
    s = re.sub(r'<!--hxhub-->.*?<!--/hxhub-->', '', s, flags=re.S)
    items = [f'<a href="saona-island-from-{x["pslug"]}.html">{esc(x["name"])}</a> · {x["t"]} · ' + H.SM.lbl(x['out'], x['p'], lang) for x in sorted(cs, key=lambda x: H.norm(x['name']))]
    block = f'<!--hxhub--><h2>{T[lang]["hub"]}</h2><p class="hx-links">' + ' | '.join(items) + '</p><!--/hxhub-->'
    hs = list(re.finditer(r'<h2>[^<]*</h2>', s)); a = hs[-1].start()
    return s[:a] + block + s[a:]

def sitemap_new(cs):
    p = R / 'sitemap.xml'; s = p.read_text(encoding='utf-8'); add = ''
    for c in cs:
        if f'<loc>{D}{c["out"]}</loc>' in s: continue
        alt = ''.join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{D}{f}"/>' for l, f in alts(c['pslug']))
        add += f'<url><loc>{D}{c["out"]}</loc><lastmod>{ISO}</lastmod>{alt}</url>\n'
    return s.replace('</urlset>', add + '</urlset>') if add else s

import hotel_fechas_familia_24dic as FECHAS
PROHIBIDO = re.compile(r'toujours de la place|immer Platz|sempre tem vaga|sempre posto|zawsze są miejsca|\$69\b|derni[eè]res places|letzte Pl[aä]tze|[uú]ltimas vagas|ultimi posti|ostatnie miejsca', re.I)

def build(c):
    """La página más la línea de días sin salida (24-dic), para que regenerar no la borre."""
    s = _build(c)
    return FECHAS.page(s, c['lang']) if c['lang'] in FECHAS.IDIOMAS else s

def check():
    bad = []; cs = cfgs()
    if len(cs) != len(LOTE) * len(LANGS): bad.append(f'configs {len(cs)}')
    for c in cs:
        E = c['E']
        if not c['z']['row']: bad.append(f"{c['z']['file']}: sin fila de Isla Saona"); continue
        if digits(c['t']) != digits(E['t']): bad.append(f"{c['out']}: hora {c['t']} ≠ {E['t']} (tabla)")
        if not (c['z']['row'][2].startswith('$' + E['p']) or (H.SM.is_mc(c['out']) and H.SM.mc_row_ok(c['z']['row'][2]))): bad.append(f"{c['out']}: precio {c['z']['row'][2]} ≠ ${E['p']}")
        if bool(c['spot']) != bool(E['c']): bad.append(f"{c['out']}: punto '{c['spot']}' vs tabla {E['c']}")
        p = R / c['out']
        if not p.exists(): bad.append(f"{c['out']}: falta"); continue
        s = p.read_text(encoding='utf-8')
        if s != build(c): bad.append(f"{c['out']}: no coincide con el generador (regenerar)")
        ti = html.unescape(re.search(r'<title>([^<]*)</title>', s).group(1))
        for need in (c['name'], c['t'], '$' + E['p']):
            if need not in ti: bad.append(f"{c['out']}: título sin {need}")
        if f'<html lang="{c["lang"]}"' not in s: bad.append(f"{c['out']}: lang")
        if PROHIBIDO.search(s.split('<main', 1)[1].split('</article>', 1)[0]): bad.append(f"{c['out']}: frase prohibida")
        if f'href="saona-island-from-{c["pslug"]}.html"' not in (R / c['lang'] / HUBF).read_text(encoding='utf-8'): bad.append(f"{c['lang']}/{HUBF} no enlaza {c['out']}")
        if f'<loc>{D}{c["out"]}</loc>' not in (R / 'sitemap.xml').read_text(encoding='utf-8'): bad.append(f"sitemap sin {c['out']}")
        for l, f in alts(c['pslug']):
            if not (R / f).exists(): bad.append(f"{c['out']}: hreflang a página que no existe {f}")
    if bad:
        print('FALLA saona_hotel_exacto_idiomas_22dic:'); [print(' -', b) for b in bad[:40]]; sys.exit(1)
    print(f'OK saona_hotel_exacto_idiomas_22dic: {len(cs)} páginas ({len(LOTE)} hoteles × {len(LANGS)} idiomas)')

def main():
    if '--check' in sys.argv: return check()
    cs = cfgs()
    for c in cs:
        p = R / c['out']
        assert not p.exists() or MARK in p.read_text(encoding='utf-8'), f'{c["out"]} ya existe y no es de este generador'
        p.write_text(build(c), encoding='utf-8')
    for lang in LANGS:
        (R / lang / HUBF).write_text(hub(lang, [c for c in cs if c['lang'] == lang]), encoding='utf-8')
    (R / 'sitemap.xml').write_text(sitemap_new(cs), encoding='utf-8')
    H.locks([c['out'] for c in cs])
    print(f'{len(cs)} páginas escritas')

if __name__ == '__main__':
    main()
