/* Excursions Punta Cana — booking logic. No secrets here: prices are recomputed on the server (Make). */
(function () {
  'use strict';
  // Edad de los niños en el mensaje prellenado (caso Sunscape Coco 12-dic y Grand Sirenis 19-nov): el formulario ya dice
  // "Niños 5–8"; si el mensaje solo dice "1 niño", Sofía pregunta la edad y el visitante de la web se va sin contestar.
  var KR_W = { es: ' de {r} años', en: ' aged {r}', fr: ' de {r} ans', pt: ' de {r} anos', de: ' ({r} Jahre)', it: ' di {r} anni', pl: ' ({r} lat)' };
  function KR(el) {
    try {
      var x = el && el.nodeType ? el : null; if (!x) return '';
      var fld = x.closest && x.closest('.fld'), s = '';
      var ids = (x.getAttribute('aria-labelledby') || '').split(/\s+/);
      ids.forEach(function (i) { var n = i && document.getElementById(i); if (n) s += ' ' + n.textContent; });
      if (x.id) { var lb = document.querySelector('label[for="' + x.id + '"]'); if (lb) s += ' ' + lb.textContent; }
      if (fld) s += ' ' + fld.textContent;
      var m = s.match(/(\d{1,2})\s*[\u2013\-]\s*(\d{1,2})/); if (!m) return '';
      var L2 = (document.documentElement.lang || 'en').slice(0, 2).toLowerCase();
      return (KR_W[L2] || KR_W.en).replace('{r}', m[1] + '\u2013' + m[2]);
    } catch (e) { return ''; }
  }
  window.epcKR = KR;
  // Reseñas tocables (Clarity 12-dic: 46 clics muertos y 6 de rabia en saona-island.html#reviews; Meli "can I see the reviews?").
  // Cada tarjeta de reseña abre la ficha real de Google (el mismo enlace de "Read all our reviews").
  document.addEventListener('click', function (e) {
    var rv = e.target && e.target.closest ? e.target.closest('.revs .rv') : null; if (!rv) return;
    var sec = rv.closest('.revs'), a = sec && sec.querySelector('a.rev-top, .rev-more a'); if (!a || !a.href) return;
    try { if (window.clarity) window.clarity('event', 'rev_card'); } catch (x) {}
    window.open(a.href, '_blank', 'noopener');
  });
  var HOOK = 'https://hook.us2.make.com/vltk2rjofnamalnoqjqu73projgi94nb' /* 1-ene noche: checkout v15 Make 7686949 = v14 + snorkel y caballos con la hora marcada «por confirmar». Volver = v14 7684352 (xl3bcma8lnluu56w9yg2ua7ke28dwgqv), sigue activo. 1-ene: checkout v14 Make 7684352 = v13 + Party Boat y Saona VIP con la hora marcada «por confirmar» en el pago y el ticket. Volver = v13 7637758 (nnhc0o61bh6ti52n2dj34kcprwb995ft), sigue activo. 29-dic: checkout v13 Make 7637758 = v12 + caballos cerrados el 31-dic y el 1-ene (dueño). Volver = v12 7608600 (mhh0nd1zydpztoy6sqihbr769qg8dgpb), sigue activo. 27-dic: checkout v12 Make 7608600 = v11 + delfines desde mañana, hora por confirmar (Carlos). Volver = v11 7603112 (u9qw4wm8wxfz3ekwdor9j8jsl3b71tlg), sigue activo. 26-dic: checkout v11 Make 7603112 = v10 + Hard Rock con precio de Bávaro (Carlos). Volver = v10 7588539 (qlorcag9i7z5c9rr2fcmw6uwuj56v5ve), sigue activo. 25-dic: checkout v10 Make 7588539 = v9 + Royalton Splash con precio de Bávaro (Carlos). Volver = v9 7586724 (cioa7xnectrh97vv7st76lsujgdks511), sigue activo. 24-dic: checkout v9 Make 7586724 = v8 + Saona VIP desde Uvero $135/$75 también con 4+. Volver = v8 7576430 (v91cuepjjq7p036qk5wfel3ow2j3secn), sigue activo. 23-dic: checkout v8 Make 7576430 = v7 + Saona clásica se paga el mismo día hasta las 4 AM RD (v7 la rechazaba: 20-dic, 5 intentos de un cliente). Volver = v7 7556085 (rtdexeugtloig86qvpv9ltkcgf2tkkn3), sigue activo. 22-dic: checkout v7 Make 7556085 = v6 + Party Boat/Snorkel $75 (niño snorkel $37.50) desde Uvero Alto/Cap Cana/Macao. v6 7514136 (qt1x5...) sigue activo para cachés; volver = ese hook. 19-dic: checkout v6 Make 7514136 = v5 + Riu Palace Macao $75 (no zona 85). v5 7511650 (rbcw32...) sigue activo para cachés. 18-dic: checkout v5 Make 7511650 = v4 + buggy VIP (veh 5-8: $125/$135/$170/$190; 1-4 igual: $80/$90/familiar $135/$180). v4 7483261 (ug1o...) sigue activo para cachés */, LEAD_HOOK = 'https://hook.us2.make.com/ckkn6bita5ehxtn5tykmfxfv6b6cnobb', WA = '18299621705', S = {"en": {"book": "Book now", "book_total": "Book & pay securely · {t}", "opening": "Opening secure payment…", "err_pay": "We couldn't open the payment page. Message us on WhatsApp (link below) and we'll send you a secure payment link right away.", "err_fields": "Please fill in the highlighted fields.", "wa_msg": "Hi! I'd like to book {tour}", "wa_on": " on {d}", "wa_for": " for {a} adult(s)", "wa_kids": " and {c} child(ren)", "date_ph": "Choose a date", "pk_val_near": "Entrance of a hotel near: ", "pk_val_meet": "Meeting point: Petromovil Las Canas del Este", "avail": "Check availability", "brk": "{p} = {t} · no extra fees", "brk_veh": "Total {t} · no extra fees", "child": " child", "children": " children", "avail_ok": "Available on {d}", "step1": "Step 1 of 2 · Date and people", "step2": "Step 2 of 2 · Pickup and contact", "pick_date": "Choose a date to check availability.", "change": "Change", "adult": " adult", "adults": " adults", "kids": " kids", "lead_ok": "Sent! Check your inbox (and the spam folder, just in case). We’ll also remind you before your trip.", "lead_err": "We couldn’t send it right now. Try again in a minute or message us on WhatsApp.", "lead_email": "Enter a valid email.", "save_t": "Not booking today? Save this tour", "save_p": "We email you your hotel’s pickup time, the price and the link to book. No payment.", "save_b": "Send", "close": "Close"}, "es": {"book": "Reservar", "book_total": "Reservar y pagar seguro · {t}", "opening": "Abriendo el pago seguro…", "err_pay": "No pudimos abrir la página de pago. Escríbenos por WhatsApp (enlace abajo) y te enviamos el link de pago seguro al momento.", "err_fields": "Completa los campos marcados.", "wa_msg": "¡Hola! Quiero reservar {tour}", "wa_on": " para el {d}", "wa_for": " para {a} adulto(s)", "wa_kids": " y {c} niño(s)", "date_ph": "Elige una fecha", "pk_val_near": "Entrada de hotel cerca de: ", "pk_val_meet": "Punto de encuentro: Petromovil Las Canas del Este", "avail": "Ver disponibilidad", "brk": "{p} = {t} · sin cargos extra", "brk_veh": "Total {t} · sin cargos extra", "child": " niño", "children": " niños", "avail_ok": "Disponible el {d}", "step1": "Paso 1 de 2 · Fecha y personas", "step2": "Paso 2 de 2 · Recogida y contacto", "pick_date": "Elige una fecha para ver disponibilidad.", "change": "Cambiar", "adult": " adulto", "adults": " adultos", "kids": " niños", "lead_ok": "¡Enviado! Revisa tu correo (y la carpeta de spam, por si acaso). También te recordamos antes de tu viaje.", "lead_err": "No pudimos enviarlo ahora. Inténtalo en un minuto o escríbenos por WhatsApp.", "lead_email": "Escribe un correo válido.", "save_t": "¿Hoy no reservas? Guarda este tour", "save_p": "Te mandamos por correo la hora de recogida de tu hotel, el precio y el link para reservar. Sin pago.", "save_b": "Enviar", "close": "Cerrar"}};
  S.fr = {"book": "Réserver", "book_total": "Réserver et payer en sécurité · {t}", "opening": "Ouverture du paiement sécurisé…", "err_pay": "Nous n’avons pas pu ouvrir la page de paiement. Touchez « Demander d’abord sur WhatsApp » et nous vous envoyons tout de suite un lien de paiement sécurisé.", "err_fields": "Remplissez les champs signalés.", "wa_msg": "Bonjour ! Je voudrais réserver {tour}", "wa_on": " le {d}", "wa_for": " pour {a} adulte(s)", "wa_kids": " et {c} enfant(s)", "date_ph": "Choisir une date", "pk_val_near": "Entrée d’un hôtel près de : ", "pk_val_meet": "Point de rendez-vous : Petromovil Las Canas del Este", "avail": "Voir les disponibilités", "brk": "{p} = {t} · sans frais supplémentaires", "brk_veh": "Total {t} · sans frais supplémentaires", "child": " enfant", "children": " enfants", "avail_ok": "Disponible le {d}", "step1": "Étape 1 sur 2 · Date et personnes", "step2": "Étape 2 sur 2 · Prise en charge et contact", "pick_date": "Choisissez une date pour voir les disponibilités.", "change": "Modifier", "adult": " adulte", "adults": " adultes", "kids": " enfants", "lead_ok": "Envoyé ! Vérifiez votre boîte mail (et les spams, au cas où). Nous vous ferons aussi un rappel avant votre voyage.", "lead_err": "Envoi impossible pour le moment. Réessayez dans une minute ou écrivez-nous sur WhatsApp.", "lead_email": "Saisissez un e-mail valide.", "save_t": "Vous ne réservez pas aujourd’hui ? Gardez cette excursion", "save_p": "Nous vous envoyons par e-mail l’heure de prise en charge à votre hôtel, le prix et le lien pour réserver. Sans paiement.", "save_b": "Envoyer", "close": "Fermer"}; S.pt = {"book": "Reservar", "book_total": "Reservar e pagar com segurança · {t}", "opening": "Abrindo o pagamento seguro…", "err_pay": "Não conseguimos abrir a página de pagamento. Toque em \"Perguntar antes no WhatsApp\" e enviamos na hora um link de pagamento seguro.", "err_fields": "Preencha os campos destacados.", "wa_msg": "Olá! Quero reservar {tour}", "wa_on": " para o dia {d}", "wa_for": " para {a} adulto(s)", "wa_kids": " e {c} criança(s)", "date_ph": "Escolha uma data", "pk_val_near": "Entrada de um hotel perto de: ", "pk_val_meet": "Ponto de encontro: Petromovil Las Canas del Este", "avail": "Ver disponibilidade", "brk": "{p} = {t} · sem taxas extras", "brk_veh": "Total {t} · sem taxas extras", "child": " criança", "children": " crianças", "avail_ok": "Disponível em {d}", "step1": "Passo 1 de 2 · Data e pessoas", "step2": "Passo 2 de 2 · Busca no hotel e contato", "pick_date": "Escolha uma data para ver a disponibilidade.", "change": "Alterar", "adult": " adulto", "adults": " adultos", "kids": " crianças", "lead_ok": "Enviado! Confira seu e-mail (e a pasta de spam, por via das dúvidas). Também lembramos você antes da viagem.", "lead_err": "Não conseguimos enviar agora. Tente de novo em um minuto ou fale conosco no WhatsApp.", "lead_email": "Digite um e-mail válido.", "save_t": "Não vai reservar hoje? Salve este passeio", "save_p": "Enviamos por e-mail o horário de busca no seu hotel, o preço e o link para reservar. Sem pagamento.", "save_b": "Enviar", "close": "Fechar"}; S.de = {"book": "Jetzt buchen", "book_total": "Buchen & sicher bezahlen · {t}", "opening": "Sichere Zahlung wird geöffnet…", "err_pay": "Wir konnten die Zahlungsseite nicht öffnen. Tippen Sie auf „Vorher auf WhatsApp fragen“ und wir senden Ihnen sofort einen sicheren Zahlungslink.", "err_fields": "Bitte füllen Sie die markierten Felder aus.", "wa_msg": "Hallo! Ich möchte {tour} buchen", "wa_on": " am {d}", "wa_for": " für {a} Erwachsene(n)", "wa_kids": " und {c} Kind(er)", "date_ph": "Datum wählen", "pk_val_near": "Eingang eines Hotels in der Nähe von: ", "pk_val_meet": "Treffpunkt: Petromovil Las Canas del Este", "avail": "Verfügbarkeit prüfen", "brk": "{p} = {t} · keine Zusatzkosten", "brk_veh": "Gesamt {t} · keine Zusatzkosten", "child": " Kind", "children": " Kinder", "avail_ok": "Verfügbar am {d}", "step1": "Schritt 1 von 2 · Datum und Personen", "step2": "Schritt 2 von 2 · Abholung und Kontakt", "pick_date": "Wählen Sie ein Datum, um die Verfügbarkeit zu sehen.", "change": "Ändern", "adult": " Erwachsener", "adults": " Erwachsene", "kids": " Kinder", "lead_ok": "Gesendet! Schauen Sie in Ihr Postfach (und sicherheitshalber in den Spam-Ordner). Vor Ihrer Reise erinnern wir Sie noch einmal.", "lead_err": "Das Senden hat gerade nicht geklappt. Versuchen Sie es in einer Minute erneut oder schreiben Sie uns auf WhatsApp.", "lead_email": "Geben Sie eine gültige E-Mail ein.", "save_t": "Heute nicht buchen? Ausflug merken", "save_p": "Wir senden Ihnen per E-Mail die Abholzeit an Ihrem Hotel, den Preis und den Buchungslink. Ohne Zahlung.", "save_b": "Senden", "close": "Schließen"}; S.it = {"book": "Prenota ora", "book_total": "Prenota e paga in sicurezza · {t}", "opening": "Apertura del pagamento sicuro…", "err_pay": "Non siamo riusciti ad aprire la pagina di pagamento. Tocca «Chiedi prima su WhatsApp» e ti inviamo subito un link di pagamento sicuro.", "err_fields": "Compila i campi evidenziati.", "wa_msg": "Ciao! Vorrei prenotare {tour}", "wa_on": " per il {d}", "wa_for": " per {a} adulto/i", "wa_kids": " e {c} bambino/i", "date_ph": "Scegli una data", "pk_val_near": "Ingresso di un hotel vicino a: ", "pk_val_meet": "Punto d’incontro: Petromovil Las Canas del Este", "avail": "Verifica disponibilità", "brk": "{p} = {t} · nessun costo extra", "brk_veh": "Totale {t} · nessun costo extra", "child": " bambino", "children": " bambini", "avail_ok": "Disponibile il {d}", "step1": "Passo 1 di 2 · Data e persone", "step2": "Passo 2 di 2 · Prelievo e contatto", "pick_date": "Scegli una data per vedere la disponibilità.", "change": "Modifica", "adult": " adulto", "adults": " adulti", "kids": " bambini", "lead_ok": "Inviato! Controlla la tua casella (e lo spam, per sicurezza). Ti mandiamo anche un promemoria prima del viaggio.", "lead_err": "Non siamo riusciti a inviarlo ora. Riprova tra un minuto o scrivici su WhatsApp.", "lead_email": "Inserisci un’email valida.", "save_t": "Non prenoti oggi? Salva questa escursione", "save_p": "Ti inviamo via email l’orario di prelievo al tuo hotel, il prezzo e il link per prenotare. Nessun pagamento.", "save_b": "Invia", "close": "Chiudi"}; S.pl = {"book": "Zarezerwuj", "book_total": "Zarezerwuj i zapłać bezpiecznie · {t}", "opening": "Otwieramy bezpieczną płatność…", "err_pay": "Nie udało się otworzyć strony płatności. Dotknij „Zapytaj najpierw na WhatsAppie”, a od razu wyślemy Ci bezpieczny link do płatności.", "err_fields": "Uzupełnij zaznaczone pola.", "wa_msg": "Dzień dobry! Chcę zarezerwować: {tour}", "wa_on": " na {d}", "wa_for": " dla {a} dorosłych", "wa_kids": " i {c} dzieci", "date_ph": "Wybierz datę", "pk_val_near": "Wejście do hotelu w pobliżu: ", "pk_val_meet": "Punkt zbiórki: Petromovil Las Canas del Este", "avail": "Sprawdź dostępność", "brk": "{p} = {t} · bez dodatkowych opłat", "brk_veh": "Razem {t} · bez dodatkowych opłat", "child": " dziecko", "children": " dzieci", "avail_ok": "Dostępne {d}", "step1": "Krok 1 z 2 · Data i osoby", "step2": "Krok 2 z 2 · Odbiór i kontakt", "pick_date": "Wybierz datę, aby sprawdzić dostępność.", "change": "Zmień", "adult": " dorosły", "adults": " dorosłych", "kids": " dzieci", "lead_ok": "Wysłane! Sprawdź skrzynkę (i na wszelki wypadek folder spam). Przypomnimy Ci też przed podróżą.", "lead_err": "Nie udało się teraz wysłać. Spróbuj za minutę albo napisz do nas na WhatsAppie.", "lead_email": "Wpisz poprawny e-mail.", "save_t": "Nie rezerwujesz dziś? Zapisz tę wycieczkę", "save_p": "Wyślemy Ci e-mailem godzinę odbioru z Twojego hotelu, cenę i link do rezerwacji. Bez płatności.", "save_b": "Wyślij", "close": "Zamknij"};
  var XT = {"This tour does not run on {a}. Next departure: {b}. Book it here online.": {"fr": "Cette excursion n’a pas lieu le {a}. Prochain départ : {b}. Réservez-la ici en ligne.", "pt": "Este passeio não sai em {a}. Próxima saída: {b}. Reserve aqui online.", "de": "Diese Tour findet am {a} nicht statt. Nächster Termin: {b}. Hier online buchen.", "it": "Questa escursione non parte il {a}. Prossima partenza: {b}. Prenota qui online.", "pl": "Ta wycieczka nie odbywa się {a}. Następny termin: {b}. Zarezerwuj tutaj online."}, "Tomorrow, {a}, this tour does not run. These do: ": {"fr": "Demain, {a}, cette excursion n’a pas lieu. Celles-ci oui : ", "pt": "Amanhã, {a}, este passeio não sai. Estes saem: ", "de": "Morgen, {a}, findet diese Tour nicht statt. Diese schon: ", "it": "Domani, {a}, questa escursione non parte. Queste sì: ", "pl": "Jutro, {a}, ta wycieczka się nie odbywa. Te tak: "}, "Horseback riding does not run on {a}. Next departure: {b}. Book it here online.": {"fr": "La balade à cheval n’a pas lieu le {a}. Prochain départ : {b}. Réservez-la ici en ligne.", "pt": "O passeio a cavalo não sai em {a}. Próxima saída: {b}. Reserve aqui online.", "de": "Der Ausritt findet am {a} nicht statt. Nächster Termin: {b}. Hier online buchen.", "it": "La passeggiata a cavallo non parte il {a}. Prossima partenza: {b}. Prenotala qui online.", "pl": "Przejażdżka konna nie odbywa się {a}. Następny termin: {b}. Zarezerwuj ją tutaj online."}, "Continue": {"fr": "Continuer", "pt": "Continuar", "de": "Weiter", "it": "Continua", "pl": "Dalej"}, "Your date: {d}": {"fr": "Votre date : {d}", "pt": "Sua data: {d}", "de": "Ihr Termin: {d}", "it": "La tua data: {d}", "pl": "Twoja data: {d}"}, "Approximate pickup at your hotel: ": {"fr": "Prise en charge approximative à votre hôtel : ", "pt": "Busca aproximada no seu hotel: ", "de": "Ungefähre Abholung an Ihrem Hotel: ", "it": "Prelievo approssimativo al tuo hotel: ", "pl": "Przybliżony odbiór z hotelu: "}, ". We confirm the exact time after you pay.": {"fr": ". Nous confirmons l’heure exacte après le paiement.", "pt": ". Confirmamos o horário exato depois do pagamento.", "de": ". Die genaue Uhrzeit bestätigen wir nach der Zahlung.", "it": ". Confermiamo l’orario esatto dopo il pagamento.", "pl": ". Dokładną godzinę potwierdzamy po płatności."}, "On January 1 we confirm the boat time and your pickup on WhatsApp.": {"fr": "Le 1er janvier, nous vous confirmons l’heure du bateau et la prise en charge par WhatsApp.", "pt": "No dia 1º de janeiro, confirmamos o horário do barco e a busca pelo WhatsApp.", "de": "Am 1. Januar bestätigen wir Ihnen die Bootszeit und die Abholung per WhatsApp.", "it": "Il 1º gennaio ti confermiamo l’orario della barca e il prelievo su WhatsApp.", "pl": "1 stycznia potwierdzimy godzinę rejsu i odbiór przez WhatsApp."}, "Type your hotel to see your pickup time.": {"fr": "Indiquez votre hôtel pour voir votre heure de prise en charge.", "pt": "Digite seu hotel e veja seu horário de busca.", "de": "Geben Sie Ihr Hotel ein und sehen Sie Ihre Abholzeit.", "it": "Scrivi il tuo hotel e vedi il tuo orario di ritiro.", "pl": "Wpisz swój hotel, a zobaczysz godzinę odbioru."}, "Saona Island does not run on {a}. Next departure: {b}. Book it here online.": {"fr": "L’excursion à l’île Saona n’a pas lieu le {a}. Prochain départ : le {b}. Réservez-la ici en ligne.", "pt": "O passeio à Ilha Saona não sai em {a}. Próxima saída: {b}. Reserve aqui online.", "de": "Der Ausflug zur Insel Saona findet am {a} nicht statt. Nächster Termin: {b}. Hier online buchen.", "it": "L’escursione all’Isola Saona non parte il {a}. Prossima partenza: {b}. Prenota qui online.", "pl": "Wycieczka na wyspę Saona nie odbywa się {a}. Najbliższy termin: {b}. Zarezerwuj tutaj online."}, "That date has passed. Pick another one.": {"fr": "Cette date est passée. Choisissez-en une autre.", "pt": "Essa data já passou. Escolha outra.", "de": "Dieses Datum ist vorbei. Wählen Sie ein anderes.", "it": "Questa data è passata. Scegline un’altra.", "pl": "Ten termin już minął. Wybierz inny."}, "That date can’t be booked online.": {"fr": "Cette date ne peut pas être réservée en ligne.", "pt": "Essa data não pode ser reservada online.", "de": "Dieses Datum kann nicht online gebucht werden.", "it": "Questa data non si può prenotare online.", "pl": "Tego terminu nie można zarezerwować online."}, "Message us on WhatsApp and we’ll check": {"fr": "Écrivez-nous sur WhatsApp et nous vérifions", "pt": "Fale conosco no WhatsApp e consultamos", "de": "Schreiben Sie uns auf WhatsApp, wir prüfen das", "it": "Scrivici su WhatsApp e verifichiamo", "pl": "Napisz do nas na WhatsAppie, sprawdzimy"}, "Hi, is there space for ": {"fr": "Bonjour, y a-t-il de la place pour ", "pt": "Olá, tem vaga para ", "de": "Hallo, gibt es noch Platz für ", "it": "Ciao, c’è posto per ", "pl": "Dzień dobry, czy są miejsca na "}, "Today": {"fr": "Aujourd’hui", "pt": "Hoje", "de": "Heute", "it": "Oggi", "pl": "Dziś"}, "Always space available: book until 4:00 AM Punta Cana time on the day of the tour.": {"fr": "Toujours de la place : réservez jusqu’à 4 h (heure de Punta Cana) le jour même de l’excursion.", "pt": "Sempre tem vaga: reserve até as 4h (horário de Punta Cana) do próprio dia do passeio.", "de": "Immer Platz frei: Buchen Sie bis 4 Uhr (Ortszeit Punta Cana) am Tag des Ausflugs.", "it": "C’è sempre posto: prenota fino alle 4:00 (ora di Punta Cana) del giorno stesso dell’escursione.", "pl": "Zawsze są miejsca: rezerwuj do 4:00 (czasu Punta Cana) w dniu wycieczki."}, "Tomorrow": {"fr": "Demain", "pt": "Amanhã", "de": "Morgen", "it": "Domani", "pl": "Jutro"}, "Day after": {"fr": "Après-demain", "pt": "Depois de amanhã", "de": "Übermorgen", "it": "Dopodomani", "pl": "Pojutrze"}, "For tomorrow? Book before 10:00 PM Punta Cana time.": {"fr": "Pour demain ? Réservez avant 22 h, heure de Punta Cana.", "pt": "Para amanhã? Reserve antes das 22h, horário de Punta Cana.", "de": "Für morgen? Buchen Sie vor 22 Uhr (Ortszeit Punta Cana).", "it": "Per domani? Prenota prima delle 22:00, ora di Punta Cana.", "pl": "Na jutro? Zarezerwuj przed 22:00 czasu Punta Cana."}, "Min. 4 people from your hotel · Book on WhatsApp": {"fr": "Min. 4 personnes depuis votre hôtel · Réserver sur WhatsApp", "pt": "Mín. 4 pessoas do seu hotel · Reservar pelo WhatsApp", "de": "Min. 4 Personen ab Ihrem Hotel · Über WhatsApp buchen", "it": "Min. 4 persone dal tuo hotel · Prenota su WhatsApp", "pl": "Min. 4 osoby z Twojego hotelu · Zarezerwuj przez WhatsApp"}, "Hi, is there space for tomorrow?": {"fr": "Bonjour, y a-t-il de la place pour demain ?", "pt": "Olá, tem vaga para amanhã?", "de": "Hallo, gibt es für morgen noch Platz?", "it": "Ciao, c’è posto per domani?", "pl": "Dzień dobry, czy są miejsca na jutro?"}, "Choose an option": {"fr": "Choisissez une option", "pt": "Escolha uma opção", "de": "Option wählen", "it": "Scegli un’opzione", "pl": "Wybierz opcję"}, "Remove ": {"fr": "Retirer ", "pt": "Remover ", "de": "Entfernen: ", "it": "Rimuovi ", "pl": "Usuń "}, "Add ": {"fr": "Ajouter ", "pt": "Adicionar ", "de": "Hinzufügen: ", "it": "Aggiungi ", "pl": "Dodaj "}, ". Departure ": {"fr": ". Départ ", "pt": ". Saída ", "de": ". Abfahrt ", "it": ". Partenza ", "pl": ". Wyjazd "}, " (pickup ": {"fr": " (prise en charge ", "pt": " (busca ", "de": " (Abholung ", "it": " (prelievo ", "pl": " (odbiór "}, "Uvero Alto and Cap Cana hotels: $85 per adult / $42.50 per child, direct pickup at your hotel, minimum 4 people.": {"fr": "Hôtels d’Uvero Alto et de Cap Cana : 85 $ par adulte / 42,50 $ par enfant, prise en charge directe à votre hôtel, minimum 4 personnes.", "pt": "Hotéis de Uvero Alto e Cap Cana: US$ 85 por adulto / US$ 42,50 por criança, busca direto no seu hotel, mínimo 4 pessoas.", "de": "Hotels in Uvero Alto und Cap Cana: $85 pro Erwachsenem / $42.50 pro Kind, Abholung direkt an Ihrem Hotel, mindestens 4 Personen.", "it": "Hotel di Uvero Alto e Cap Cana: $85 per adulto / $42.50 per bambino, prelievo diretto al tuo hotel, minimo 4 persone.", "pl": "Hotele w Uvero Alto i Cap Cana: $85 za dorosłego / $42.50 za dziecko, odbiór bezpośrednio z Twojego hotelu, minimum 4 osoby."}, "Departure": {"fr": "Départ", "pt": "Saída", "de": "Abfahrt", "it": "Partenza", "pl": "Wyjazd"}, "Pickup time at your hotel: ": {"fr": "Heure de prise en charge à votre hôtel : ", "pt": "Horário de busca no seu hotel: ", "de": "Abholzeit an Ihrem Hotel: ", "it": "Orario di prelievo al tuo hotel: ", "pl": "Godzina odbioru z Twojego hotelu: "}, "Sunset ride from 4:00 to 6:00 PM. We confirm your hotel pickup time on WhatsApp.": {"fr": "Balade au coucher du soleil de 16 h à 18 h. Nous confirmons l’heure de prise en charge sur WhatsApp.", "pt": "Passeio ao pôr do sol das 16h às 18h. Confirmamos o horário de busca no WhatsApp.", "de": "Ausritt zum Sonnenuntergang von 16 bis 18 Uhr. Die Abholzeit bestätigen wir auf WhatsApp.", "it": "Passeggiata al tramonto dalle 16:00 alle 18:00. Confermiamo l’orario di prelievo su WhatsApp.", "pl": "Przejażdżka o zachodzie słońca od 16:00 do 18:00. Godzinę odbioru potwierdzamy na WhatsAppie."}, "We confirm your pickup time on WhatsApp.": {"fr": "Nous confirmons votre heure de prise en charge sur WhatsApp.", "pt": "Confirmamos seu horário de busca no WhatsApp.", "de": "Wir bestätigen Ihre Abholzeit auf WhatsApp.", "it": "Confermiamo l’orario di prelievo su WhatsApp.", "pl": "Godzinę odbioru potwierdzamy na WhatsAppie."}, "The 3:00 PM boat is adults only (18+). With children, choose the 12:00 PM family boat.": {"fr": "Le bateau de 15 h est réservé aux adultes (18+). Avec des enfants, choisissez le bateau familial de 12 h.", "pt": "O barco das 15h é só para adultos (18+). Com crianças, escolha o barco familiar das 12h.", "de": "Das Boot um 15 Uhr ist nur für Erwachsene (18+). Mit Kindern wählen Sie das Familienboot um 12 Uhr.", "it": "La barca delle 15:00 è solo per adulti (18+). Con bambini scegli la barca per famiglie delle 12:00.", "pl": "Łódź o 15:00 jest tylko dla dorosłych (18+). Z dziećmi wybierz rodzinną łódź o 12:00."}, "From Uvero Alto and Cap Cana hotels this tour runs with 4 people or more. Message us on WhatsApp and we will help you.": {"fr": "Depuis les hôtels d’Uvero Alto et de Cap Cana, cette excursion part à partir de 4 personnes. Écrivez-nous sur WhatsApp et nous vous aidons.", "pt": "Dos hotéis de Uvero Alto e Cap Cana este passeio sai a partir de 4 pessoas. Fale conosco no WhatsApp e ajudamos você.", "de": "Ab Hotels in Uvero Alto und Cap Cana findet dieser Ausflug ab 4 Personen statt. Schreiben Sie uns auf WhatsApp, wir helfen Ihnen.", "it": "Dagli hotel di Uvero Alto e Cap Cana questa escursione parte con almeno 4 persone. Scrivici su WhatsApp e ti aiutiamo.", "pl": "Z hoteli w Uvero Alto i Cap Cana ta wycieczka odbywa się od 4 osób. Napisz do nas na WhatsAppie, pomożemy."}, " · $85 per adult, min. 4 people": {"fr": " · 85 $ par adulte, min. 4 personnes", "pt": " · US$ 85 por adulto, mín. 4 pessoas", "de": " · $85 pro Erwachsenem, mind. 4 Personen", "it": " · $85 per adulto, min. 4 persone", "pl": " · $85 za dorosłego, min. 4 osoby"}, "Photo": {"fr": "Photo", "pt": "Foto", "de": "Foto", "it": "Foto", "pl": "Zdjęcie"}, "Close": {"fr": "Fermer", "pt": "Fechar", "de": "Schließen", "it": "Chiudi", "pl": "Zamknij"}, "Previous": {"fr": "Précédente", "pt": "Anterior", "de": "Zurück", "it": "Precedente", "pl": "Poprzednie"}, "Next": {"fr": "Suivante", "pt": "Próxima", "de": "Weiter", "it": "Successiva", "pl": "Następne"}, "Pick a date · $": {"fr": "Choisir une date · $", "pt": "Escolha a data · US$ ", "de": "Datum wählen · $", "it": "Scegli una data · $", "pl": "Wybierz datę · $"}, " per adult": {"fr": " par adulte", "pt": " por adulto", "de": " pro Erwachsenem", "it": " a persona adulta", "pl": " za osobę dorosłą"}, "Your payment wasn’t completed, so the tour isn’t booked yet. You can try again or message us.": {"fr": "Le paiement n’a pas abouti, l’excursion n’est donc pas encore réservée. Vous pouvez réessayer ou nous écrire.", "pt": "O pagamento não foi concluído, então o passeio ainda não está reservado. Você pode tentar de novo ou falar conosco.", "de": "Ihre Zahlung wurde nicht abgeschlossen, der Ausflug ist also noch nicht gebucht. Versuchen Sie es erneut oder schreiben Sie uns.", "it": "Il pagamento non è stato completato, quindi l’escursione non è ancora prenotata. Puoi riprovare o scriverci.", "pl": "Płatność nie została zakończona, więc wycieczka nie jest jeszcze zarezerwowana. Możesz spróbować ponownie albo do nas napisać."}, "Need it for tomorrow?": {"fr": "Besoin pour demain ?", "pt": "Precisa para amanhã?", "de": "Für morgen?", "it": "Ti serve per domani?", "pl": "Potrzebujesz na jutro?"}, "Message us and we’ll check with the operator": {"fr": "Écrivez-nous et nous vérifions avec l’opérateur", "pt": "Fale conosco e consultamos o operador", "de": "Schreiben Sie uns, wir fragen beim Veranstalter nach", "it": "Scrivici e verifichiamo con l’operatore", "pl": "Napisz do nas, sprawdzimy u organizatora"}, "Pickup at your hotel: ": {"fr": "Prise en charge à votre hôtel : ", "pt": "Busca no seu hotel: ", "de": "Abholung an Ihrem Hotel: ", "it": "Prelievo al tuo hotel: ", "pl": "Odbiór z Twojego hotelu: "}, " (we confirm on WhatsApp the day before)": {"fr": " (nous la confirmons sur WhatsApp la veille)", "pt": " (confirmamos pelo WhatsApp na véspera)", "de": " (wir bestätigen sie am Vortag auf WhatsApp)", "it": " (te lo confermiamo su WhatsApp il giorno prima)", "pl": " (potwierdzamy na WhatsAppie dzień wcześniej)"}, "Your pickup: ": {"fr": "Votre prise en charge : ", "pt": "Sua busca: ", "de": "Ihre Abholung: ", "it": "Il tuo prelievo: ", "pl": "Twój odbiór: "}, ". We confirm it on WhatsApp the day before.": {"fr": ". Nous la confirmons sur WhatsApp la veille.", "pt": ". Confirmamos pelo WhatsApp na véspera.", "de": ". Wir bestätigen sie am Vortag auf WhatsApp.", "it": ". Te lo confermiamo su WhatsApp il giorno prima.", "pl": ". Potwierdzamy na WhatsAppie dzień wcześniej."}, ". My date: ": {"fr": ". Ma date : ", "pt": ". Minha data: ", "de": ". Mein Datum: ", "it": ". La mia data: ", "pl": ". Mój termin: "}, " From Uvero Alto and Cap Cana hotels: $85 per adult, $42.50 children 5–8, minimum 4 people.": {"fr": " Depuis les hôtels d’Uvero Alto et de Cap Cana : 85 $ par adulte, 42,50 $ enfants de 5 à 8 ans, minimum 4 personnes.", "pt": " Dos hotéis de Uvero Alto e Cap Cana: US$ 85 por adulto, US$ 42,50 crianças de 5 a 8 anos, mínimo 4 pessoas.", "de": " Ab Hotels in Uvero Alto und Cap Cana: $85 pro Erwachsenem, $42.50 Kinder 5–8 Jahre, mindestens 4 Personen.", "it": " Dagli hotel di Uvero Alto e Cap Cana: $85 per adulto, $42.50 bambini 5–8 anni, minimo 4 persone.", "pl": " Z hoteli w Uvero Alto i Cap Cana: $85 za dorosłego, $42.50 dzieci 5–8 lat, minimum 4 osoby."}, " From Uvero Alto and Cap Cana the VIP is booked on WhatsApp.": {"fr": " Depuis Uvero Alto et Cap Cana, le VIP se réserve sur WhatsApp.", "pt": " De Uvero Alto e Cap Cana, o VIP é reservado pelo WhatsApp.", "de": " Ab Uvero Alto und Cap Cana wird das VIP über WhatsApp gebucht.", "it": " Da Uvero Alto e Cap Cana il VIP si prenota su WhatsApp.", "pl": " Z Uvero Alto i Cap Cana VIP rezerwuje się przez WhatsApp."}, "From Uvero Alto and Cap Cana hotels the Saona VIP is booked on WhatsApp. We open the chat with your booking already written.": {"fr": "Depuis les hôtels d’Uvero Alto et de Cap Cana, la Saona VIP se réserve sur WhatsApp. Nous ouvrons le chat avec votre réservation déjà écrite.", "pt": "Dos hotéis de Uvero Alto e Cap Cana, a Saona VIP é reservada pelo WhatsApp. Abrimos o chat com sua reserva já escrita.", "de": "Ab Hotels in Uvero Alto und Cap Cana wird die Saona VIP über WhatsApp gebucht. Wir öffnen den Chat mit Ihrer Buchung bereits ausgefüllt.", "it": "Dagli hotel di Uvero Alto e Cap Cana la Saona VIP si prenota su WhatsApp. Apriamo la chat con la tua prenotazione già scritta.", "pl": "Z hoteli w Uvero Alto i Cap Cana Saonę VIP rezerwuje się przez WhatsApp. Otworzymy czat z gotową rezerwacją."}, "Uvero Alto and Cap Cana: VIP on WhatsApp": {"fr": "Uvero Alto et Cap Cana : VIP sur WhatsApp", "pt": "Uvero Alto e Cap Cana: VIP pelo WhatsApp", "de": "Uvero Alto und Cap Cana: VIP über WhatsApp", "it": "Uvero Alto e Cap Cana: VIP su WhatsApp", "pl": "Uvero Alto i Cap Cana: VIP przez WhatsApp"}, "From your hotel there is only the mid-morning departure. Choose \"Mid-morning\".": {"fr": "Depuis votre hôtel, il n’y a que le départ de milieu de matinée. Choisissez « Milieu de matinée ».", "pt": "Do seu hotel só há a saída do meio da manhã. Escolha \"Meio da manhã\".", "de": "Ab Ihrem Hotel gibt es nur die Abfahrt am Vormittag. Wählen Sie „Vormittag“.", "it": "Dal tuo hotel c’è solo la partenza di metà mattina. Scegli \"Metà mattina\".", "pl": "Z Twojego hotelu jest tylko wyjazd przedpołudniowy. Wybierz „Przedpołudnie”."}, "When are you going?": {"fr": "Vous y allez quand ?", "pt": "Quando você vai?", "de": "Wann geht es los?", "it": "Quando ci vai?", "pl": "Kiedy jedziesz?"}, "Other date": {"fr": "Autre date", "pt": "Outra data", "de": "Anderes Datum", "it": "Altra data", "pl": "Inny termin"}, "The 11:30 AM boat runs only on Monday, Wednesday and Friday. For that day, choose the 2:30 PM boat.": {"fr": "Le bateau de 11 h 30 part seulement le lundi, le mercredi et le vendredi. Pour ce jour-là, choisissez le bateau de 14 h 30.", "pt": "O barco das 11h30 sai só segunda, quarta e sexta. Para esse dia, escolha o barco das 14h30.", "de": "Das Boot um 11:30 Uhr fährt nur montags, mittwochs und freitags. Wählen Sie für diesen Tag das Boot um 14:30 Uhr.", "it": "La barca delle 11:30 parte solo lunedì, mercoledì e venerdì. Per quel giorno scegli la barca delle 14:30.", "pl": "Łódź o 11:30 pływa tylko w poniedziałki, środy i piątki. Na ten dzień wybierz łódź o 14:30."}, "From Macao: price on WhatsApp": {"fr": "Depuis Macao : prix sur WhatsApp", "pt": "De Macao: preço pelo WhatsApp", "de": "Ab Macao: Preis per WhatsApp", "it": "Da Macao: prezzo su WhatsApp", "pl": "Z Macao: cena na WhatsApp"}, "Confirm my hotel on WhatsApp": {"fr": "Confirmer mon hôtel sur WhatsApp", "pt": "Confirmar meu hotel no WhatsApp", "de": "Mein Hotel per WhatsApp bestätigen", "it": "Conferma il mio hotel su WhatsApp", "pl": "Potwierdź hotel na WhatsApp"}, "From Macao hotels the rate is different because of the distance: we confirm it on WhatsApp. We open the chat with your booking already written.": {"fr": "Depuis les hôtels de Macao, le tarif est différent à cause de la distance : nous le confirmons sur WhatsApp. Nous ouvrons le chat avec votre réservation déjà écrite.", "pt": "Dos hotéis de Macao a tarifa é diferente por causa da distância: confirmamos pelo WhatsApp. Abrimos o chat com sua reserva já escrita.", "de": "Von Hotels in Macao ist der Preis wegen der Entfernung anders: Wir bestätigen ihn per WhatsApp. Wir öffnen den Chat mit Ihrer Buchung bereits ausgefüllt.", "it": "Dagli hotel di Macao la tariffa è diversa per la distanza: te la confermiamo su WhatsApp. Apriamo la chat con la tua prenotazione già scritta.", "pl": "Z hoteli w Macao cena jest inna ze względu na odległość: potwierdzimy ją na WhatsApp. Otwieramy czat z gotową rezerwacją."}, "We could not find that hotel on our pickup route, and the price depends on the area. Confirm your hotel (or your Google Maps location) on WhatsApp and we will give you the exact total. We open the chat with your booking already written.": {"fr": "Nous ne trouvons pas cet hôtel sur notre itinéraire de prise en charge, et le prix dépend de la zone. Confirmez votre hôtel (ou votre position Google Maps) sur WhatsApp et nous vous donnons le total exact. Nous ouvrons le chat avec votre réservation déjà écrite.", "pt": "Não encontramos esse hotel na nossa rota de busca, e o preço depende da zona. Confirme seu hotel (ou sua localização do Google Maps) no WhatsApp e damos o total exato. Abrimos o chat com sua reserva já escrita.", "de": "Wir finden dieses Hotel nicht auf unserer Abholroute, und der Preis hängt von der Zone ab. Bestätigen Sie Ihr Hotel (oder Ihren Google-Maps-Standort) per WhatsApp, dann nennen wir Ihnen den genauen Gesamtpreis. Wir öffnen den Chat mit Ihrer Buchung bereits ausgefüllt.", "it": "Non troviamo questo hotel sul nostro percorso di prelievo e il prezzo dipende dalla zona. Conferma il tuo hotel (o la tua posizione di Google Maps) su WhatsApp e ti diamo il totale esatto. Apriamo la chat con la tua prenotazione già scritta.", "pl": "Nie znaleźliśmy tego hotelu na naszej trasie odbioru, a cena zależy od strefy. Potwierdź hotel (lub lokalizację Google Maps) na WhatsApp, a podamy dokładną cenę. Otwieramy czat z gotową rezerwacją."}, "Min. 2 people from your hotel · Book on WhatsApp": {"fr": "Min. 2 personnes depuis votre hôtel · Réserver sur WhatsApp", "pt": "Mín. 2 pessoas do seu hotel · Reservar pelo WhatsApp", "de": "Min. 2 Personen ab Ihrem Hotel · Über WhatsApp buchen", "it": "Min. 2 persone dal tuo hotel · Prenota su WhatsApp", "pl": "Min. 2 osoby z Twojego hotelu · Zarezerwuj przez WhatsApp"}, "Cap Cana hotels: $85 per adult / $42.50 per child, direct pickup at your hotel, minimum 4 people.": {"fr": "Hôtels de Cap Cana : 85 $ par adulte / 42,50 $ par enfant, prise en charge directe à votre hôtel, minimum 4 personnes.", "pt": "Hotéis de Cap Cana: US$ 85 por adulto / US$ 42,50 por criança, busca direto no seu hotel, mínimo 4 pessoas.", "de": "Hotels in Cap Cana: $85 pro Erwachsenem / $42.50 pro Kind, Abholung direkt an Ihrem Hotel, mindestens 4 Personen.", "it": "Hotel di Cap Cana: $85 per adulto / $42.50 per bambino, prelievo diretto al tuo hotel, minimo 4 persone.", "pl": "Hotele w Cap Cana: $85 za dorosłego / $42.50 za dziecko, odbiór bezpośrednio z Twojego hotelu, minimum 4 osoby."}, "Macao and Uvero Alto hotels: $85 per adult / $42.50 per child, direct pickup at your hotel, from 2 people.": {"fr": "Hôtels de Macao et d’Uvero Alto : 85 $ par adulte / 42,50 $ par enfant, prise en charge directe à votre hôtel, à partir de 2 personnes.", "pt": "Hotéis de Macao e Uvero Alto: US$ 85 por adulto / US$ 42,50 por criança, busca direto no seu hotel, a partir de 2 pessoas.", "de": "Hotels in Macao und Uvero Alto: $85 pro Erwachsenem / $42.50 pro Kind, Abholung direkt an Ihrem Hotel, ab 2 Personen.", "it": "Hotel di Macao e Uvero Alto: $85 per adulto / $42.50 per bambino, prelievo diretto al tuo hotel, da 2 persone.", "pl": "Hotele w Macao i Uvero Alto: $85 za dorosłego / $42.50 za dziecko, odbiór bezpośrednio z Twojego hotelu, od 2 osób."}, "From Cap Cana hotels this tour runs with 4 people or more. Message us on WhatsApp and we will help you.": {"fr": "Depuis les hôtels de Cap Cana, cette excursion part à partir de 4 personnes. Écrivez-nous sur WhatsApp et nous vous aidons.", "pt": "Dos hotéis de Cap Cana este passeio sai a partir de 4 pessoas. Fale conosco no WhatsApp e ajudamos você.", "de": "Ab Hotels in Cap Cana findet dieser Ausflug ab 4 Personen statt. Schreiben Sie uns auf WhatsApp, wir helfen Ihnen.", "it": "Dagli hotel di Cap Cana questa escursione parte con almeno 4 persone. Scrivici su WhatsApp e ti aiutiamo.", "pl": "Z hoteli w Cap Cana ta wycieczka odbywa się od 4 osób. Napisz do nas na WhatsAppie, pomożemy."}, "From Uvero Alto hotels this tour runs with 2 people or more. Message us on WhatsApp and we will help you.": {"fr": "Depuis les hôtels d’Uvero Alto, cette excursion part à partir de 2 personnes. Écrivez-nous sur WhatsApp et nous vous aidons.", "pt": "Dos hotéis de Uvero Alto este passeio sai a partir de 2 pessoas. Fale conosco no WhatsApp e ajudamos você.", "de": "Ab Hotels in Uvero Alto findet dieser Ausflug ab 2 Personen statt. Schreiben Sie uns auf WhatsApp, wir helfen Ihnen.", "it": "Dagli hotel di Uvero Alto questa escursione parte con almeno 2 persone. Scrivici su WhatsApp e ti aiutiamo.", "pl": "Z hoteli w Uvero Alto ta wycieczka odbywa się od 2 osób. Napisz do nas na WhatsAppie, pomożemy."}, " From Cap Cana hotels: $85 per adult, $42.50 children 5–8, minimum 4 people.": {"fr": " Depuis les hôtels de Cap Cana : 85 $ par adulte, 42,50 $ enfants de 5 à 8 ans, minimum 4 personnes.", "pt": " Dos hotéis de Cap Cana: US$ 85 por adulto, US$ 42,50 crianças de 5 a 8 anos, mínimo 4 pessoas.", "de": " Ab Hotels in Cap Cana: $85 pro Erwachsenem, $42.50 Kinder 5–8 Jahre, mindestens 4 Personen.", "it": " Dagli hotel di Cap Cana: $85 per adulto, $42.50 bambini 5–8 anni, minimo 4 persone.", "pl": " Z hoteli w Cap Cana: $85 za dorosłego, $42.50 dzieci 5–8 lat, minimum 4 osoby."}, " From Macao and Uvero Alto hotels: $85 per adult, $42.50 children 5–8, from 2 people.": {"fr": " Depuis les hôtels de Macao et d’Uvero Alto : 85 $ par adulte, 42,50 $ enfants de 5 à 8 ans, à partir de 2 personnes.", "pt": " Dos hotéis de Macao e Uvero Alto: US$ 85 por adulto, US$ 42,50 crianças de 5 a 8 anos, a partir de 2 pessoas.", "de": " Ab Hotels in Macao und Uvero Alto: $85 pro Erwachsenem, $42.50 Kinder 5–8 Jahre, ab 2 Personen.", "it": " Dagli hotel di Macao e Uvero Alto: $85 per adulto, $42.50 bambini 5–8 anni, da 2 persone.", "pl": " Z hoteli w Macao i Uvero Alto: $85 za dorosłego, $42.50 dzieci 5–8 lat, od 2 osób."}, " · $85 per adult, from 2 people": {"fr": " · 85 $ par adulte, dès 2 personnes", "pt": " · US$ 85 por adulto, a partir de 2 pessoas", "de": " · $85 pro Erwachsenem, ab 2 Personen", "it": " · $85 per adulto, da 2 persone", "pl": " · $85 za dorosłego, od 2 osób"}, "Cap Cana and Macao: VIP on WhatsApp": {"fr": "Cap Cana et Macao : VIP sur WhatsApp", "pt": "Cap Cana e Macao: VIP pelo WhatsApp", "de": "Cap Cana und Macao: VIP per WhatsApp", "it": "Cap Cana e Macao: VIP su WhatsApp", "pl": "Cap Cana i Macao: VIP przez WhatsApp"}, "From Cap Cana and Macao hotels the Saona VIP is booked on WhatsApp. We open the chat with your booking already written.": {"fr": "Depuis les hôtels de Cap Cana et Macao, la Saona VIP se réserve sur WhatsApp. Nous ouvrons le chat avec votre réservation déjà écrite.", "pt": "Dos hotéis de Cap Cana e Macao a Saona VIP é reservada pelo WhatsApp. Abrimos o chat com a sua reserva já escrita.", "de": "Ab Hotels in Cap Cana und Macao wird die Saona VIP per WhatsApp gebucht. Wir öffnen den Chat mit Ihrer Buchung bereits ausgefüllt.", "it": "Dagli hotel di Cap Cana e Macao la Saona VIP si prenota su WhatsApp. Apriamo la chat con la tua prenotazione già scritta.", "pl": "Z hoteli w Cap Cana i Macao Saona VIP rezerwuje się przez WhatsApp. Otwieramy czat z już wpisaną rezerwacją."}, " From Cap Cana and Macao the VIP is booked on WhatsApp.": {"fr": " Depuis Cap Cana et Macao, la VIP se réserve sur WhatsApp.", "pt": " De Cap Cana e Macao a VIP é reservada pelo WhatsApp.", "de": " Ab Cap Cana und Macao wird die VIP per WhatsApp gebucht.", "it": " Da Cap Cana e Macao la VIP si prenota su WhatsApp.", "pl": " Z Cap Cana i Macao VIP rezerwuje się przez WhatsApp."}, "Uvero Alto hotels: Saona VIP $135 per adult / $75 per child from 2 people (transport from your area included). Direct pickup at your hotel.": {"fr": "Hôtels d’Uvero Alto : Saona VIP 135 $ par adulte / 75 $ par enfant dès 2 personnes (transport depuis votre zone inclus). Prise en charge directe à votre hôtel.", "pt": "Hotéis de Uvero Alto: Saona VIP US$ 135 por adulto / US$ 75 por criança a partir de 2 pessoas (transporte da sua zona incluído). Busca direta no seu hotel.", "de": "Hotels in Uvero Alto: Saona VIP 135 $ pro Erwachsenem / 75 $ pro Kind ab 2 Personen (Transport aus Ihrer Zone inklusive). Direkte Abholung an Ihrem Hotel.", "it": "Hotel di Uvero Alto: Saona VIP $135 per adulto / $75 per bambino da 2 persone (trasporto dalla tua zona incluso). Prelievo diretto in hotel.", "pl": "Hotele w Uvero Alto: Saona VIP 135 $ za osobę dorosłą / 75 $ za dziecko od 2 osób (transport z Twojej strefy w cenie). Odbiór bezpośrednio z hotelu."}, "Uvero Alto hotels: Saona $90 per adult / $52.50 per child for 2 or 3 people (transport from your area included); 4 or more: $85 / $42.50. Direct pickup at your hotel.": {"fr": "Hôtels d’Uvero Alto : Saona 90 $ par adulte / 52,50 $ par enfant pour 2 ou 3 personnes (transport depuis votre zone inclus) ; 4 ou plus : 85 $ / 42,50 $. Prise en charge directe à votre hôtel.", "pt": "Hotéis de Uvero Alto: Saona US$ 90 por adulto / US$ 52,50 por criança para 2 ou 3 pessoas (transporte da sua zona incluído); 4 ou mais: US$ 85 / US$ 42,50. Busca direta no seu hotel.", "de": "Hotels in Uvero Alto: Saona 90 $ pro Erwachsenem / 52,50 $ pro Kind für 2 oder 3 Personen (Transport aus Ihrer Zone inklusive); ab 4: 85 $ / 42,50 $. Direkte Abholung an Ihrem Hotel.", "it": "Hotel di Uvero Alto: Saona $90 per adulto / $52.50 per bambino per 2 o 3 persone (trasporto dalla tua zona incluso); 4 o più: $85 / $42.50. Prelievo diretto in hotel.", "pl": "Hotele w Uvero Alto: Saona 90 $ za osobę dorosłą / 52,50 $ za dziecko dla 2 lub 3 osób (transport z Twojej strefy w cenie); 4 lub więcej: 85 $ / 42,50 $. Odbiór bezpośrednio z hotelu."}, " From Uvero Alto hotels the VIP is $135 per adult, $75 children 5–8, from 2 people (transport from your area included).": {"fr": " Depuis les hôtels d’Uvero Alto, la VIP coûte 135 $ par adulte, 75 $ enfants 5–8 ans dès 2 personnes (transport inclus).", "pt": " Dos hotéis de Uvero Alto a VIP custa US$ 135 por adulto, US$ 75 crianças de 5–8 anos a partir de 2 pessoas (transporte incluído).", "de": " Ab Hotels in Uvero Alto kostet die VIP 135 $ pro Erwachsenem, 75 $ Kinder 5–8 ab 2 Personen (Transport inklusive).", "it": " Dagli hotel di Uvero Alto la VIP costa $135 per adulto, $75 bambini 5–8 anni da 2 persone (trasporto incluso).", "pl": " Z hoteli w Uvero Alto VIP kosztuje 135 $ za osobę dorosłą, 75 $ dzieci 5–8 lat od 2 osób (transport w cenie)."}, " From Uvero Alto hotels: $90 per adult, $52.50 children 5–8 for 2 or 3 people (transport from your area included); 4 or more: $85 / $42.50.": {"fr": " Depuis les hôtels d’Uvero Alto : 90 $ par adulte, 52,50 $ enfants 5–8 ans pour 2 ou 3 personnes (transport inclus) ; 4 ou plus : 85 $ / 42,50 $.", "pt": " Dos hotéis de Uvero Alto: US$ 90 por adulto, US$ 52,50 crianças de 5–8 anos para 2 ou 3 pessoas (transporte incluído); 4 ou mais: US$ 85 / US$ 42,50.", "de": " Ab Hotels in Uvero Alto: 90 $ pro Erwachsenem, 52,50 $ Kinder 5–8 für 2 oder 3 Personen (Transport inklusive); ab 4: 85 $ / 42,50 $.", "it": " Dagli hotel di Uvero Alto: $90 per adulto, $52.50 bambini 5–8 anni per 2 o 3 persone (trasporto incluso); 4 o più: $85 / $42.50.", "pl": " Z hoteli w Uvero Alto: 90 $ za osobę dorosłą, 52,50 $ dzieci 5–8 lat dla 2 lub 3 osób (transport w cenie); 4 lub więcej: 85 $ / 42,50 $."}, " · $90 per adult (4+ people: $85)": {"fr": " · 90 $ par adulte (4+ personnes : 85 $)", "pt": " · US$ 90 por adulto (4+ pessoas: US$ 85)", "de": " · 90 $ pro Erwachsenem (ab 4 Personen: 85 $)", "it": " · $90 per adulto (4+ persone: $85)", "pl": " · 90 $ za osobę dorosłą (4+ osób: 85 $)"}, " From Uvero Alto, Cap Cana and Macao hotels: $75 per person (transport from your area included).": {"fr": " Depuis les hôtels d’Uvero Alto, Cap Cana et Macao : $75 par personne (transport depuis votre zone inclus).", "pt": " Dos hotéis de Uvero Alto, Cap Cana e Macao: $75 por pessoa (transporte desde a sua zona incluído).", "de": " Ab Hotels in Uvero Alto, Cap Cana und Macao: $75 pro Person (Transport aus Ihrer Zone inklusive).", "it": " Dagli hotel di Uvero Alto, Cap Cana e Macao: $75 a persona (trasporto dalla tua zona incluso).", "pl": " Z hoteli w Uvero Alto, Cap Cana i Macao: $75 za osobę (transport z Twojej strefy w cenie)."}, " From Uvero Alto, Cap Cana and Macao hotels: $75 per adult, $37.50 children (transport from your area included).": {"fr": " Depuis les hôtels d’Uvero Alto, Cap Cana et Macao : $75 par adulte, $37.50 par enfant (transport depuis votre zone inclus).", "pt": " Dos hotéis de Uvero Alto, Cap Cana e Macao: $75 por adulto, $37.50 por criança (transporte desde a sua zona incluído).", "de": " Ab Hotels in Uvero Alto, Cap Cana und Macao: $75 pro Erwachsenem, $37.50 pro Kind (Transport aus Ihrer Zone inklusive).", "it": " Dagli hotel di Uvero Alto, Cap Cana e Macao: $75 per adulto, $37.50 per bambino (trasporto dalla tua zona incluso).", "pl": " Z hoteli w Uvero Alto, Cap Cana i Macao: $75 za osobę dorosłą, $37.50 za dziecko (transport z Twojej strefy w cenie)."}, "Macao hotels: Saona $75 per adult / $37.50 per child + $60 transport per booking ($30 each way) for 1 to 3 people; 4 or more: $85 / $42.50 with no transport charge. Direct pickup at your hotel.": {"fr": "Hôtels de Macao : Saona $75 par adulte / $37.50 par enfant + $60 de transport par réservation ($30 aller, $30 retour) pour 1 à 3 personnes ; 4 ou plus : $85 / $42.50 sans frais de transport. Prise en charge directe à votre hôtel.", "pt": "Hotéis de Macao: Saona $75 por adulto / $37.50 por criança + $60 de transporte por reserva ($30 ida e $30 volta) para 1 a 3 pessoas; 4 ou mais: $85 / $42.50 sem custo de transporte. Busca direta no seu hotel.", "de": "Hotels in Macao: Saona $75 pro Erwachsenem / $37.50 pro Kind + $60 Transport pro Buchung ($30 hin, $30 zurück) für 1 bis 3 Personen; ab 4: $85 / $42.50 ohne Transportkosten. Abholung direkt an Ihrem Hotel.", "it": "Hotel di Macao: Saona $75 per adulto / $37.50 per bambino + $60 di trasporto per prenotazione ($30 andata e $30 ritorno) per 1–3 persone; 4 o più: $85 / $42.50 senza costo di trasporto. Prelievo diretto al tuo hotel.", "pl": "Hotele w Macao: Saona $75 za dorosłego / $37.50 za dziecko + $60 za transport na rezerwację ($30 w jedną stronę) dla 1–3 osób; 4 lub więcej: $85 / $42.50 bez opłaty za transport. Odbiór bezpośrednio z hotelu."}, " From Macao hotels: $75 per adult, $37.50 children 5–8 + $60 transport per booking ($30 each way) for 1 to 3 people; 4 or more: $85 / $42.50.": {"fr": " Depuis les hôtels de Macao : $75 par adulte, $37.50 enfants 5–8 + $60 de transport par réservation ($30 aller, $30 retour) pour 1 à 3 personnes ; 4 ou plus : $85 / $42.50.", "pt": " Dos hotéis de Macao: $75 por adulto, $37.50 crianças 5–8 + $60 de transporte por reserva ($30 ida e $30 volta) para 1 a 3 pessoas; 4 ou mais: $85 / $42.50.", "de": " Ab Hotels in Macao: $75 pro Erwachsenem, $37.50 Kinder 5–8 + $60 Transport pro Buchung ($30 hin, $30 zurück) für 1 bis 3 Personen; ab 4: $85 / $42.50.", "it": " Dagli hotel di Macao: $75 per adulto, $37.50 bambini 5–8 + $60 di trasporto per prenotazione ($30 andata e $30 ritorno) per 1–3 persone; 4 o più: $85 / $42.50.", "pl": " Z hoteli w Macao: $75 za dorosłego, $37.50 dzieci 5–8 + $60 za transport na rezerwację ($30 w jedną stronę) dla 1–3 osób; 4 lub więcej: $85 / $42.50."}, " · $75 + $60 transport (4+ people: $85)": {"fr": " · $75 + $60 de transport (4+ personnes : $85)", "pt": " · $75 + $60 de transporte (4+ pessoas: $85)", "de": " · $75 + $60 Transport (ab 4 Personen: $85)", "it": " · $75 + $60 di trasporto (4+ persone: $85)", "pl": " · $75 + $60 za transport (4+ osoby: $85)"}, " + $60 transport": {"fr": " + $60 de transport", "pt": " + $60 de transporte", "de": " + $60 Transport", "it": " + $60 di trasporto", "pl": " + $60 za transport"}, "I booked {t} for {d}. If you are coming, book your spot here for the same date": {"fr": "J'ai réservé {t} pour le {d}. Si tu viens, réserve ta place ici pour la même date", "pt": "Reservei {t} para {d}. Se você vem, reserve seu lugar aqui para a mesma data", "de": "Ich habe {t} für {d} gebucht. Wenn du mitkommst, buche deinen Platz hier für dasselbe Datum", "it": "Ho prenotato {t} per {d}. Se vieni, prenota qui il tuo posto per la stessa data", "pl": "Rezerwacja: {t}, {d}. Jeśli jedziesz, zarezerwuj tutaj swoje miejsce na ten sam dzień"}, "the tour": {"fr": "l'excursion", "pt": "o passeio", "de": "die Tour", "it": "l'escursione", "pl": "wycieczka"}, " and the same hotel": {"fr": " et le même hôtel", "pt": " e o mesmo hotel", "de": " und dasselbe Hotel", "it": " e lo stesso hotel", "pl": " i ten sam hotel"}, "Is anyone else coming with you?": {"fr": "D'autres personnes viennent avec vous ?", "pt": "Mais alguém vai com você?", "de": "Kommt noch jemand mit?", "it": "Viene qualcun altro con te?", "pl": "Czy ktoś jeszcze jedzie z Tobą?"}, "Send them this link: the tour, the date and your hotel are already filled in.": {"fr": "Envoyez-leur ce lien : l'excursion, la date et votre hôtel sont déjà remplis.", "pt": "Envie este link: o passeio, a data e o seu hotel já estão preenchidos.", "de": "Senden Sie diesen Link: Tour, Datum und Ihr Hotel sind schon eingetragen.", "it": "Manda questo link: escursione, data e hotel sono già inseriti.", "pl": "Wyślij ten link: wycieczka, data i Twój hotel są już wpisane."}, "Send them this link: the tour and the date are already filled in.": {"fr": "Envoyez-leur ce lien : l'excursion et la date sont déjà remplies.", "pt": "Envie este link: o passeio e a data já estão preenchidos.", "de": "Senden Sie diesen Link: Tour und Datum sind schon eingetragen.", "it": "Manda questo link: escursione e data sono già inserite.", "pl": "Wyślij ten link: wycieczka i data są już wpisane."}, " Everyone pays for their own spot.": {"fr": " Chacun paie sa place.", "pt": " Cada um paga o seu lugar.", "de": " Jeder zahlt seinen eigenen Platz.", "it": " Ognuno paga il proprio posto.", "pl": " Każdy płaci za swoje miejsce."}, "Send the link": {"fr": "Envoyer le lien", "pt": "Enviar o link", "de": "Link senden", "it": "Manda il link", "pl": "Wyślij link"}, "Copy link": {"fr": "Copier le lien", "pt": "Copiar link", "de": "Link kopieren", "it": "Copia il link", "pl": "Kopiuj link"}, "Copied": {"fr": "Copié", "pt": "Copiado", "de": "Kopiert", "it": "Copiato", "pl": "Skopiowano"}};
  function lg(x) { x = (x || '').slice(0, 2).toLowerCase(); return /^(es|fr|pt|de|it|pl)$/.test(x) ? x : 'en'; }
  var PL = lg(document.documentElement.lang);
  function X(l, es, en) { l = lg(l); if (l === 'es') return es; if (l === 'en') return en; var d = XT[en]; return d && d[l] ? d[l] : en; }

  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  function money(n) { return '$' + (n % 1 ? n.toFixed(2) : String(n)).replace(/\B(?=(\d{3})+(?!\d))/g, ','); }
  // Earliest bookable day, in Punta Cana time (UTC-4, no DST): tomorrow, or the day after once it's past CUTOFF_H.
  // The operator needs the booking the evening before, so late-night bookings for the next morning are blocked.
  var CUTOFF_H = 22;
  // Isla Saona clásica (Carlos 10-dic-2026): SIEMPRE hay cupo y se reserva hasta las 4:00 AM RD del mismo día del tour
  // (sale en la lista de la mañana al proveedor). Sin corte de las 10 PM. La VIP y el privado siguen con el corte normal.
  var SAONA_H = 4;
  function isSaona(t) { t = String(t || ''); return /saona/i.test(t) && !/vip|priva/i.test(t); }
  // Proveedor de Saona 12-dic-2026: la Saona no sale el 25 de diciembre ni el 1 de enero.
  function nextSale(t, d) { for (var i = 0; i < 5 && noSale(t, d); i++) d = new Date(d.getFullYear(), d.getMonth(), d.getDate() + 1); return d; }
  function saonaOff(d) { return (d.getMonth() === 11 && d.getDate() === 25) || (d.getMonth() === 0 && d.getDate() === 1); }
  // Días en que un tour no sale: Saona clásica y caballo 25-dic y 1-ene (Carlos 23-dic); Party Boat 1-ene.
  // 24-dic: Catalina, Santo Domingo y Saona VIP, tampoco salen esos dos días (confirmado 24-dic; el texto lo pone tools/festivos_catalina_sd_vip_24dic.py).
  // Buggy y ATV: tampoco esos dos días (Carlos 24-dic, tarjeta).
  // 31-dic, Carlos: cerradas las ventas nuevas de snorkel y Party Boat para el 1-ene-2027 (reemplaza el "sí salen" del 25-dic). Samaná tampoco sale.
  // t = data-tour + data-slug o el href de la página. Los demás tours no se bloquean. Prueba: tools/check_festivos_manana_23dic.js
  // 29-dic (dueño): los caballos tampoco salen el 31-dic-2026; se ofrecen el 30-dic y desde el 2-ene. Prueba: tools/check_caballo_31dic.js
  function noSale(t, d) { t = String(t || ''); return (/horse|caballo/i.test(t) && d.getFullYear() === 2026 && d.getMonth() === 11 && d.getDate() === 31) || saonaOff(d) && (isSaona(t) || /horse|caballo|buggy|\batv\b|quad|saman[aá]/i.test(t) || /snorkel|schnorchel/i.test(t) || (/party/i.test(t) && d.getFullYear() === 2027 && d.getMonth() === 0) || /catalina|santo.?domingo|saona.*vip|vip.*saona/i.test(t)); }
  function tourOf(el) { var x = el && el.closest ? el.closest('[data-tour]') : null; if (!x) x = document.querySelector('form.bk[data-tour]'); /* tarjeta rápida .qk del móvil: sin data-tour propio → el tour de la página */ return x ? (x.getAttribute('data-tour') || '') + ' ' + (x.getAttribute('data-slug') || '') : ''; }
  function firstDay(t) { var rd = new Date(Date.now() - 4 * 3600 * 1000), h = rd.getUTCHours();
    return new Date(rd.getUTCFullYear(), rd.getUTCMonth(), rd.getUTCDate() + (isSaona(t) ? (h < SAONA_H ? 0 : 1) : (h >= CUTOFF_H ? 2 : 1))); }
  function lateCut(t) { return !isSaona(t) && new Date(Date.now() - 4 * 3600 * 1000).getUTCHours() >= CUTOFF_H; }
  // "Hoy" / "Mañana" / "Pasado mañana" según la distancia real a hoy (hora RD)
  function relName(L, d) { var rd = new Date(Date.now() - 4 * 3600 * 1000), k = Math.round((d - new Date(rd.getUTCFullYear(), rd.getUTCMonth(), rd.getUTCDate())) / 864e5);
    return k === 0 ? X(L, 'Hoy', 'Today') : k === 1 ? X(L, 'Mañana', 'Tomorrow') : k === 2 ? X(L, 'Pasado mañana', 'Day after') : ''; }
  function tomorrow(t) { var d = firstDay(t); var m = d.getMonth() + 1, day = d.getDate();
    return d.getFullYear() + '-' + (m < 10 ? '0' : '') + m + '-' + (day < 10 ? '0' : '') + day; }
  function waLink(text) { return 'https://wa.me/' + WA + '?text=' + encodeURIComponent(text); }
  // 10-dic: en el paso 2 el botón pagar va dentro de .pay-row junto al botón WhatsApp; lo que antes se ponía junto al botón se pone junto a la fila
  function payAnc(b) { return (b && b.parentNode && b.parentNode.classList && b.parentNode.classList.contains('pay-row')) ? b.parentNode : b; }
  // Google Ads secondary counters (observation only, not used for bidding)
  // Origen de la visita (primer toque, 30 días): anuncio, ChatGPT, Google, Instagram o directo.
  var SRC = (function () {
    var cur = '';
    try {
      var u = new URLSearchParams(window.location.search.replace(/&amp;/g, '&')), r = document.referrer, h = ''; // 29-dic: ChatGPT a veces copia el enlace con &amp;utm_source
      try { h = r ? new URL(r).hostname.replace(/^www\./, '') : ''; } catch (e) {}
      if (u.get('gclid') || u.get('gbraid') || u.get('wbraid') || u.get('gad_source')) cur = 'google-ads' + (u.get('gad_campaignid') ? ' ' + u.get('gad_campaignid') : '');
      else if (u.get('fbclid')) cur = 'meta';
      else if (u.get('utm_source')) cur = u.get('utm_source') + (u.get('utm_medium') ? '/' + u.get('utm_medium') : '') + (u.get('utm_campaign') ? '/' + u.get('utm_campaign') : '');
      else if (h && h.indexOf('excursionspuntacana.net') < 0 && h.indexOf('stripe.com') < 0) cur = 'ref ' + h;
      if (cur) cur += ' > ' + window.location.pathname;
      var old = null; try { old = JSON.parse(localStorage.getItem('epc_src') || 'null'); } catch (e) {}
      var fresh = old && (Date.now() - old.t) < 30 * 864e5;
      if (cur && !fresh) { old = { s: cur, t: Date.now() }; fresh = true; }
      if (!fresh) { old = { s: 'directo > ' + window.location.pathname, t: Date.now() }; }
      localStorage.setItem('epc_src', JSON.stringify(old));
      // ID del clic de Google (último clic, 90 días) para importar a Google Ads las ventas cerradas por WhatsApp.
      var gid = u.get('gclid') || u.get('gbraid') || u.get('wbraid') || '', gk = u.get('gclid') ? 'gclid' : u.get('gbraid') ? 'gbraid' : u.get('wbraid') ? 'wbraid' : '', gc = null;
      if (gid && /^[\w-]{10,200}$/.test(gid)) { gc = { k: gk, g: gid, t: Date.now() }; localStorage.setItem('epc_gclid', JSON.stringify(gc)); }
      else { try { gc = JSON.parse(localStorage.getItem('epc_gclid') || 'null'); } catch (e) {} if (gc && (Date.now() - gc.t) > 90 * 864e5) gc = null; }
      var gs = gc && gc.g ? ' | ' + gc.k + ':' + gc.g : '';
      return (old.s + (cur && cur !== old.s ? ' | ultimo: ' + cur : '')).slice(0, 200) + gs;
    } catch (e) { return (cur || 'directo').slice(0, 200); }
  })();
  // Referidor (4-dic, Michael de Airbnb): link excursionspuntacana.net/?r=MICHAEL. El código se guarda 30 días en el navegador
  // (gana el primero) y viaja en "fuente" → Stripe metadata y Sheet col W como "socio:MICHAEL". Adultos y niños ya van en columnas aparte.
  var SOCIO = (function () {
    try {
      var q = (new URLSearchParams(window.location.search).get('r') || '').toUpperCase().replace(/[^A-Z0-9]/g, ''), o = null;
      try { o = JSON.parse(localStorage.getItem('epc_socio') || 'null'); } catch (e) {}
      if (o && (!o.c || (Date.now() - o.t) > 30 * 864e5)) o = null;
      if (!o && /^[A-Z]{3,12}[0-9]{0,2}$/.test(q)) { o = { c: q, t: Date.now() }; localStorage.setItem('epc_socio', JSON.stringify(o)); }
      return o ? o.c : '';
    } catch (e) { return ''; }
  })();
  if (SOCIO) SRC = ('socio:' + SOCIO + ' | ' + SRC).slice(0, 240);
  window.EPC_SOCIO = SOCIO; // sofia.js (chat de la web) lo manda a Sofía
  // Oferta del vuelo Zúrich–Punta Cana (Carlos 6-dic): QR → flight.html?r=ZURICH. Con ese código guardado (30 días en este navegador)
  // la web muestra los precios con 10 % menos (no Delfines) y cobra por un webhook APARTE (Make 7322513, copia de 6697046 que aplica
  // el 10 % en el servidor y exige socio:ZURICH). El checkout normal 6697046 no se toca. Sofía aplica el mismo 10 % (sofia-bot).
  var OFERTAS = { ZURICH: 10 }, OFERTA = OFERTAS[SOCIO] || 0, OF = OFERTA ? (100 - OFERTA) / 100 : 1;
  if (OFERTA) HOOK = 'https://hook.us2.make.com/holm875lmc5gaulylkm54u7cgm82hl64';
  // Samaná (6-dic): cobro propio en Make 7323348 ($110/$55, no sale domingo; aplica solo la oferta del vuelo si la fuente lleva socio:ZURICH)
  var SAM_HOOK = 'https://hook.us2.make.com/aptkxmadgkm37mwu994k5pdldokdjabj';
  window.EPC_OFERTA = OFERTA;
  function ofSlug(sl) { return OFERTA && sl !== 'dolphin-explorer' && sl !== 'private-boat' && sl !== 'barco-privado'; }
  var ofR2 = function (x) { return Math.round(x * 100) / 100; };
  if (OFERTA) (function () {
    try {
      Array.prototype.forEach.call(document.querySelectorAll('form.bk[data-slug], .qk'), function (f) {
        var tg = f.dataset.target && document.getElementById(f.dataset.target), sl0 = f.dataset.slug || (tg && tg.dataset.slug) || '';
        if (!sl0 || !ofSlug(sl0)) return;
        if (f.dataset.opts) { try { var op = JSON.parse(f.dataset.opts); op.forEach(function (o) { if (o.p) o.p = ofR2(o.p * OF); }); f.dataset.opts = JSON.stringify(op); } catch (e) {} }
        if (f.dataset.adult) f.dataset.adult = String(ofR2(parseFloat(f.dataset.adult) * OF));
        if (f.dataset.child) f.dataset.child = String(ofR2(parseFloat(f.dataset.child) * OF));
        if (f.dataset.veh) { try { var v = JSON.parse(f.dataset.veh); v.forEach(function (t) { (t.v || []).forEach(function (o) { o.p = ofR2(o.p * OF); }); }); f.dataset.veh = JSON.stringify(v); } catch (e) {} }
      });
      var lgp = (document.documentElement.lang || 'en').slice(0, 2), sl = (document.querySelector('form.bk[data-slug]') || {}).dataset;
      var dl = sl && sl.slug === 'dolphin-explorer';
      var TX = {
        en: dl ? '✈️ Flight offer active · not valid for the dolphin tour (fixed price)' : '✈️ Your flight offer is active: 10% off your total when you book here (Saona $67.50 instead of $75)',
        de: dl ? '✈️ Flugangebot aktiv · gilt nicht für die Delfin-Tour (Festpreis)' : '✈️ Ihr Flugangebot ist aktiv: 10 % Rabatt auf Ihren Gesamtpreis bei Buchung hier (Saona $67.50 statt $75)',
        es: dl ? '✈️ Oferta del vuelo activa · no aplica a delfines (precio fijo)' : '✈️ Tu oferta del vuelo está activa: 10 % menos en tu total al reservar aquí (Saona $67.50 en vez de $75)',
        fr: dl ? '✈️ Offre du vol active · non valable pour les dauphins (prix fixe)' : '✈️ Votre offre du vol est active : −10 % sur votre total en réservant ici (Saona $67.50 au lieu de $75)',
        it: dl ? '✈️ Offerta del volo attiva · non valida per i delfini (prezzo fisso)' : '✈️ La tua offerta del volo è attiva: −10% sul totale prenotando qui (Saona $67.50 invece di $75)'
      };
      var b = document.createElement('div'); b.className = 'of-bar'; b.setAttribute('role', 'status');
      b.style.cssText = 'background:#0e7c86;color:#fff;font:600 14px/1.35 system-ui,sans-serif;text-align:center;padding:9px 14px;position:relative;z-index:50';
      b.textContent = TX[lgp] || TX.en;
      if (sl && sl.slug && sl.slug !== 'saona-island' && !dl) b.textContent = b.textContent.replace(/\s*\((Saona|Saona Island)[^)]*\)$/, '');
      var go = function () {
        var of = document.querySelector('.offer'), hdr = document.querySelector('.hdr');
        if (of) { b.style.borderRadius = '12px'; b.style.margin = '0 0 12px'; of.insertBefore(b, of.firstChild); }
        else {
          document.body.insertBefore(b, document.body.firstChild);
          if (hdr && getComputedStyle(hdr).position === 'absolute') hdr.style.top = b.offsetHeight + 'px';
        }
        // precio grande, barra fija y botón: $75 → $67.50 con el original tachado (solo en la página del tour con su precio)
        var f0 = document.querySelector('form.bk[data-slug]');
        if (f0 && ofSlug(f0.dataset.slug)) {
          var bp = parseFloat(f0.dataset.adult);
          try { if (f0.dataset.opts) bp = Math.min.apply(null, JSON.parse(f0.dataset.opts).map(function (o) { return o.p; })); else if (f0.dataset.veh) bp = Math.min.apply(null, [].concat.apply([], JSON.parse(f0.dataset.veh).map(function (t) { return (t.v || []).map(function (o) { return o.p; }); }))); } catch (e) {}
          var was = money(Math.round(bp / OF)), now = money(bp);
          var euM = function (x) { return (x % 1 ? x.toFixed(2).replace('.', ',') : String(x)) + ' $'; };
          Array.prototype.forEach.call(document.querySelectorAll('.offer-p b, .mbar-p b, .bk-price b'), function (el) {
            var tx = el.textContent.trim(), eu = /^\d+(?:[.,]\d+)?\s*\$$/.test(tx); // "65 $" (DE/FR/IT) o "$65"
            if (!(tx === was || (eu && parseFloat(tx.replace(',', '.')) === Math.round(bp / OF)))) return;
            el.textContent = eu ? euM(bp) : now; var st = document.createElement("s"); st.textContent = eu ? tx : was; st.style.cssText = 'font-size:.5em;opacity:.6;margin-left:.3em;font-weight:600'; el.appendChild(st);
          });
          Array.prototype.forEach.call(document.querySelectorAll('.qk-desk, .v2-save'), function (el) { if (el.children.length) return; var w2 = Math.round(bp / OF) + ' $'; if (el.textContent.indexOf(money(Math.round(bp / OF))) > -1) el.textContent = el.textContent.replace(money(Math.round(bp / OF)), now); else if (el.textContent.indexOf(w2) > -1) el.textContent = el.textContent.replace(w2, euM(bp)); });
          // ahorro frente al mostrador del hotel recalculado con el precio con descuento ("Save ~$45 vs ~$120" → ~$52.50)
          Array.prototype.forEach.call(document.querySelectorAll('.v2-save'), function (el) {
            if (el.children.length) return;
            var nums = (el.textContent.match(/\$\d+(?:\.\d+)?/g) || []).map(function (x) { return parseFloat(x.slice(1)); });
            if (nums.length < 2) return;
            var desk = Math.max.apply(null, nums), old = nums.filter(function (x) { return x !== desk; })[0];
            if (old == null) return;
            el.textContent = el.textContent.replace('$' + old, money(ofR2(desk - bp)).replace(/\.00$/, ''));
          });
          // precio de niños en el texto de la oferta ("Kids 5–8 $37.50" → $33.75)
          var cp = parseFloat(f0.dataset.child);
          if (cp > 0) {
            // niños ($37.50 → $33.75) y total familia de 4 ($225 → $202.50)
            var pairs = [[money(ofR2(cp / OF)), money(cp)], [money(ofR2(2 * bp / OF + 2 * cp / OF)), money(ofR2(2 * bp + 2 * cp))], ['$85 ', money(ofR2(85 * OF)) + ' '], ['$42.50 ', money(ofR2(42.5 * OF)) + ' ']].filter(function (q) { return q[0] !== was; });
            Array.prototype.forEach.call(document.querySelectorAll('.offer, .mbar, .qk-desk, .bk-top'), function (root) {
              var tw = document.createTreeWalker(root, NodeFilter.SHOW_TEXT), nd;
              while ((nd = tw.nextNode())) pairs.forEach(function (q) { if (nd.nodeValue.indexOf(q[0]) > -1) nd.nodeValue = nd.nodeValue.split(q[0]).join(q[1]); });
            });
          }
          // 6-dic: botones "Book … · $75", tabla de datos, resumen y FAQ también con el precio de la oferta (antes se quedaban en $75)
          (function () {
            var oldN = Math.round(bp / OF * 100) / 100, kidsO = cp > 0 ? ofR2(cp / OF) : 0;
            var esc = function (x) { return String(x).replace(/[.$]/g, '\\$&'); };
            var reps = [[new RegExp(esc(money(oldN)) + '(?![\\d.,])', 'g'), now], [new RegExp('(^|[^\\d.,$])' + esc(String(oldN).replace('.', ',')) + ' \\$', 'g'), '$1' + euM(bp)]];
            if (kidsO) reps.push([new RegExp(esc(money(kidsO)) + '(?![\\d.,])', 'g'), money(cp)]);
            if (/^(saona-island|catalina-island|santo-domingo)$/.test(f0.dataset.slug)) { reps.push([/\$85(?![\d.,])/g, money(ofR2(85 * OF))]); reps.push([/\$42\.50(?![\d.,])/g, money(ofR2(42.5 * OF))]); } // zona Cap Cana / Uvero Alto
            Array.prototype.forEach.call(document.querySelectorAll('.top-cta, .final-b, #facts, #faq, .glance'), function (root) {
              var tw = document.createTreeWalker(root, NodeFilter.SHOW_TEXT), nd;
              while ((nd = tw.nextNode())) reps.forEach(function (r) { var v = nd.nodeValue.replace(r[0], function (m0, g1) { return typeof g1 === 'string' && r[1].indexOf('$1') === 0 ? g1 + r[1].slice(2) : r[1]; }); if (v !== nd.nodeValue) nd.nodeValue = v; });
            });
          })();
        }
      };
      // Viajeros del vuelo: aún no tienen número de habitación. Que el formulario no les haga dudar.
      var hotelNote = function () {
        var NT = { en: 'No room number needed. Write your hotel as it appears in your booking; we confirm the exact pickup time by email.',
          de: 'Keine Zimmernummer nötig. Hotel wie in Ihrer Buchung eingeben; die genaue Abholzeit bestätigen wir per E-Mail.',
          fr: 'Pas besoin de numéro de chambre. Indiquez votre hôtel comme dans votre réservation ; nous confirmons l’heure de prise en charge par e-mail.',
          it: 'Non serve il numero di camera. Scrivi l’hotel come nella tua prenotazione; confermiamo l’orario di prelievo via email.',
          es: 'No hace falta número de habitación. Escribe tu hotel como aparece en tu reserva; te confirmamos la hora de recogida por correo.' };
        Array.prototype.forEach.call(document.querySelectorAll('form.bk input[name=hotel]'), function (h) {
          var f = h.closest('form'); if (!f || !ofSlug(f.dataset.slug) || h.parentNode.querySelector('.of-hn')) return;
          var n = document.createElement('small'); n.className = 'of-hn'; n.textContent = NT[lgp] || NT.en;
          n.style.cssText = 'display:block;margin-top:6px;color:#0e7c86;font-size:.82rem;line-height:1.35;font-weight:600';
          h.insertAdjacentElement('afterend', n);
        });
      };
      if (document.body) go(); else document.addEventListener('DOMContentLoaded', go);
      if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', hotelNote); else hotelNote();
    } catch (e) {}
  })();
  function ev(name) { try { if (typeof window.clarity === 'function') window.clarity('event', name); } catch (e) {} }
  // 24-dic: el onclick en línea de los enlaces a las reseñas de Google lo bloquea la CSP; el evento se manda desde aquí
  document.addEventListener('click', function (e) { var a = e.target.closest && e.target.closest('a[onclick*="rev_google"]'); if (a) ev('rev_google'); }, true);
  // Página de UN hotel (tours-from-X / excursiones-desde-X / saona-island-from-X): el visitante de ChatGPT ya dijo su hotel.
  // Lo guardamos para que el formulario del tour y el WhatsApp lo traigan escrito (29-nov: había que escribirlo otra vez).
  var HOTEL_PG = (function () {
    try {
      var c = document.querySelector('.art-crumb > span:last-child'), i = document.querySelector('.art .intro b, .intro.big b');
      var n = c ? c.textContent.trim() : '';
      if (!n || !i || i.textContent.trim() !== n || n.length > 60) return '';
      if (/hotels?|hoteles|hôtels|hotéis|Hotels|hotelach/i.test(n) && !/^(Hotel|Hôtel)\b/.test(n)) return '';
      try { sessionStorage.setItem('epc_hotel', n); } catch (e) {}
      return n;
    } catch (e) { return ''; }
  })();
  function savedHotel() {
    var h = '';
    try { h = new URLSearchParams(window.location.search).get('hotel') || sessionStorage.getItem('epc_hotel') || ''; } catch (e) {}
    h = String(h).replace(/[<>"]/g, '').trim();
    return h.length >= 3 && h.length <= 60 ? h : '';
  }
  function fbev(name) { try { if (typeof window.fbq === 'function') window.fbq('track', name); } catch (e) {} }
  function conv(label) { try { if (typeof window.gtag === 'function') window.gtag('event', 'conversion', { send_to: 'AW-18525941849/' + label }); } catch (e) {} }
  var CV_BOOK = 'JUcZCPfonaUdENng7YFF', CV_WA = 'Qk6_CPronaUdENng7YFF';
  document.addEventListener('click', function (e) {
    var l = e.target && e.target.closest ? e.target.closest('a[href*="wa.me/"]') : null;
    if (l) { waFix(l); waSocio(l); conv(CV_WA); ev('whatsapp_click'); waLog(l); waBack.t = Date.now(); waBack.href = l.href; }
  }, true);
  // Mensaje de WhatsApp siempre completo y listo para enviar: sin chat vacío ni frases a medio llenar
  // ("Mi hotel es ", "___"). Agrega tour, fecha y personas si el visitante ya los eligió en la página.
  var WA_END = { es: '¿Me envían el link de pago?', en: 'Can you send me the payment link?', fr: 'Pouvez-vous m’envoyer le lien de paiement ?', pt: 'Podem me enviar o link de pagamento?', de: 'Können Sie mir den Zahlungslink schicken?', it: 'Potete inviarmi il link di pagamento?', pl: 'Czy możecie wysłać mi link do płatności?' };
  var WA_GEN = { es: 'una excursión', en: 'a tour', fr: 'une excursion', pt: 'um passeio', de: 'einen Ausflug', it: 'un’escursione', pl: 'wycieczkę' };
  function waFix(a) {
    try {
      if (a.hasAttribute('data-wa-raw')) return; // texto prellenado a propósito (landing "mañana": "Mi hotel es "), no se reescribe
      var u = new URL(a.href), txt = (u.searchParams.get('text') || '').replace(/[\u200B\u200C\u200D\u2060\u2064]/g, '').trim(), L = lg(document.documentElement.lang), T = S[L] || S.en; // sin el código invisible del socio (waSocio lo vuelve a poner)
      if (HOTEL_PG && /(hotel is|hotel es|meu hotel é|mon hôtel est|mein hotel ist|il mio hotel è|mój hotel to)\s*:?$/i.test(txt)) txt = txt + ' ' + HOTEL_PG + '.';
      var bad = /(_{2,}|(hotel is|hotel es|hotel:|my date:|mi fecha:|meu hotel é|mon hôtel est|mein hotel ist|il mio hotel è|mój hotel to)\s*:?\s*\.?$)/i;
      if (txt && !bad.test(txt) && (/\?\s*$|\d/.test(txt) || /pregunta|question|dúvida|pergunta|Frage|domanda|pytanie/i.test(txt))) return;
      var f = (a.closest && a.closest('form.bk, .qk')) || document.querySelector('form.bk[data-tour-l], .qk[data-tour-l]');
      var g = function (n) { var x = f ? f.querySelector('[name=' + n + ']') : null; return x && x.value ? String(x.value) : ''; };
      var parts = txt.replace(/([.!?])\s+/g, '$1\n').split('\n').filter(function (p) { return p && !/_{2,}/.test(p) && !bad.test(p); });
      var out = parts.join(' ').replace(/\s*[.,:]\s*$/, '');
      if (!out) out = T.wa_msg.replace('{tour}', (f && f.dataset.tourL) || WA_GEN[L]);
      var d = g('date'), ad = parseInt(g('adults'), 10) || 0, ch = parseInt(g('children'), 10) || 0;
      if (d && out.indexOf(fmtDate(d, L)) < 0) out += T.wa_on.replace('{d}', fmtDate(d, L));
      if (d && ad && !/\d+\s*(adult|adulto|adulte|Erwachsen|dorosł)/i.test(out)) out += T.wa_for.replace('{a}', ad) + (ch ? T.wa_kids.replace('{c}', ch) + KR(f && f.querySelector('[name=children]')) : '');
      out = out.replace(/[.!]?$/, '. ') + WA_END[L];
      u.searchParams.set('text', out); a.href = u.toString();
    } catch (e) {}
  }
  // Cliente que llegó con el link de un socio y escribe por WhatsApp: el código viaja INVISIBLE (caracteres de ancho cero, Carlos 4-dic
  // 10:31: "no hay necesidad de que se vea un código"). Sofía lo lee con zwDecode. Si WhatsApp lo quitara, el clic queda registrado
  // en Sofía (/socios/clic) y el primer mensaje de un contacto nuevo en 20 min se atribuye a ese socio.
  var ZW = ['\u200B', '\u200C', '\u200D', '\u2060'], ZA = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789';
  function zw(c) { var o = '\u2064'; for (var k = 0; k < c.length; k++) { var n = ZA.indexOf(c[k]); if (n < 0) continue; o += ZW[(n >> 4) & 3] + ZW[(n >> 2) & 3] + ZW[n & 3]; } return o + '\u2064'; }
  function waSocio(a) {
    try {
      if (!SOCIO || a.href.indexOf('18299621705') < 0) return;
      try { fetch('https://sofia-bot-0s0d.onrender.com/socios/clic', { method: 'POST', headers: { 'Content-Type': 'text/plain' }, body: JSON.stringify({ s: SOCIO }), keepalive: true, credentials: 'omit' }); } catch (e) {}
      var u = new URL(a.href), txt = (u.searchParams.get('text') || '').replace(/[\u200B\u200C\u200D\u2060\u2064]/g, '').trim();
      // Oferta del vuelo: además del código invisible, una frase corta y natural que Sofía reconoce aunque WhatsApp quite los invisibles.
      if (OFERTA && !/z[uü]ri(ch|go)/i.test(txt)) { var lo = (document.documentElement.lang || 'en').slice(0, 2); txt += ' ' + ({ de: '(Angebot Flug aus Zürich)', fr: '(offre vol depuis Zurich)', it: '(offerta volo da Zurigo)', es: '(oferta vuelo desde Zúrich)' }[lo] || '(flight from Zurich offer)'); }
      u.searchParams.set('text', txt + zw(SOCIO)); a.href = u.toString();
    } catch (e) {}
  }
  // Si vuelve a la página después de tocar WhatsApp, le ofrecemos reservar aquí mismo (como Brandi: pagó sola en 75 s).
  // Si vuelve a la página después de tocar WhatsApp: muchos abren WhatsApp y no tocan Enviar (17-nov: 3 de 10; 22-nov Dreams Royal Beach).
  // Le recordamos que el mensaje ya está escrito y le damos el mismo enlace otra vez; donde hay formulario, también Reservar aquí.
  // Sofía no escribe primero (regla de Meta): el cliente es quien envía. En todas las páginas, no solo las que tienen formulario.
  var waBack = { t: 0, shown: false, href: '' };
  document.addEventListener('visibilitychange', function () {
    try {
      if (document.visibilityState !== 'visible' || waBack.shown || !waBack.t || Date.now() - waBack.t > 15 * 60e3 || Date.now() - waBack.t < 4000) return;
      var bk = document.getElementById('bk-side');
      waBack.shown = true; ev('wa_back_offer');
      var L = lg(document.documentElement.lang);
      var msg = { es: '¿No llegaste a enviar el mensaje? Ya está escrito: ábrelo y toca Enviar. Te respondemos en segundos.', en: 'Didn’t send the message? It’s already written: open it and tap Send. We reply in seconds.', fr: 'Message pas envoyé ? Il est déjà écrit : ouvrez-le et touchez Envoyer. Nous répondons en quelques secondes.', pt: 'Não chegou a enviar a mensagem? Ela já está escrita: abra e toque em Enviar. Respondemos em segundos.', de: 'Nachricht nicht gesendet? Sie ist schon geschrieben: öffnen und auf Senden tippen. Wir antworten in Sekunden.', it: 'Non hai inviato il messaggio? È già scritto: aprilo e tocca Invia. Rispondiamo in pochi secondi.', pl: 'Nie wysłałeś wiadomości? Jest już napisana: otwórz ją i dotknij Wyślij. Odpowiadamy w kilka sekund.' }[L];
      var wtx = { es: 'Abrir WhatsApp', en: 'Open WhatsApp', fr: 'Ouvrir WhatsApp', pt: 'Abrir WhatsApp', de: 'WhatsApp öffnen', it: 'Apri WhatsApp', pl: 'Otwórz WhatsApp' }[L];
      var bar = document.createElement('div'), p = document.createElement('span'), acts = document.createElement('span'), w = document.createElement('a'), x = document.createElement('button');
      bar.className = 'wa-back'; bar.setAttribute('role', 'status'); p.className = 'wa-back-t'; p.textContent = msg; acts.className = 'wa-back-a';
      w.className = 'btn btn-wa wa-back-w'; w.href = waBack.href || ('https://wa.me/' + WA); w.target = '_blank'; w.rel = 'noopener'; w.textContent = wtx;
      w.addEventListener('click', function () { ev('wa_back_resend'); bar.remove(); });
      acts.appendChild(w);
      if (bk) {
        var b = document.createElement('a'); b.className = 'btn btn-sea'; b.href = '#bk-side'; b.textContent = (S[L] || S.en).book;
        b.addEventListener('click', function () { ev('wa_back_book'); bar.remove(); });
        acts.appendChild(b);
      }
      x.type = 'button'; x.className = 'wa-back-x'; x.setAttribute('aria-label', (S[L] || S.en).close); x.textContent = '×';
      x.addEventListener('click', function () { ev('wa_back_cerrado'); bar.remove(); });
      bar.appendChild(p); bar.appendChild(acts); bar.appendChild(x); document.body.appendChild(bar);
    } catch (e) {}
  });
  // Registro interno del origen de cada clic a WhatsApp (sin datos personales). Si falla, el clic sigue igual.
  var WA_HOOK = 'https://hook.us2.make.com/a4pf96xny4cxg2m2m6v6s9omc4b42fu6', waLast = 0;
  function waLog(el, label) {
    try {
      if (Date.now() - waLast < 3000) return; waLast = Date.now();
      var f = (el && el.closest ? el.closest('form.bk') : null), pf = f || document.querySelector('form.bk');
      var g = function (n) { var x = f ? f.querySelector('[name=' + n + ']') : null; return x && x.value ? String(x.value) : ''; };
      var c = el && el.className ? String(el.className) : '';
      var body = new URLSearchParams({
        fuente: SRC, pagina: window.location.pathname, idioma: document.documentElement.lang || '',
        tour: pf && pf.dataset.tour ? pf.dataset.tour : '', fecha: g('date'), adultos: g('adults'), ninos: g('children'),
        boton: label ? label : /chat/.test(c) ? 'formulario' : /wa-fab/.test(c) ? 'flotante' : /mbar-wa/.test(c) ? 'barra movil' : /x-wa/.test(c) ? 'primera pantalla' : 'pagina',
        dispositivo: window.matchMedia && window.matchMedia('(max-width: 760px)').matches ? 'movil' : 'pc'
      });
      // fetch con keepalive: los bloqueadores de anuncios descartan sendBeacon; queda solo como respaldo.
      if (window.fetch) fetch(WA_HOOK, { method: 'POST', body: body, keepalive: true, credentials: 'omit', referrerPolicy: 'strict-origin' }).catch(function () {});
      else if (navigator.sendBeacon) navigator.sendBeacon(WA_HOOK, body);
    } catch (e) {}
  }
  function fmtDate(v, lang) { if (!v) return ''; var p = v.split('-'); return lang && lang !== 'en' ? p[2] + '/' + p[1] + '/' + p[0] : p[1] + '/' + p[2] + '/' + p[0]; }

  // ---------- pickup time by hotel (same tables Sofia uses on WhatsApp) ----------
  // isl: Saona / Catalina / Santo Domingo (one morning pickup). pb: Party Boat / Snorkel [12 PM boat, 3 PM boat].
  // hr: Horseback [early morning, morning, afternoon, late afternoon]. null = no fixed time, we confirm on WhatsApp.
  var PK = {
    isl: [
      // Uvero Alto · Macao · Cap Cana (Uvero Alto + Cap Cana: $85 / $42.50, min 4 pax; see ZONE85)
      ['zoetry','6:20'],['sivory','6:35'],['excellence punta cana','6:40'],['excellence pc','6:40'],['sirenis','6:40'],['breathless','6:40'],
      ['excellence el carmen','6:45'],['excellence del carmen','6:45'],['finest','6:45'],
      ['dreams onyx','6:35'],['now onyx','6:35'],['nickelodeon','6:45'],['el faro','6:45'],
      ['live aqua','6:40'],['dreams punta cana','6:45'],['royalton chic','6:45'],['chic punta cana','6:45'],['hard rock','6:45'],['dreams macao','6:50'],
      // Bávaro (new provider)
      ['punta cana princess','7:10','L'],['princess punta cana','7:10','L'],['occidental caribe','7:15','B'],['royalton splash','7:15','B'],['splash punta cana','7:15','B'],
      ['riu republica','7:20','L'],['ocean blue','7:20','L'],['bahia principe','7:20','B'],['riu','7:25','L'],['bavaro princess','7:30','L'],['vista sol','7:30','B'],
      ['iberostar','7:35','L'],['palladium','7:40','L'],['maracas','7:40','B'],['occidental punta cana','7:40','L'],['impressive','7:30','B'],['melia','7:55','B'],['lopesan','7:55','M'],['barcelo','8:00','L'],
      // Bávaro (previous provider)
      ['royalton','7:05'],['majestic','7:05'],['vik arena','7:30'],['caribe deluxe','7:40'],['whala','7:50'],['whalas','7:50'],['dreams royal beach','7:55'],
      // Cabeza de Toro (new provider: Catalonia, Serenade, Sunscape Coco)
      ['catalonia','7:30','B'],['serenade','7:35','B'],['sunscape coco','7:40','B'],
      ['natura park','7:50'],['dreams palm beach','7:50'],['be live','7:50'],['radisson','8:10'],
      // Punta Cana · Cap Cana · Bayahibe · La Romana (previous provider)
      ['club med','7:45'],['four points','7:45'],['westin','8:00'],['tortuga bay','8:00'],
      ['sanctuary','7:30'],['margaritaville','7:30'],['hyatt','7:30'],['secrets cap cana','7:30'],['eden roc','7:30'],['trs cap cana','7:30'],['ancora','7:30'],
      ['cadaques','9:10'],['sunscape dominicus','9:10'],['iberostar hacienda','9:10'],['hacienda dominicus','9:10'],['dreams dominicus','9:10'],['viva dominicus','9:10'],['hilton la romana','9:10'],
      ['bahia la romana','8:30'],['casa de campo','9:00'],['la estancia','9:25']],
    pb: [['sivory','10:20','1:20'],['zoetry','10:20','1:20'],['excellence punta cana','10:20','1:20'],['excellence pc','10:20','1:20'],
      ['sirenis','10:30','1:30'],['excellence el carmen','10:30','1:30'],['excellence del carmen','10:30','1:30'],['breathless','10:30','1:30'],
      ['now onyx','10:40','1:40'],['dreams onyx','10:40','1:40'],['live aqua','10:40','1:40'],['wyndham alltra','10:40','1:40'],
      ['nickelodeon','10:45','1:45'],['royalton chic','10:45','1:45'],['chic punta cana','10:45','1:45'],['el faro','10:45','1:45'],['dreams macao','11:00','2:00'],
      ['hard rock','10:15','1:15'],['riu republica','10:25','1:25'],['occidental caribe','10:25','1:25'],['royalton punta cana','10:25','1:25'],['royalton','10:30','1:30'],['majestic','10:30','1:30'],['bahia principe','10:40','1:40'],['riu','10:55','1:55'],['iberostar','11:15','2:15'],
      ['punta cana princess','10:35','1:35'],['princess punta cana','10:35','1:35'],['vik arena','10:35','1:35'],['ocean blue','10:40','1:40'],['caribe deluxe','10:50','1:50'],['bavaro princess','10:55','1:55'],['occidental punta cana','11:00','2:00'],['palladium','11:10','2:10'],
      ['vista sol','11:20','2:20'],['impressive','11:20','2:20'],['whala','11:25','2:25'],['dreams royal beach','11:30','2:30'],['secrets royal','11:30','2:30'],['melia','11:35','2:35'],['palma real','11:35','2:35'],['lopesan','11:40','2:40'],['barcelo bavaro beach','11:40','2:40'],['barcelo','11:35','2:35'],
      ['dreams flora','11:00','2:00'],['jewel palm','11:00','2:00'],['be live','11:00','2:00'],['radisson','11:10','2:10'],['serenade','11:10','2:10'],['catalonia','11:10','2:10'],
      ['sanctuary','10:30','1:30'],['secrets cap cana','10:30','1:30'],['trs cap cana','10:30','1:30'],['hyatt','10:30','1:30'],['margaritaville','10:30','1:30'],
      ['westin','10:45','1:45'],['tortuga bay','10:45','1:45'],['club med','10:45','1:45'],
      ['hacienda dominicus',null],['dominicus',null],['la romana',null],['casa de campo',null]],
    hr: [['hard rock','7:50','9:00','1:40','3:00'],['riu republica','8:00','9:10','1:50','3:10'],['occidental caribe','8:05','9:15','1:55','3:15'],['royalton','8:05','9:15','1:55','3:15'],['majestic','8:05','9:15','1:55','3:15'],
      ['bahia principe','8:10','9:20','2:00','3:20'],['riu','8:15','9:25','2:05','3:25'],['iberostar','8:15','9:25','2:05','3:25'],['ocean blue','8:20','9:30','2:10','3:30'],['vik arena','8:20','9:30','2:10','3:30'],
      ['punta cana princess','8:20','9:30','2:10','3:30'],['princess punta cana','8:20','9:30','2:10','3:30'],['caribe deluxe','8:25','9:35','2:15','3:35'],['bavaro princess','8:25','9:35','2:15','3:35'],['occidental punta cana','8:25','9:35','2:15','3:35'],['palladium','8:25','9:35','2:15','3:35'],
      ['vista sol','8:30','9:40','2:20','3:40'],['impressive','8:30','9:40','2:20','3:40'],['whala','8:30','9:40','2:20','3:40'],['secrets royal','8:35','9:45','2:25','3:45'],['dreams royal beach','8:35','9:45','2:25','3:45'],['palma real','8:35','9:45','2:25','3:45'],['melia','8:35','9:45','2:25','3:45'],
      ['lopesan','8:40','9:50','2:30','3:50'],['barcelo','8:45','9:55','2:35','3:55'],['dreams flora','8:15','9:25','2:05','3:25'],['be live','8:15','9:25','2:05','3:25'],['radisson','8:20','9:30','2:10','3:30'],['serenade','8:20','9:30','2:10','3:30'],['catalonia','8:25','9:35','2:15','3:35'],
      ['royalton chic',null],['chic punta cana',null],['hacienda dominicus',null],['dominicus',null],['la romana',null],['casa de campo',null]],
    // Buggy / ATV (Macao): 1st tour 9:00 AM, 2nd 12:00 PM (+3 h), 3rd 3:00 PM (+6 h). Generated by tools/recogidas_buggy_24dic.py: do not edit by hand
    bg: [['dreams flora','7:20','10:20','1:20'],['dreams palm beach','7:25','10:25','1:25'],['jewel palm','7:25','10:25','1:25'],['sunscape coco','7:30','10:30','1:30'],['be live','7:30','10:30','1:30'],['barkour','7:35','10:35','1:35'],['bakur','7:35','10:35','1:35'],['serenade','7:40','10:40','1:40'],['catalonia bavaro','8:00','11:00','2:00'],['catalonia royal','8:00','11:00','2:00'],['catalonia punta cana','8:00','11:00','2:00'],['catalonia','8:00','11:00','2:00'],['whala urban','8:15','11:15','2:15'],['ac marriott','8:30','11:30','2:30'],['ac hotel','8:30','11:30','2:30'],['ac punta cana','8:30','11:30','2:30'],['dreams royal beach','7:30','10:30','1:30'],['secrets royal','7:30','10:30','1:30'],['melia punta cana','7:40','10:40','1:40'],['melia caribe','7:45','10:45','1:45'],['palma real','7:50','10:50','1:50'],['zel punta cana','7:50','10:50','1:50'],['melia zel','7:50','10:50','1:50'],['zel','7:50','10:50','1:50'],['paradisus grand cana','7:55','10:55','1:55'],['paradisus gran cana','7:55','10:55','1:55'],['lopesan','8:05','11:05','2:05'],['barcelo bavaro beach','8:15','11:15','2:15'],['barcelo beach','8:15','11:15','2:15'],['barcelo bavaro palace','8:20','11:20','2:20'],['barcelo palace','8:20','11:20','2:20'],['stanza mare','7:25','10:25','1:25'],['whala bavaro','7:25','10:25','1:25'],['whala beach','7:25','10:25','1:25'],['citrus','7:30','10:30','1:30'],['impressive','7:35','10:35','1:35'],['green coast','7:45','10:45','1:45'],['vista sol','7:45','10:45','1:45'],['trs turquesa','7:50','10:50','1:50'],['trs turquoise','7:50','10:50','1:50'],['palladium palace','7:50','10:50','1:50'],['palladium punta cana','7:50','10:50','1:50'],['palladium bavaro','8:00','11:00','2:00'],['occidental punta cana','8:15','11:15','2:15'],['bavaro princess','7:40','10:40','1:40'],['paradisus punta cana','7:45','10:45','1:45'],['caribe deluxe','7:50','10:50','1:50'],['karibo','7:55','10:55','1:55'],['punta cana princess','8:00','11:00','2:00'],['princess punta cana','8:00','11:00','2:00'],['vik arena','8:05','11:05','2:05'],['arena blanca','8:05','11:05','2:05'],['ocean blue','8:10','11:10','2:10'],['iberostar dominicana','8:00','11:00','2:00'],['iberostar waves dominicana','8:00','11:00','2:00'],['iberostar punta cana','8:05','11:05','2:05'],['iberostar waves punta cana','8:05','11:05','2:05'],['iberostar selection','8:10','11:10','2:10'],['iberostar bavaro','8:10','11:10','2:10'],['iberostar grand','8:15','11:15','2:15'],['iberostar joia','8:15','11:15','2:15'],['joia','8:15','11:15','2:15'],['riu palace punta cana','7:30','10:30','1:30'],['riu bambu','7:35','10:35','1:35'],['riu palace macao','7:40','10:40','1:40'],['riu macao','7:40','10:40','1:40'],['riu palace bavaro','7:50','10:50','1:50'],['bahia principe fantasia','8:00','11:00','2:00'],['bahia principe luxury fantasia','8:00','11:00','2:00'],['fantasia','8:00','11:00','2:00'],['bahia principe punta cana','8:05','11:05','2:05'],['bahia principe grand punta cana','8:05','11:05','2:05'],['grand bahia principe punta cana','8:05','11:05','2:05'],['bahia principe bavaro','8:10','11:10','2:10'],['bahia principe grand bavaro','8:10','11:10','2:10'],['grand bahia principe bavaro','8:10','11:10','2:10'],['bahia principe grand aquamarine','8:15','11:15','2:15'],['bahia principe aquamarine','8:15','11:15','2:15'],['bahia principe aqua marine','8:15','11:15','2:15'],['aquamarine','8:15','11:15','2:15'],['aqua marine','8:15','11:15','2:15'],['riu republica','8:00','11:00','2:00'],['occidental caribe','8:10','11:10','2:10'],['royalton splash','8:20','11:20','2:20'],['memories splash','8:20','11:20','2:20'],['splash punta cana','8:20','11:20','2:20'],['royalton punta cana','8:20','11:20','2:20'],['majestic mirage','8:25','11:25','2:25'],['majestic elegance','8:25','11:25','2:25'],['majestic colonial','8:30','11:30','2:30'],['royalton bavaro','8:35','11:35','2:35'],['hard rock','8:40','11:40','2:40'],['sivory','7:35','10:35','1:35'],['zoetry','7:40','10:40','1:40'],['w punta cana','7:40','10:40','1:40'],['excellence punta cana','7:40','10:40','1:40'],['excellence pc','7:40','10:40','1:40'],['playa palmera','7:45','10:45','1:45'],['sirenis','7:55','10:55','1:55'],['excellence el carmen','8:05','11:05','2:05'],['excellence del carmen','8:05','11:05','2:05'],['finest','8:05','11:05','2:05'],['secrets tides','8:10','11:10','2:10'],['breathless','8:15','11:15','2:15'],['dreams onyx','8:15','11:15','2:15'],['now onyx','8:15','11:15','2:15'],['live aqua','8:20','11:20','2:20'],['alltra','8:25','11:25','2:25'],['nickelodeon','8:30','11:30','2:30'],['sensatori','8:30','11:30','2:30'],['royalton chic','8:30','11:30','2:30'],['chic punta cana','8:30','11:30','2:30'],['el faro','8:40','11:40','2:40'],['dreams macao','9:00','12:00','3:00'],['eden roc','7:20','10:20','1:20'],['eden rock','7:20','10:20','1:20'],['sanctuary','7:25','10:25','1:25'],['dreams cap cana','7:30','10:30','1:30'],['hyatt ziva','7:35','10:35','1:35'],['hyatt zilara','7:35','10:35','1:35'],['ziva cap cana','7:35','10:35','1:35'],['zilara cap cana','7:35','10:35','1:35'],['secrets cap cana','7:40','10:40','1:40'],['trs cap cana','7:50','10:50','1:50'],['tortuga bay','7:30','10:30','1:30'],['club med punta cana','7:45','10:45','1:45'],['club med','7:45','10:45','1:45'],['westin','7:50','10:50','1:50'],['four points','8:00','11:00','2:00'],['club med miches',null],['cap cana',null],['catalonia dominicus',null],['principe la romana',null],['la romana',null],['dominicus',null],['bayahibe',null],['iberostar hacienda',null],['palladium','7:50','10:50','1:50'],['bahia principe','8:00','11:00','2:00']]
  };
  // 19-dic (Carlos): Riu Palace Macao está en el complejo Riu (recogida 7:25 con Bávaro) = $75, no zona $85. Mismo cambio en Make 7514136 (v6).
  // Carlos 26-dic-2026: Hard Rock está dentro de la zona: precio normal en todas las excursiones. Mismo cambio en Make 7603112 (v11).
  var NORMAL_RX = / (riu (palace )?macao|hard ?rock) /;
  var ZONE85_RX = / (macao|uvero|cap ?cana|zoetry|sivory|excellence|finest|sirenis|breathless|secrets tides|onyx|live aqua|alltra|funique|nickelodeon|chic|el faro|dreams punta cana|eden roc|sanctuary|hyatt|ancora|margaritaville) /;
  var ZONE85 = { test: function (h) { return ZONE85_RX.test(h) && !NORMAL_RX.test(h); } };
  // Carlos 14-dic: Uvero Alto (y Macao) $85 desde 2 personas; Cap Cana sigue $85 minimo 4.
  var CAPC = / (cap ?cana|sanctuary|eden roc|hyatt|ancora|margaritaville|trs) /;
  function zMin(v) { return CAPC.test(normH(v)) ? 4 : 2; }
  function zCap(v) { return CAPC.test(normH(v)); }
  // Carlos 16-dic 9:22 PM: Saona desde Uvero Alto = +$15 por persona de transporte: clásica $90 / $52.50 niño, VIP $135 / $75 niño
  // (Make 7483261). Catalina/Sto Dgo en Uvero y Saona en Cap Cana/Macao siguen $85.
  var UVERO = / (uvero|zoetry|sivory|excellence|finest|sirenis|breathless|secrets tides|onyx|live aqua|alltra|funique|nickelodeon|chic|el faro|dreams punta cana) /;
  function zUv(v) { var h = normH(v); return UVERO.test(h) && !CAPC.test(h) && !/ (macao|hard ?rock) /.test(h); }
  function uvSlug(sl) { return sl === 'saona-island' || sl === 'saona-vip'; }
  // Carlos 22-dic-2026: Saona clásica desde Macao (Dreams Macao; Hard Rock y RIU Palace Macao no) con 1–3 personas = $75 adulto /
  // $37.50 niño (niño = SUPUESTO nuestro) + $60 de transporte por reserva ($30 ida + $30 vuelta). 4+ personas = $85 / $42.50 sin transporte.
  // Mismo cálculo en Make 7556085 (checkout v7, variable mc) y en Sofía (pricing.js esMacao). Catalina/Sto Dgo/VIP desde Macao sin cambio.
  var MC_TR = 60;
  function zMc(v) { var h = normH(v); return / macao /.test(h) && !NORMAL_RX.test(h) && !UVERO.test(h) && !CAPC.test(h); }
  function mcTotal(sl, v, na, nc) { return sl === 'saona-island' && zMc(v) && na >= 1 && na + nc < 4 ? na * 75 + nc * 37.5 + MC_TR : 0; }
  // Carlos 22-dic-2026: Party Boat y Snorkel +$10 desde Uvero Alto, Cap Cana y Macao (misma zona $85; RIU Palace Macao no): $75 adulto, niño snorkel $37.50. Igual que Make 7556085 (v7).
  function farSlug(sl) { var g = PK_GROUP[sl]; return g === 'pb' || g === 'snk'; }
  function farHot(sl, v) { return farSlug(sl) && ZONE85.test(normH(v)); }
  var PK_GROUP = { 'saona-island': 'isl', 'saona-vip': 'isl', 'catalina-island': 'isl', 'santo-domingo': 'isl', 'party-boat': 'pb', 'snorkeling-punta-cana': 'snk', 'horseback-riding': 'hr', 'buggy': 'bg', 'atv': 'bg', 'dolphin-explorer': 'dlf' };
  PK.snk = PK.pb;
  // Party Boat (8-dic): boats 11:30 AM (Mon/Wed/Fri only) and 2:30 PM → pickup 30 min earlier than the snorkeling table (12:00 / 3:00).
  PK.pb = PK.snk.map(function (r) { return [r[0]].concat(r.slice(1).map(function (t) { if (!t) return t; var p = t.split(':'), x = +p[0] * 60 + +p[1] - 30, h = Math.floor(x / 60); return (h <= 0 ? h + 12 : h) + ':' + ('0' + x % 60).slice(-2); })); });
  PK.pb.forEach(function (r) { if (r[0] === 'hard rock') r[2] = '1:00'; }); // confirmed by the provider 8-dic (guitar, 2:30 PM boat)
  // Dolphin Explorer (park table, 1-dec-2026): [hotel, early, mid-morning, midday]. Uvero Alto: mid-morning only.
  PK.dlf = [["aqua",null,"9:00",null],["jw marriott",null,"9:05",null],["secrets excellence",null,"9:05",null],["sirenis",null,"9:15",null],["excellence del carmen",null,"9:20",null],["excellence el carmen",null,"9:20",null],["finest",null,"9:20",null],["secrets tides",null,"9:25",null],["breathless",null,"9:25",null],["dreams onyx",null,"9:30",null],["now onyx",null,"9:30",null],["live aqua",null,"9:30",null],["wyndham alltra",null,"9:35",null],["sensatori",null,"9:40",null],["nickelodeon",null,"9:40",null],["chic",null,"9:45",null],["royalton chic",null,"9:45",null],["el faro",null,"9:50",null],["dreams macao","7:35","9:35","12:05"],["majestic mirage","7:50","9:50","12:20"],["majestic elegance","7:55","9:55","12:25"],["majestic colonial","7:55","9:55","12:25"],["majestic","7:55","9:55","12:25"],["bahia principe punta cana","8:05","10:05","12:35"],["bahia principe fantasia","8:05","10:05","12:35"],["bahia principe bavaro","8:10","10:10","12:40"],["bahia principe aquamarina","8:10","10:10","12:40"],["bahia principe","8:05","10:05","12:35"],["hard rock","7:40","9:40","12:10"],["riu republica","7:50","9:50","12:20"],["occidental caribe","8:00","10:00","12:30"],["royalton bavaro","8:15","10:15","12:45"],["royalton","8:10","10:10","12:40"],["memories","8:10","10:10","12:40"],["riu bambu","7:35","9:35","12:05"],["riu palace punta cana","7:40","9:40","12:10"],["riu naiboa","7:45","9:45","12:15"],["riu palace bavaro","7:50","9:50","12:20"],["riu","7:45","9:45","12:15"],["iberostar punta cana","8:00","10:00","12:30"],["iberostar dominicana","8:05","10:05","12:35"],["iberostar bavaro","8:10","10:10","12:40"],["iberostar grand","8:10","10:10","12:40"],["iberostar","8:05","10:05","12:35"],["urban whala","8:20","10:20","12:50"],["punta cana princess","7:15","9:15","11:45"],["princess punta cana","7:15","9:15","11:45"],["vik","7:20","9:20","11:50"],["ocean blue","7:30","9:30","12:00"],["caribe club princess","7:40","9:40","12:10"],["paradisus punta cana","7:55","9:55","12:25"],["princess bavaro","8:05","10:05","12:35"],["bavaro princess","8:05","10:05","12:35"],["occidental punta cana","8:10","10:10","12:40"],["palladium royal","7:50","9:50","12:20"],["trs turquesa","7:50","9:50","12:20"],["palladium punta cana","7:55","9:55","12:25"],["palladium palace","8:00","10:00","12:30"],["palladium bavaro","8:05","10:05","12:35"],["palladium","8:00","10:00","12:30"],["vista sol","8:15","10:15","12:45"],["presidential suites","8:15","10:15","12:45"],["impressive premium","8:00","10:00","12:30"],["impressive","8:00","10:00","12:30"],["whala","8:05","10:05","12:35"],["secrets royal","8:20","10:20","12:50"],["dreams royal","8:20","10:20","12:50"],["lopesan","8:30","10:30","1:00"],["melia punta cana","8:00","10:00","12:30"],["melia caribe","8:00","10:00","12:30"],["palma real","8:05","10:05","12:35"],["zel","8:05","10:05","12:35"],["grand cana","8:05","10:05","12:35"],["melia","8:00","10:00","12:30"],["barcelo bavaro beach","8:15","10:15","12:45"],["barcelo","8:20","10:20","12:50"],["catalonia","8:40","10:40","1:10"],["serenade","8:50","10:50","1:20"],["dreams flora","8:35","10:35","1:10"],["jewel","8:40","10:40","1:15"],["sunscape coco","8:45","10:45","1:20"],["radisson","8:50","10:50","1:25"],["sanctuary","7:55","9:55","12:25"],["dreams cap cana","8:00","10:00","12:30"],["secrets cap cana","8:05","10:05","12:35"],["hyatt","8:10","10:10","12:40"],["sports illustrated","8:15","10:15","12:45"],["ancora","8:15","10:15","12:45"],["trs cap cana","8:15","10:15","12:45"],["club med","7:55","9:55","12:25"],["tortuga bay","8:05","10:05","12:35"],["westin","8:15","10:15","12:45"]];
  var PK_SHIFTS = {
    pb: { en: ['11:30 AM boat (Mon/Wed/Fri)', '2:30 PM boat'], es: ['Barco 11:30 AM (lun/mié/vie)', 'Barco 2:30 PM'], pm: [false, true] }, // Carlos 8-dic: el de la tarde sale 2:30 PM
    hr: { en: ['Early morning', 'Morning', 'Afternoon', 'Late afternoon'], es: ['Temprano', 'Mañana', 'Tarde', 'Tarde (2do)'], pm: [false, false, true, true] },
    bg: { en: ['9:00 AM', '12:00 PM', '3:00 PM'], es: ['9:00 AM', '12:00 PM', '3:00 PM'], pm: [false, false, true] },
    snk: { en: ['12:00 PM · family', '3:00 PM · adults only'], es: ['12:00 PM · familiar', '3:00 PM · solo adultos'], pm: [false, true] },
    dlf: { en: ['Early', 'Mid-morning', 'Midday'], es: ['Temprano', 'Media mañana', 'Mediodía'], pm: [false, false, true] }
  };
  (function (x) { for (var g in x) for (var l in x[g]) PK_SHIFTS[g][l] = x[g][l]; })({"pb": {"fr": ["Bateau de 11 h 30 (lun/mer/ven)", "Bateau de 14 h 30"], "pt": ["Barco das 11h30 (seg/qua/sex)", "Barco das 14h30"], "de": ["Boot um 11:30 Uhr (Mo/Mi/Fr)", "Boot um 14:30 Uhr"], "it": ["Barca delle 11:30 (lun/mer/ven)", "Barca delle 14:30"], "pl": ["Łódź o 11:30 (pon/śr/pt)", "Łódź o 14:30"]}, "hr": {"fr": ["Tôt le matin", "Matin", "Après-midi", "Fin d’après-midi"], "pt": ["Bem cedo", "Manhã", "Tarde", "Fim de tarde"], "de": ["Früher Morgen", "Vormittag", "Nachmittag", "Später Nachmittag"], "it": ["Mattina presto", "Mattina", "Pomeriggio", "Tardo pomeriggio"], "pl": ["Wczesny ranek", "Rano", "Po południu", "Późne popołudnie"]}, "bg": {"fr": ["9:00 AM", "12:00 PM", "3:00 PM"], "pt": ["9:00 AM", "12:00 PM", "3:00 PM"], "de": ["9:00 AM", "12:00 PM", "3:00 PM"], "it": ["9:00 AM", "12:00 PM", "3:00 PM"], "pl": ["9:00 AM", "12:00 PM", "3:00 PM"]}, "snk": {"fr": ["12 h · familial", "15 h · adultes uniquement"], "pt": ["12h · familiar", "15h · só adultos"], "de": ["12 Uhr · Familie", "15 Uhr · nur Erwachsene"], "it": ["12:00 · famiglie", "15:00 · solo adulti"], "pl": ["12:00 · rodzinna", "15:00 · tylko dorośli"]}});
  (function (x) { for (var l in x) PK_SHIFTS.dlf[l] = x[l]; })({"fr": ["Tôt", "Milieu de matinée", "Midi"], "pt": ["Cedo", "Meio da manhã", "Meio-dia"], "de": ["Früh", "Vormittag", "Mittag"], "it": ["Presto", "Metà mattina", "Mezzogiorno"], "pl": ["Wcześnie", "Przedpołudnie", "Południe"]}); // delfines en FR/PT/DE/IT/PL (4-dic)
  function shLabs(g, l) { return PK_SHIFTS[g][lg(l)] || PK_SHIFTS[g].en; }
  function normH(s) { return ' ' + String(s || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[^a-z0-9]+/g, ' ').trim() + ' '; }
  // returns "6:45 AM", or '' when the hotel is not in the table (we confirm the time on WhatsApp)
  function pickupTime(slug, hotel, shift) {
    var g = PK_GROUP[slug], rows = g && PK[g], h = normH(hotel), best = null;
    if (!rows || h.length < 4) return '';
    rows.forEach(function (r) { if (h.indexOf(' ' + r[0] + ' ') >= 0 && (!best || r[0].length > best[0].length)) best = r; });
    if (!best) return '';
    var i = g === 'isl' ? 0 : (shift | 0), t = best[1 + i];
    if (!t) return '';
    var pm = g === 'isl' ? false : PK_SHIFTS[g].pm[i];
    if (/^12:/.test(t)) pm = true; // 12:00 is always noon (Dreams Macao, 12 PM buggy)
    if (g === 'dlf' && i === 2 && /^1[01]:/.test(t)) pm = false; // 11:45 / 11:50 AM pickups for the midday departure
    var out = t + (pm ? ' PM' : ' AM');
    // isl rows may carry the pickup spot: L = lobby, B = barrier/gate, M = hotel's excursion meeting point
    if (g === 'isl' && best[2]) {
      var SPOT = { es: { L: 'lobby del hotel', B: 'barrera (entrada) del hotel', M: 'meeting point de excursiones del hotel', G: 'meeting point de excursiones del Grand Palladium (a 1,2 km de tu hotel)' }, fr: { L: 'hall de l’hôtel', B: 'barrière (entrée) de l’hôtel', M: 'point de rendez-vous des excursions de l’hôtel', G: 'point de rendez-vous des excursions du Grand Palladium (à 1,2 km de votre hôtel)' }, pt: { L: 'lobby do hotel', B: 'cancela (entrada) do hotel', M: 'ponto de encontro de passeios do hotel', G: 'ponto de encontro de passeios do Grand Palladium (a 1,2 km do seu hotel)' }, de: { L: 'Hotellobby', B: 'Schranke (Einfahrt) des Hotels', M: 'Ausflugs-Treffpunkt des Hotels', G: 'Ausflugs-Treffpunkt des Grand Palladium (1,2 km von Ihrem Hotel)' }, it: { L: 'lobby dell’hotel', B: 'sbarra (ingresso) dell’hotel', M: 'punto d’incontro escursioni dell’hotel', G: 'punto d’incontro escursioni del Grand Palladium (a 1,2 km dal tuo hotel)' }, pl: { L: 'lobby hotelu', B: 'szlaban (wjazd) hotelu', M: 'punkt zbiórki wycieczek w hotelu', G: 'punkt zbiórki wycieczek w Grand Palladium (1,2 km od Twojego hotelu)' } }[PL]
                    || { L: 'hotel lobby', B: 'hotel barrier gate (entrance)', M: "hotel's excursion meeting point", G: 'Grand Palladium excursion meeting point (1.2 km from your hotel)' };
      if (SPOT[best[2]]) out += ' · ' + SPOT[best[2]];
    }
    return out;
  }


  // ---------- calendar (replaces the browser date field) ----------
  function iso(d) { var m = d.getMonth() + 1, x = d.getDate(); return d.getFullYear() + '-' + (m < 10 ? '0' : '') + m + '-' + (x < 10 ? '0' : '') + x; }
  function picker(root, L, onPick) {
    var btn = $('.dp-btn', root), val = $('.dp-v', root), input = $('input[name=date]', root), pop = $('.dp-pop', root);
    var loc = { es: 'es-DO', fr: 'fr-FR', pt: 'pt-BR', de: 'de-DE', it: 'it-IT', pl: 'pl-PL' }[lg(L)] || 'en-US', weekStart = lg(L) === 'en' ? 0 : 1;
    var tn = tourOf(root), sao = isSaona(tn), min = firstDay(tn);
    var fmD = root.closest && root.closest('form'), mdays = fmD ? parseInt(fmD.dataset.minDays, 10) : 0;
    if (mdays > 0) { var rdn = new Date(Date.now() - 4 * 3600 * 1000), md = new Date(rdn.getUTCFullYear(), rdn.getUTCMonth(), rdn.getUTCDate() + mdays); if (md > min) min = md; }
    var max = new Date(min); max.setFullYear(max.getFullYear() + 1);
    var view = new Date(min.getFullYear(), min.getMonth(), 1), sel = null, focusDay = new Date(min);
    var fMonth = new Intl.DateTimeFormat(loc, { month: 'long', year: 'numeric' });
    var fLong = new Intl.DateTimeFormat(loc, { weekday: 'short', day: 'numeric', month: 'short', year: 'numeric' });
    var fFull = new Intl.DateTimeFormat(loc, { weekday: 'long', day: 'numeric', month: 'long', year: 'numeric' });
    // Días de operación (Carlos 27-nov): Samaná no sale en domingo; Santo Domingo el lunes es la versión panorámica.
    var slugEl = root.closest('[data-slug]'), slug = slugEl ? slugEl.dataset.slug : (location.pathname.split('/').pop() || '');
    var isSam = /saman/i.test(slug), isSD = /santo-domingo/i.test(slug);
    var PAN = { es: 'Los lunes el tour de Santo Domingo es solo panorámico. Para el tour completo te recomendamos otro día (de martes a domingo).', fr: 'Le lundi, le tour de Saint-Domingue est seulement panoramique. Pour le tour complet, nous vous conseillons un autre jour (du mardi au dimanche).', pt: 'Às segundas, o tour de Santo Domingo é só panorâmico. Para o tour completo, recomendamos outro dia (de terça a domingo).',
      de: 'Montags ist die Santo-Domingo-Tour nur eine Panoramatour. Für die komplette Tour empfehlen wir einen anderen Tag (Dienstag bis Sonntag).', it: 'Il lunedì il tour di Santo Domingo è solo panoramico. Per il tour completo ti consigliamo un altro giorno (da martedì a domenica).', pl: 'W poniedziałki wycieczka do Santo Domingo jest tylko panoramiczna. Na pełną wycieczkę polecamy inny dzień (od wtorku do niedzieli).' }[lg(L)] || 'On Mondays the Santo Domingo tour is panoramic only. For the full tour, we recommend another day (Tuesday to Sunday).';
    var panEl = null;
    function dayNote(d) {
      if (!isSD || !btn) return;
      if (!panEl) { panEl = document.createElement('p'); panEl.className = 'dp-cut dp-pan'; btn.parentNode.insertBefore(panEl, btn.nextSibling); }
      panEl.textContent = d && d.getDay() === 1 ? PAN : ''; panEl.hidden = !(d && d.getDay() === 1);
    }
    var fWd = new Intl.DateTimeFormat(loc, { weekday: 'narrow' });
    function same(a, b) { return a && b && a.getFullYear() === b.getFullYear() && a.getMonth() === b.getMonth() && a.getDate() === b.getDate(); }
    function render() {
      var y = view.getFullYear(), m = view.getMonth();
      var canPrev = new Date(y, m, 1) > new Date(min.getFullYear(), min.getMonth(), 1);
      var canNext = new Date(y, m + 1, 1) <= max;
      var h = '<div class="dp-h"><button type="button" class="dp-nav" data-nav="-1" aria-label="' + pop.dataset.prev + '"' + (canPrev ? '' : ' disabled') + '>‹</button>' +
        '<b class="dp-m" aria-live="polite">' + (function (t) { t = t.replace(' de ', ' '); return t.charAt(0).toUpperCase() + t.slice(1); })(fMonth.format(view)) + '</b><button type="button" class="dp-nav" data-nav="1" aria-label="' + pop.dataset.next + '"' + (canNext ? '' : ' disabled') + '>›</button></div><div class="dp-g" role="grid">';
      for (var i = 0; i < 7; i++) { var wd = new Date(2024, 0, 7 + ((i + weekStart) % 7)); h += '<span class="dp-wd" aria-hidden="true">' + fWd.format(wd) + '</span>'; }
      var first = new Date(y, m, 1), lead = (first.getDay() - weekStart + 7) % 7, days = new Date(y, m + 1, 0).getDate();
      for (i = 0; i < lead; i++) h += '<span></span>';
      for (var d = 1; d <= days; d++) {
        var dt = new Date(y, m, d), off = dt < min || dt > max || (isSam && dt.getDay() === 0) || noSale(tn, dt);
        h += '<button type="button" class="dp-d' + (same(dt, sel) ? ' on' : '') + (off ? ' dp-x' : '') + '" data-d="' + iso(dt) + '" tabindex="' + (same(dt, focusDay) ? '0' : '-1') + '"' +
          (off ? ' aria-disabled="true"' : '') + (same(dt, sel) ? ' aria-pressed="true"' : '') + ' aria-label="' + fFull.format(dt) + '">' + d + '</button>';
      }
      var late = '';
      if (lateCut(tn)) {
        var lt = [X(L, '¿Lo necesitas para mañana?', 'Need it for tomorrow?'), X(L, 'Escríbenos y lo consultamos con el operador', 'Message us and we\u2019ll check with the operator')];
        late = '<p class="dp-late">' + lt[0] + ' <a href="' + waLink(X(L, 'Hola, quiero saber si hay cupo para mañana', 'Hi, is there space for tomorrow?')) + '" target="_blank" rel="noopener">' + lt[1] + '</a></p>';
      }
      pop.innerHTML = h + '</div>' + late;
    }
    function open() { if (!pop.hidden) return; if (sel) { view = new Date(sel.getFullYear(), sel.getMonth(), 1); focusDay = new Date(sel); } render(); pop.hidden = false; btn.setAttribute('aria-expanded', 'true');
      var f = $('.dp-d[tabindex="0"]:not(.dp-x)', pop) || $('.dp-d:not(.dp-x)', pop); if (f) f.focus(); }
    function close(refocus) { if (pop.hidden) return; pop.hidden = true; btn.setAttribute('aria-expanded', 'false'); if (refocus) btn.focus(); }
    function pick(s) { var p = s.split('-'); if (isSam && new Date(+p[0], +p[1] - 1, +p[2]).getDay() === 0) return; if (noSale(tn, new Date(+p[0], +p[1] - 1, +p[2]))) return; sel = new Date(+p[0], +p[1] - 1, +p[2]); input.value = s; val.textContent = fLong.format(sel); root.classList.add('has');
      btn.setAttribute('aria-invalid', 'false'); close(true); syncQ(s); dayNote(sel); onPick(); }
    // atajos "Mañana · dom 22 nov" / "Pasado mañana · lun 23 nov" (21-nov, P4): salen de firstDay(), así que pasadas
    // las 10 PM RD (CUTOFF_H) el primero ya es pasado mañana. Debajo, el corte dicho antes de que pase.
    var qd = null, fQ = new Intl.DateTimeFormat(loc, { weekday: 'short', day: 'numeric', month: 'short' });
    function qLabel(d) { var o = {}; fQ.formatToParts(d).forEach(function (x) { o[x.type] = String(x.value).replace(/\.$/, ''); });
      return lg(L) === 'en' ? o.weekday + ', ' + o.month + ' ' + o.day : o.weekday + ' ' + o.day + ' ' + o.month; }
    function syncQ(s) { if (qd) $$('.dp-qb', qd).forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.d === s ? 'true' : 'false'); }); }
    if (btn && !$('.dp-q', root)) {
      var lateQ = lateCut(tn);
      qd = document.createElement('div'); qd.className = 'dp-q';
      [0, 1, 2, 3, 4].forEach(function (k) {
        if (qd.childNodes.length > 1) return; // 29-dic: si un día no sale, el atajo es el siguiente que sí (caballos: 31-dic y 1-ene seguidos)
        var d = new Date(min.getFullYear(), min.getMonth(), min.getDate() + k), b = document.createElement('button'), w = mdays > 0 ? '' : relName(L, d);
        if (isSam && d.getDay() === 0) return; // Samaná no sale domingo: sin atajo para ese día
        if (noSale(tn, d)) return; // 25/12 y 1/1: ver noSale
        b.type = 'button'; b.className = 'dp-qb'; b.dataset.d = iso(d); b.setAttribute('aria-pressed', 'false');
        b.textContent = w ? w + ' · ' : ''; var sp = document.createElement('span'); sp.className = 'dp-qd'; sp.textContent = qLabel(d); b.appendChild(sp);
        b.addEventListener('click', function () { pick(b.dataset.d); ev('date_quick'); });
        qd.appendChild(b);
      });
      btn.parentNode.insertBefore(qd, btn);
      var cut = document.createElement('p'); cut.className = 'dp-cut';
      if (sao) cut.textContent = X(L, 'Siempre hay cupo: puedes reservar hasta las 4:00 AM (hora de Punta Cana) del mismo día del tour.', 'Always space available: book until 4:00 AM Punta Cana time on the day of the tour.');
      else if (!lateQ) cut.textContent = X(L, '¿Para mañana? Reserva antes de las 10:00 PM (hora de Punta Cana).', 'For tomorrow? Book before 10:00 PM Punta Cana time.');
      else { cut.textContent = X(L, '¿Lo necesitas para mañana?', 'Need it for tomorrow?') + ' '; var ca = document.createElement('a');
        ca.href = waLink(X(L, 'Hola, quiero saber si hay cupo para mañana', 'Hi, is there space for tomorrow?')); ca.target = '_blank'; ca.rel = 'noopener';
        ca.textContent = X(L, 'Escríbenos y lo consultamos con el operador', 'Message us and we\u2019ll check with the operator'); cut.appendChild(ca); }
      btn.parentNode.insertBefore(cut, btn.nextSibling);
    }
    // 15-dic (Clarity: clics muertos en el calendario de Catalina): tocar un día no disponible ya no es un toque muerto.
    // Día pasado → "ya pasó"; hoy u otro día cerrado → WhatsApp con la fecha escrita. Medir 22-dic: evento dp_off.
    function offNote(s) {
      var p = s.split('-'), d = new Date(+p[0], +p[1] - 1, +p[2]), rd = new Date(Date.now() - 4 * 3600 * 1000), today = new Date(rd.getUTCFullYear(), rd.getUTCMonth(), rd.getUTCDate());
      var n = $('.dp-xn', pop); if (!n) { n = document.createElement('p'); n.className = 'dp-xn'; n.setAttribute('role', 'status'); var g = $('.dp-g', pop); g.parentNode.insertBefore(n, g.nextSibling); }
      n.textContent = '';
      if (d < today) { n.textContent = X(L, 'Esa fecha ya pasó. Elige otra.', 'That date has passed. Pick another one.'); ev('dp_off_past'); return; }
      n.appendChild(document.createTextNode(X(L, 'Esa fecha no se puede reservar en línea.', 'That date can\u2019t be booked online.') + ' '));
      var a = document.createElement('a'); a.target = '_blank'; a.rel = 'noopener';
      a.href = waLink(X(L, 'Hola, quiero saber si hay cupo para ', 'Hi, is there space for ') + (root.closest('[data-tour-l]') ? root.closest('[data-tour-l]').dataset.tourL + ' · ' : '') + fLong.format(d));
      a.textContent = X(L, 'Escríbenos por WhatsApp y lo consultamos', 'Message us on WhatsApp and we\u2019ll check');
      a.addEventListener('click', function () { ev('dp_off_wa'); }); n.appendChild(a); ev('dp_off');
    }
    function moveFocus(days) { var n = new Date(focusDay); n.setDate(n.getDate() + days); if (n < min || n > max) return; focusDay = n;
      if (n.getMonth() !== view.getMonth() || n.getFullYear() !== view.getFullYear()) view = new Date(n.getFullYear(), n.getMonth(), 1);
      render(); var f = $('.dp-d[data-d="' + iso(n) + '"]', pop); if (f) f.focus(); }
    btn.addEventListener('click', function () { pop.hidden ? open() : close(true); });
    pop.addEventListener('click', function (e) {
      e.stopPropagation();
      var t = e.target.closest('button'); if (!t || t.disabled) return;
      if (t.dataset.nav) { view = new Date(view.getFullYear(), view.getMonth() + (+t.dataset.nav), 1); focusDay = new Date(Math.max(min, view)); render(); var f = $('.dp-nav[data-nav="' + t.dataset.nav + '"]', pop); if (f && !f.disabled) f.focus(); return; }
      if (t.classList.contains('dp-x')) { offNote(t.dataset.d); return; }
      if (t.dataset.d) pick(t.dataset.d);
    });
    pop.addEventListener('keydown', function (e) {
      var k = e.key;
      if (k === 'Escape') { e.preventDefault(); close(true); return; }
      if (!e.target.classList.contains('dp-d')) return;
      var mv = { ArrowLeft: -1, ArrowRight: 1, ArrowUp: -7, ArrowDown: 7 }[k];
      if (mv) { e.preventDefault(); focusDay = new Date(e.target.dataset.d.replace(/-/g, '/')); moveFocus(mv); }
    });
    document.addEventListener('click', function (e) { if (e.target.isConnected && !root.contains(e.target)) close(false); });
    return { el: btn, input: input, pick: pick, first: iso(nextSale(tn, isSam && min.getDay() === 0 ? new Date(min.getFullYear(), min.getMonth(), min.getDate() + 1) : min)) };
  }

  // pista concreta por campo cuando falla la validación del paso 2 (4-dic)
  var HINT = {
    email: { es: 'Escribe un correo como nombre@gmail.com', en: 'Enter an email like name@gmail.com', fr: 'Saisissez un e-mail comme nom@gmail.com', pt: 'Digite um e-mail como nome@gmail.com', de: 'Geben Sie eine E-Mail wie name@gmail.com ein', it: 'Inserisci un’e-mail come nome@gmail.com', pl: 'Wpisz e-mail, np. imie@gmail.com' },
    hotel: { es: 'Escribe el nombre de tu hotel (por ejemplo, Riu Palace Bávaro) o elígelo de la lista', en: 'Type your hotel name (for example, Riu Palace Bávaro) or pick it from the list', fr: 'Saisissez le nom de votre hôtel (par ex. Riu Palace Bávaro) ou choisissez-le dans la liste', pt: 'Digite o nome do seu hotel (por exemplo, Riu Palace Bávaro) ou escolha na lista', de: 'Geben Sie Ihr Hotel ein (z. B. Riu Palace Bávaro) oder wählen Sie es aus der Liste', it: 'Scrivi il nome del tuo hotel (ad es. Riu Palace Bávaro) o sceglilo dall’elenco', pl: 'Wpisz nazwę hotelu (np. Riu Palace Bávaro) lub wybierz ją z listy' },
    near: { es: 'Escribe tu dirección o un lugar conocido cerca', en: 'Type your address or a known place nearby', fr: 'Saisissez votre adresse ou un lieu connu à proximité', pt: 'Digite seu endereço ou um lugar conhecido perto', de: 'Geben Sie Ihre Adresse oder einen bekannten Ort in der Nähe ein', it: 'Scrivi il tuo indirizzo o un luogo noto vicino', pl: 'Wpisz adres lub znane miejsce w pobliżu' }
  };
  function fldHint(i, L) { var h = HINT[i.name]; return h ? (h[lg(L)] || h.en) : ''; }
  function showHint(i, t) {
    var h = i._hint;
    if (!h) { h = document.createElement('p'); h.className = 'msg fld-msg'; h.setAttribute('role', 'alert'); var at = i.closest('.fld') || i; at.parentNode.insertBefore(h, at.nextSibling); i._hint = h; }
    h.textContent = t; h.hidden = false;
  }

  function setup(form) {
    var L = lg(form.dataset.lang), T = S[L];
    var adult = parseFloat(form.dataset.adult) || 0, child = parseFloat(form.dataset.child) || 0, mode = form.dataset.mode;
    var a = $('[name=adults]', form), c = $('[name=children]', form);
    var pay = $('.pay', form), chat = $('.chat', form), msg = $('.msg', form);
    var dpRoot = $('.dp', form), dp = dpRoot ? picker(dpRoot, L, function () { refresh(); }) : null, date = dp ? dp.input : null;
    form._dp = dp; // 8-dic: "Retoma tu reserva" pone la fecha guardada

    function clamp(inp) { var v = parseInt(inp.value, 10), mn = +inp.min, mx = +inp.max; if (isNaN(v)) v = mn; inp.value = Math.max(mn, Math.min(mx, v)); }
    // Uvero Alto / Cap Cana hotels: Saona, Catalina, Santo Domingo cost $85 / $42.50 and need 4+ people (same rule as Make)
    function zoneHot() { var hi = $('[name=hotel]', form), r = $('input[value=nohotel]', form);
      return PK_GROUP[form.dataset.slug] === 'isl' && !!hi && !(r && r.checked) && ZONE85.test(normH(hi.value)); }
    // Saona VIP (30-nov): $120/$60 fijo; desde Uvero Alto / Cap Cana se reserva por WhatsApp (Make 6697046 rechaza VIP en esa zona)
    var vip = !!form.dataset.vip;
    function zone85() { return !vip && zoneHot(); }
    // uvZone = hotel de Uvero en Saona/VIP; uvSaona = además 2–3 personas (paga +$15). 4+ personas: clásica $85; VIP $135 / $75 también con 4+ (Carlos 24-dic 6:59 PM).
    function uvZone() { return (uvSlug(form.dataset.slug) || vip) && zoneHot() && zUv(hv0()); }
    function uvSaona() { return uvZone() && (vip || pax() < 4); }
    function mcZone() { return !vip && form.dataset.slug === 'saona-island' && zoneHot() && zMc(hv0()); }
    function mcSaona() { return mcZone() && pax() < 4; }
    form._mc = function () { return mcSaona(); };
    function vipZone() { return vip && zoneHot() && !uvZone(); }
    function pax() { return (a ? +a.value : 0) + (c ? +c.value : 0); }
    function hv0() { var hi = $('[name=hotel]', form); return hi ? hi.value : ''; }
    function zLow() { return (zone85() || uvZone()) && !mcSaona() && pax() < zMin(hv0()); }
    // HOTEL ANTES DEL PRECIO (Carlos 11-dic-2026): Saona/Catalina/Sto Dgo cuestan distinto por zona (Punta Cana/Bávaro $75, Uvero Alto/
    // Cap Cana $85, Macao tarifa aparte). Sin un hotel que la ruta conozca no se cobra $75 a ciegas: se reserva por WhatsApp.
    // '' = se puede pagar aquí · 'macao' = Macao (Dreams Macao) · 'unknown' = hotel o punto cercano que la ruta no ubica.
    function zonaWa() {
      if (PK_GROUP[form.dataset.slug] !== 'isl' || mode !== 'pay') return '';
      var hi = $('[name=hotel]', form), r = $('input[value=nohotel]', form), mt = $('input[value=meet]', form), ni = $('[name=near]', form);
      var no = !!(r && r.checked), v = no ? (mt && mt.checked ? '' : (ni ? ni.value : '')) : (hi ? hi.value : '');
      if (String(v).trim().length < 3) return '';
      if (!no && zoneHot()) return '';
      if (/ macao /.test(normH(v)) && !NORMAL_RX.test(normH(v))) return 'macao';
      // 15-dic Carlos "vendemos y luego averiguamos": hotel que la ruta no ubica = se cobra precio Punta Cana/Bávaro y la recogida se
      // confirma después del pago (antes iba a WhatsApp y frenaba el pago; la prueba diaria web→Stripe fallaba desde el 12-dic).
      return '';
    }
    function zonaWaText() {
      var hi = $('[name=hotel]', form), r = $('input[value=nohotel]', form), ni = $('[name=near]', form);
      var v = r && r.checked ? (ni ? ni.value.trim() : '') : (hi ? hi.value.trim() : '');
      return waText().replace(/\.$/, '') + (v ? '. Hotel: ' + v : '') + '.';
    }
    // Mismo texto que llega a Make como "hotel": hotel escrito, o "cerca de: X" si no tiene hotel (Make también cobra $75 ahí).
    function zoneFar() { if (!farSlug(form.dataset.slug)) return false; var hi = $('[name=hotel]', form), r = $('input[value=nohotel]', form), mt = $('input[value=meet]', form), ni = $('[name=near]', form), hl = $('[name=hotel_later]', form);
      var v = r && r.checked ? (mt && mt.checked ? '' : (ni ? ni.value : '')) : (hl && hl.checked ? '' : (hi ? hi.value : '')); return farHot(form.dataset.slug, v); }
    form._far = zoneFar;
    function total() { if (veh && veh.length) return vTotal(); if (zoneFar()) return ofR2((a ? +a.value : 0) * 75 * (ofSlug(form.dataset.slug) ? OF : 1) + (c ? +c.value : 0) * 37.5 * (ofSlug(form.dataset.slug) ? OF : 1)); if (mcSaona()) return mcTotal(form.dataset.slug, hv0(), a ? +a.value : 0, c ? +c.value : 0); if (uvSaona()) return (a ? +a.value : 0) * (vip ? 135 : 90) + (c ? +c.value : 0) * (vip ? 75 : 52.5); var z = zone85(), zf = ofSlug(form.dataset.slug) ? OF : 1; return ofR2((a ? +a.value : 0) * (z ? 85 * zf : adult) + (c ? +c.value : 0) * (z ? 42.5 * zf : child)); }
    // product options (dolphin programs, buggy vehicles, private boat sizes): pick one, price and WhatsApp text follow it
    var opts = null, optI = 0;
    try { opts = form.dataset.opts ? JSON.parse(form.dataset.opts) : null; } catch (e) { opts = null; }
    if (opts && opts.length) {
      var top = $('.bk-top', form), ob = document.createElement('div');
      ob.className = 'fld bk-opts';
      ob.innerHTML = '<span class="lbl">' + (form.dataset.optsLbl || (X(L, 'Elige una opción', 'Choose an option'))) + '</span><div class="opt-l" role="radiogroup"></div>';
      opts.forEach(function (o, i) {
        var lb = document.createElement('label');
        lb.innerHTML = '<input type="radio" name="' + form.id + '-opt" value="' + i + '"' + (i === 0 ? ' checked' : '') + '><span class="opt-c"><b class="opt-n"></b><b class="opt-p"></b><span class="opt-d"></span></span>';
        $('.opt-n', lb).textContent = o.n; $('.opt-d', lb).textContent = o.d || ''; $('.opt-p', lb).textContent = money(o.p);
        $('.opt-l', ob).appendChild(lb);
      });
      top.parentNode.insertBefore(ob, top.nextSibling);
      var kids = $('.bk-kids', form); if (kids && form.dataset.optsNote) kids.textContent = form.dataset.optsNote; else if (kids) kids.hidden = true;
      var showOpt = function () {
        var o = opts[optI], pb = $('.bk-price', form); if (!pb) return;
        var fr = $('.bk-from', pb); if (fr) fr.hidden = true;
        $('b', pb).textContent = money(o.p); $('span:last-child', pb).textContent = o.u || o.n;
      };
      $$('input', ob).forEach(function (r) { r.addEventListener('change', function () { optI = +r.value; showOpt(); refresh(); syncSun(); ev('option_pick'); }); });
      showOpt();
    }

    // vehicle planner (buggy / ATV): how the group splits into vehicles; price = sum of vehicles
    var veh = null, vt = 0, vc = [], vAuto = true;
    try { veh = form.dataset.veh ? JSON.parse(form.dataset.veh) : null; } catch (e) { veh = null; }
    var VT = L === 'es' ? { type: 'Vehículo', how: '¿Cómo se reparten?', seat: ' asiento', seats: ' asientos', ok: 'Listo: {p} personas en {s} asientos.', short: 'Faltan {n} asiento(s) para {p} personas. Agrega un vehículo.', extra: 'Sobra(n) {n} asiento(s): pagas el vehículo completo.', none: 'Elige al menos un vehículo.', ppl: ' para {a} persona(s)', dep: '. Salida ', pk: ' (recogida {t})' }
                       : { type: 'Vehicle', how: 'How do you split up?', seat: ' seat', seats: ' seats', ok: 'All set: {p} people in {s} seats.', short: '{n} seat(s) missing for {p} people. Add a vehicle.', extra: '{n} empty seat(s): you pay for the whole vehicle.', none: 'Choose at least one vehicle.', ppl: ' for {a} people', dep: '. Departure ', pk: ' (pickup {t})' };
    VT = {"fr": {"type": "Véhicule", "how": "Comment vous répartissez-vous ?", "seat": " place", "seats": " places", "ok": "C’est bon : {p} personnes sur {s} places.", "short": "Il manque {n} place(s) pour {p} personnes. Ajoutez un véhicule.", "extra": "{n} place(s) vide(s) : vous payez le véhicule entier.", "none": "Choisissez au moins un véhicule.", "ppl": " pour {a} personne(s)", "dep": ". Départ ", "pk": " (prise en charge {t})"}, "pt": {"type": "Veículo", "how": "Como o grupo se divide?", "seat": " lugar", "seats": " lugares", "ok": "Pronto: {p} pessoas em {s} lugares.", "short": "Faltam {n} lugar(es) para {p} pessoas. Adicione um veículo.", "extra": "Sobra(m) {n} lugar(es): você paga o veículo inteiro.", "none": "Escolha pelo menos um veículo.", "ppl": " para {a} pessoa(s)", "dep": ". Saída ", "pk": " (busca {t})"}, "de": {"type": "Fahrzeug", "how": "Wie teilen Sie sich auf?", "seat": " Sitz", "seats": " Sitze", "ok": "Passt: {p} Personen auf {s} Sitzen.", "short": "Es fehlen {n} Sitz(e) für {p} Personen. Fügen Sie ein Fahrzeug hinzu.", "extra": "{n} Sitz(e) frei: Sie zahlen das ganze Fahrzeug.", "none": "Wählen Sie mindestens ein Fahrzeug.", "ppl": " für {a} Person(en)", "dep": ". Abfahrt ", "pk": " (Abholung {t})"}, "it": {"type": "Veicolo", "how": "Come vi dividete?", "seat": " posto", "seats": " posti", "ok": "Perfetto: {p} persone su {s} posti.", "short": "Mancano {n} posto/i per {p} persone. Aggiungi un veicolo.", "extra": "{n} posto/i vuoto/i: paghi il veicolo intero.", "none": "Scegli almeno un veicolo.", "ppl": " per {a} persona/e", "dep": ". Partenza ", "pk": " (prelievo {t})"}, "pl": {"type": "Pojazd", "how": "Jak się dzielicie?", "seat": " miejsce", "seats": " miejsca", "ok": "Gotowe: {p} osób na {s} miejscach.", "short": "Brakuje {n} miejsc dla {p} osób. Dodaj pojazd.", "extra": "Wolne miejsca: {n}. Płacisz za cały pojazd.", "none": "Wybierz co najmniej jeden pojazd.", "ppl": " dla {a} os.", "dep": ". Wyjazd ", "pk": " (odbiór {t})"}}[lg(L)] || VT;
    function vSeats() { return veh[vt].v.reduce(function (s, o, i) { return s + o.s * (vc[i] || 0); }, 0); }
    function vTotal() { return veh[vt].v.reduce(function (s, o, i) { return s + o.p * (vc[i] || 0); }, 0); }
    function vText() { return veh[vt].v.map(function (o, i) { return vc[i] ? vc[i] + ' × ' + o.n : ''; }).filter(Boolean).join(' + '); }
    // cheapest split that seats everyone exactly; ties go to fewer vehicles
    function vSuggest(p) {
      var v = veh[vt].v, best = [{ c: 0, n: 0, k: [] }];
      for (var x = 1; x <= p; x++) { best[x] = null;
        v.forEach(function (o, i) { var b = best[x - o.s]; if (x - o.s < 0 || !b) return;
          var c = b.c + o.p, n = b.n + 1; if (!best[x] || c < best[x].c || (c === best[x].c && n < best[x].n)) { var k = b.k.slice(); k[i] = (k[i] || 0) + 1; best[x] = { c: c, n: n, k: k }; } }); }
      vc = v.map(function (o, i) { return (best[p] && best[p].k[i]) || 0; });
    }
    if (veh && veh.length) {
      var vtop = $('.bk-top', form), vb = document.createElement('div');
      vb.className = 'bk-veh';
      vb.innerHTML = (veh.length > 1 ? '<div class="fld"><span class="lbl">' + VT.type + '</span><div class="seg" role="radiogroup"></div></div>' : '') +
        '<div class="fld"><span class="lbl">' + VT.how + '</span><div class="veh-l"></div></div><p class="veh-st" aria-live="polite"></p>';
      if (veh.length > 1) veh.forEach(function (t, i) { var lb = document.createElement('label');
        lb.innerHTML = '<input type="radio" name="' + form.id + '-vt" value="' + i + '"' + (i === 0 ? ' checked' : '') + '><span></span>';
        $('span', lb).textContent = t.n; $('.seg', vb).appendChild(lb); });
      // after date + people, so people are chosen first
      var r2 = $('.row2', form); (r2 || vtop).parentNode.insertBefore(vb, (r2 || vtop).nextSibling);
      var kidsV = $('.bk-kids', form); if (kidsV) { if (form.dataset.vehNote) kidsV.textContent = form.dataset.vehNote; else kidsV.hidden = true; }
      var drawV = function () {
        var l = $('.veh-l', vb); l.innerHTML = '';
        veh[vt].v.forEach(function (o, i) {
          var row = document.createElement('div'); row.className = 'veh-r';
          row.innerHTML = '<span class="veh-n"><b></b><small></small></span><div class="step" role="group"><button type="button" class="vb" data-d="-1">−</button><output></output><button type="button" class="vb" data-d="1">+</button></div>';
          $('b', row).textContent = o.n; $('small', row).textContent = o.s + (o.s > 1 ? VT.seats : VT.seat) + ' · ' + money(o.p);
          $('.step', row).setAttribute('aria-label', o.n);
          $$('.vb', row)[0].setAttribute('aria-label', (X(L, 'Quitar ', 'Remove ')) + o.n);
          $$('.vb', row)[1].setAttribute('aria-label', (X(L, 'Agregar ', 'Add ')) + o.n);
          $('output', row).textContent = vc[i] || 0;
          $$('.vb', row).forEach(function (b) { b.addEventListener('click', function () { vAuto = false; vc[i] = Math.max(0, Math.min(15, (vc[i] || 0) + (+b.dataset.d))); $('output', row).textContent = vc[i]; showV(); refresh(); ev('vehicle_edit'); }); });
          l.appendChild(row);
        });
      };
      var showV = function () {
        var p = a ? +a.value : 1, s = vSeats(), st = $('.veh-st', vb), pb = $('.bk-price', form);
        st.className = 'veh-st' + (s < p || !s ? ' bad' : '');
        st.textContent = !s ? VT.none : s < p ? VT.short.replace('{n}', p - s).replace('{p}', p) : s > p ? VT.extra.replace('{n}', s - p) : VT.ok.replace('{p}', p).replace('{s}', s);
        if (pb) { var fr = $('.bk-from', pb); if (fr) fr.hidden = true; $('b', pb).textContent = money(vTotal()); $('span:last-child', pb).textContent = veh[vt].n + (vText() ? ' · ' + vText() : ''); }
      };
      $$('input[name="' + form.id + '-vt"]', vb).forEach(function (r) { r.addEventListener('change', function () { vt = +r.value; vSuggest(a ? +a.value : 1); vAuto = true; drawV(); showV(); refresh(); ev('vehicle_type'); }); });
      var resync = function () { vSuggest(a ? +a.value : 1); vAuto = true; drawV(); showV(); };
      if (a) a.addEventListener('change', resync);
      $$('.sb', form).forEach(function (b) { b.addEventListener('click', function () { setTimeout(function () { resync(); refresh(); }, 0); }); });
      resync();
      form._vehBad = function () { var p = a ? +a.value : 1, s = vSeats(); return !s || s < p ? $('.veh-st', vb).textContent : ''; };
    }
    function waText() {
      var vs = veh && veh.length ? veh[vt].n + (vText() ? ': ' + vText() + ' = ' + money(vTotal()) : '') : '';
      var t = T.wa_msg.replace('{tour}', form.dataset.tourL + (opts && opts.length ? ' (' + opts[optI].n + ')' : vs ? ' (' + vs + ')' : ''));
      if (date && date.value) t += T.wa_on.replace('{d}', fmtDate(date.value, L));
      if (a) t += vs ? VT.ppl.replace('{a}', a.value) : T.wa_for.replace('{a}', a.value);
      if (c && +c.value > 0) t += T.wa_kids.replace('{c}', c.value) + KR(c);
      var ib = $('[name=infants]', form); if (ib && +ib.value > 0) t += ' + ' + bbWord(L, ib.value) + (BB[lg(L)] || BB.en)[1];
      if (mode !== 'pay' && PK_SHIFTS[PK_GROUP[form.dataset.slug]]) t += (X(L, '. Salida ', '. Departure ')) + shLabs(PK_GROUP[form.dataset.slug], L)[shiftIdx | 0];
      var hv = mode !== 'pay' && $('[name=hotel]', form) ? $('[name=hotel]', form).value.trim() : '';
      if (hv) { var ct = curTime(); t += '. Hotel: ' + hv + (ct ? (X(L, ' (recogida ', ' (pickup ')) + ct.split(' · ')[0] + ')' : ''); }
      return t + '.';
    }
    // 23-dic: las salidas que ese día o ese grupo no puede tomar se apagan solas (antes el aviso salía al tocar pagar y frenaba la compra):
    // Party Boat 11:30 AM solo lun/mié/vie; snorkel 3:00 PM solo adultos. Prueba: tools/check_salidas_y_buggy_23dic.js
    function syncShift() {
      if (grp === 'pb' && pkTime) syncSun();
      if (grp !== 'pb' && grp !== 'snk') return;
      var rs = $$('.pk-shift input', form); if (rs.length < 2) return;
      var dv = date && /^\d{4}-\d{2}-\d{2}$/.test(date.value) ? new Date(date.value + 'T12:00:00').getDay() : -1;
      var no = grp === 'pb' ? (dv >= 0 && [1, 3, 5].indexOf(dv) < 0 ? 0 : -1) : (c && +c.value > 0 ? 1 : -1);
      rs.forEach(function (x, i) { x.disabled = i === no; });
      if (no >= 0 && (shiftIdx | 0) === no) { shiftIdx = 1 - no; rs[shiftIdx].checked = true; if (typeof showTime === 'function') showTime(); }
    }
    function refresh() {
      syncShift();
      var zw = zonaWa();
      if (pay) pay.textContent = zw === 'macao' ? X(L, 'Desde Macao: precio por WhatsApp', 'From Macao: price on WhatsApp') : zw ? X(L, 'Confirmar mi hotel por WhatsApp', 'Confirm my hotel on WhatsApp') : vipZone() ? X(L, 'Cap Cana y Macao: VIP por WhatsApp', 'Cap Cana and Macao: VIP on WhatsApp') : zLow() ? (zCap(hv0()) ? X(L, 'Mínimo 4 personas desde tu hotel · Reservar por WhatsApp', 'Min. 4 people from your hotel · Book on WhatsApp') : X(L, 'Mínimo 2 personas desde tu hotel · Reservar por WhatsApp', 'Min. 2 people from your hotel · Book on WhatsApp')) : T.book_total.replace('{t}', money(total()));
      var zn = $('.bk-zone-msg', form), z = zone85() || uvZone();
      if (z && !zn && pay) { zn = document.createElement('p'); zn.className = 'bk-zone-msg'; zn.setAttribute('aria-live', 'polite'); payAnc(pay).parentNode.insertBefore(zn, payAnc(pay)); }
      if (zn) { zn.hidden = !z; zn.textContent = z ? (mcZone() ? X(L, 'Hoteles de Macao: Saona $75 por adulto / $37.50 por niño + $60 de transporte por reserva ($30 ida y $30 vuelta) para 1 a 3 personas; 4 o más: $85 / $42.50 sin cargo de transporte. Recogida directa en tu hotel.', 'Macao hotels: Saona $75 per adult / $37.50 per child + $60 transport per booking ($30 each way) for 1 to 3 people; 4 or more: $85 / $42.50 with no transport charge. Direct pickup at your hotel.') : uvZone() ? (vip ? X(L, 'Hoteles de Uvero Alto: Saona VIP $135 por adulto / $75 por niño desde 2 personas (incluye el transporte desde tu zona). Recogida directa en tu hotel.', 'Uvero Alto hotels: Saona VIP $135 per adult / $75 per child from 2 people (transport from your area included). Direct pickup at your hotel.') : X(L, 'Hoteles de Uvero Alto: Saona $90 por adulto / $52.50 por niño para 2 o 3 personas (incluye el transporte desde tu zona); 4 o más: $85 / $42.50. Recogida directa en tu hotel.', 'Uvero Alto hotels: Saona $90 per adult / $52.50 per child for 2 or 3 people (transport from your area included); 4 or more: $85 / $42.50. Direct pickup at your hotel.')) : zCap(hv0()) ? X(L, 'Hoteles de Cap Cana: $85 por adulto / $42.50 por niño, recogida directa en tu hotel, mínimo 4 personas.', 'Cap Cana hotels: $85 per adult / $42.50 per child, direct pickup at your hotel, minimum 4 people.') : X(L, 'Hoteles de Macao y Uvero Alto: $85 por adulto / $42.50 por niño, recogida directa en tu hotel, desde 2 personas.', 'Macao and Uvero Alto hotels: $85 per adult / $42.50 per child, direct pickup at your hotel, from 2 people.')) : ''; }
      if (chat) chat.href = waLink(waText());
    }
    var pkN = $('.pk-n', form), pkH = $('.pk-h', form), hotelIn = $('[name=hotel]', form), nearIn = $('[name=near]', form), nearBox = $('.pk-near', form);
    // "I don't know my hotel yet": many customers book weeks ahead and leave at the hotel field (Clarity 12-nov)
    var HL = { es: ['Aún no sé mi hotel. Te escribimos antes del tour para la hora de recogida.', 'Hotel por confirmar'], en: ['I don’t know my hotel yet. We’ll message you before the tour with your pickup time.', 'Hotel to be confirmed'], fr: ['Je ne connais pas encore mon hôtel. Nous vous écrirons avant l’excursion pour l’heure de prise en charge.', 'Hôtel à confirmer'], pt: ['Ainda não sei meu hotel. Escrevemos antes do passeio com o horário de busca.', 'Hotel a confirmar'], de: ['Ich kenne mein Hotel noch nicht. Wir schreiben Ihnen vor dem Ausflug die Abholzeit.', 'Hotel wird noch bestätigt'], it: ['Non so ancora il mio hotel. Ti scriviamo prima dell’escursione con l’orario di prelievo.', 'Hotel da confermare'], pl: ['Nie znam jeszcze hotelu. Napiszemy przed wycieczką z godziną odbioru.', 'Hotel do potwierdzenia'] }[lg(form.dataset.lang)];
    var hLater = null;
    // Carlos 11-dic: en Saona/Catalina/Sto Dgo el precio depende de la zona → sin "aún no sé mi hotel" (el hotel va antes de pagar).
    if (pkH && hotelIn && mode === 'pay' && PK_GROUP[form.dataset.slug] !== 'isl') {
      var hl = document.createElement('label'); hl.className = 'opt pk-later'; hl.style.marginTop = '.5rem'; hl.style.fontSize = '.92rem';
      hl.innerHTML = '<input type="checkbox" name="hotel_later"><span></span>'; hl.lastChild.textContent = HL[0];
      pkH.appendChild(hl); hLater = hl.firstChild;
      function hlVis() { if (!hLater.checked) hl.hidden = hotelIn.value.trim().length >= 3; } ['input', 'change'].forEach(function (k) { hotelIn.addEventListener(k, hlVis); }); hlVis();
      hLater.addEventListener('change', function () { hotelIn.disabled = hLater.checked; if (hLater.checked) { hotelIn.value = ''; hotelIn.setAttribute('aria-invalid', 'false'); ev('hotel_later'); } syncPk(); refresh(); });
    }
    function later() { return !!(hLater && hLater.checked); }
    function pkMode() { var r = $('input[value=nohotel]', form); return r && r.checked ? 'nohotel' : 'hotel'; }
    function nhMode() { var r = $('input[value=meet]', form); return r && r.checked ? 'meet' : 'near'; }
    function syncPk() {
      if (!pkN) return;
      var no = pkMode() === 'nohotel', near = nhMode() === 'near';
      pkN.hidden = !no; pkH.hidden = no; hotelIn.required = !no && !later(); nearIn.required = no && near; nearBox.hidden = !(no && near);
    }
    $$('input[type=radio]', form).forEach(function (r) { r.addEventListener('change', function () { syncPk(); refresh(); }); });
    syncPk();
    function pickupValue() {
      var hv0 = later() ? HL[1] : hotelIn.value.trim();
      if (grp === 'bg') return (pkMode() === 'hotel' ? hv0 : (nhMode() === 'meet' ? T.pk_val_meet : T.pk_val_near + nearIn.value.trim())) + ' · Tour ' + PK_SHIFTS.bg.en[shiftIdx | 0];
      if (grp === 'dlf') return (pkMode() === 'hotel' ? hv0 : (nhMode() === 'meet' ? T.pk_val_meet : T.pk_val_near + nearIn.value.trim())) + ' · Turno ' + PK_SHIFTS.dlf.es[shiftIdx | 0];
      if (pkMode() === 'hotel') return hv0 + (sunset() ? ' · SUNSET 4-6 PM' : '');
      return (nhMode() === 'meet' ? T.pk_val_meet : T.pk_val_near + nearIn.value.trim()) + (sunset() ? ' · SUNSET 4-6 PM' : '');
    }
    // departure choice (Party Boat / Snorkel / Horseback) + pickup time shown before paying
    var slug = form.dataset.slug, grp = PK_GROUP[slug], shiftIdx = 0, pkTime = null;
    if (grp && hotelIn) {
      var pkSel = $('.pk-sel', form) || hotelIn.closest('.fld');
      if (PK_SHIFTS[grp] && pkSel) {
        var labs = shLabs(grp, L), sh = document.createElement('div');
        sh.className = 'fld pk-shift';
        sh.innerHTML = '<span class="lbl">' + (X(L, 'Salida', 'Departure')) + '</span><div class="seg' + (labs.length === 3 ? ' seg3' : labs.length > 2 ? ' seg4' : '') + '" role="radiogroup"></div>';
        labs.forEach(function (t, i) {
          var lb = document.createElement('label');
          lb.innerHTML = '<input type="radio" name="' + form.id + '-shift" value="' + i + '"' + (i === 0 ? ' checked' : '') + '><span></span>';
          $('span', lb).textContent = t; $('.seg', sh).appendChild(lb);
        });
        pkSel.parentNode.insertBefore(sh, pkSel); syncShift();
        $$('input', sh).forEach(function (r) { r.addEventListener('change', function () { shiftIdx = +r.value; showTime(); refresh(); }); });
      }
      pkTime = document.createElement('p'); pkTime.className = 'pk-time'; pkTime.setAttribute('aria-live', 'polite'); pkTime.hidden = true;
      hotelIn.parentNode.appendChild(pkTime);
    }
    function sunset() { return !!(opts && opts.length && opts[optI].k === 'sunset'); }
    // 1-ene-2027, Party Boat: cerrado a ventas nuevas (31-dic, ver noSale). Por si la fecha llegara de otra vía, no se enseña ni se manda ninguna hora (Make guarda POR CONFIRMAR)
    function pbEne() { return grp === 'pb' && !!date && date.value === '2027-01-01'; }
    // Delfines (Carlos 27-dic: se vende y luego se confirma con el parque): la hora de la tabla se enseña como aproximada y no se manda (Make guarda POR CONFIRMAR)
    function curTime() { return grp && grp !== 'dlf' && !pbEne() && pkMode() === 'hotel' && !sunset() ? pickupTime(slug, hotelIn.value, shiftIdx) : ''; }
    function syncSun() { var s = $('.pk-shift', form), st1 = !!$('.bk-next', form) && !form.classList.contains('st2'); if (s) s.hidden = sunset() || st1 || pbEne(); if (typeof showTime === 'function') showTime(); }
    form._syncSun = syncSun;
    form._sunset = sunset;
    form._hotelOk = function () { return !!grp && !!hotelIn && !hotelIn.disabled && pkMode() === 'hotel' && [0, 1, 2, 3].some(function (i) { return !!pickupTime(slug, hotelIn.value.trim(), i); }); };
    function showTime() {
      if (!pkTime) return;
      if (pbEne()) { pkTime.textContent = X(L, 'El 1 de enero te confirmamos por WhatsApp la hora del barco y la recogida.', 'On January 1 we confirm the boat time and your pickup on WhatsApp.'); pkTime.hidden = false; return; }
      var t = curTime(), v = hotelIn.value.trim();
      if (grp === 'dlf' && pkMode() === 'hotel' && pickupTime(slug, v, shiftIdx)) { pkTime.textContent = X(L, 'Recogida aproximada en tu hotel: ', 'Approximate pickup at your hotel: ') + pickupTime(slug, v, shiftIdx) + X(L, '. Te confirmamos la hora exacta después del pago.', '. We confirm the exact time after you pay.'); pkTime.hidden = false; return; }
      if (!t && grp === 'dlf' && pkMode() === 'hotel' && (shiftIdx | 0) !== 1 && pickupTime(slug, v, 1)) { pkTime.textContent = X(L, 'Desde tu hotel solo hay salida de media mañana. Elige "Media mañana".', 'From your hotel there is only the mid-morning departure. Choose "Mid-morning".'); pkTime.hidden = false; return; }
      if (t) { pkTime.textContent = '✓ ' + (X(L, 'Recogida en tu hotel: ', 'Pickup at your hotel: ')) + t + (X(L, ' (te lo confirmamos por WhatsApp el día antes)', ' (we confirm on WhatsApp the day before)')); pkTime.hidden = false; }
      else if (v.length >= 3 || sunset()) { pkTime.textContent = sunset() ? (X(L, 'Paseo al atardecer de 4:00 a 6:00 PM. Te confirmamos la hora de recogida en tu hotel por WhatsApp.', 'Sunset ride from 4:00 to 6:00 PM. We confirm your hotel pickup time on WhatsApp.')) : (X(L, 'Te confirmamos la hora de recogida por WhatsApp.', 'We confirm your pickup time on WhatsApp.')); pkTime.hidden = false; }
      else pkTime.hidden = true;
    }
    if (hotelIn && !hotelIn.value && mode === 'pay') { var shp = savedHotel(); if (shp) { hotelIn.value = shp; ev('hotel_prefill'); setTimeout(function () { try { hotelIn.dispatchEvent(new Event('change')); } catch (e) {} }, 0); } }
    if (hotelIn) ['input', 'change'].forEach(function (k) { hotelIn.addEventListener(k, refresh); });
    if (nearIn) ['input', 'change'].forEach(function (k) { nearIn.addEventListener(k, refresh); }); // Carlos 11-dic: zona del punto cercano
    if (pkTime) { ['input', 'change'].forEach(function (k) { hotelIn.addEventListener(k, showTime); }); $$('input[type=radio]', form).forEach(function (r) { r.addEventListener('change', showTime); }); showTime(); }
    syncSun();
    $$('.sb', form).forEach(function (b) {
      b.addEventListener('click', function () { var inp = $('input', b.parentNode); inp.value = (+inp.value || 0) + (+b.dataset.step); clamp(inp); refresh(); });
    });
    [a, c, $('[name=infants]', form)].forEach(function (inp) { if (inp) inp.addEventListener('change', function () { clamp(inp); refresh(); }); });
    refresh();

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (mode !== 'pay') { conv(CV_WA); waLog(form, 'formulario (enviar)'); window.open(waLink(waText()), '_blank', 'noopener'); return; }
      var bad = [];
      $$('input[required]', form).forEach(function (i) {
        if (i.closest('[hidden]')) return;
        var ok = i.checkValidity() && i.value.trim().length >= (i.name === 'name' || i.name === 'hotel' || i.name === 'near' ? 2 : 1);
        if (i.name === 'whatsapp') ok = ok && i.value.replace(/\D/g, '').length >= 8;
        if (i.name === 'email') ok = ok && /^[^\s@]+@[^\s@]+\.[^\s@.]{2,}$/.test(i.value.trim()); // Make exige @ y punto: 'john@gmail' pasaba aquí y Make lo rechazaba (4-dic)
        if (i.name === 'date') ok = ok && i.value >= tomorrow(tourOf(form));
        i.setAttribute('aria-invalid', ok ? 'false' : 'true'); if (!ok) bad.push(i);
      });
      if (date && !(date.value && date.value >= tomorrow(tourOf(form)))) { dp.el.setAttribute('aria-invalid', 'true'); bad.unshift(dp.el); } else if (dp) { dp.el.setAttribute('aria-invalid', 'false'); }
      if (bad.length) {
        var lbE = bad[0].id ? $('label[for="' + bad[0].id + '"]', form) : null, fl = bad[0].closest('.fld'), nm = lbE ? lbE.textContent : (fl && $('.lbl', fl) ? $('.lbl', fl).textContent : '');
        // 4-dic: el aviso iba debajo del botón (fuera de pantalla en móvil, botón fijo). Ahora: pista concreta bajo cada campo + aviso justo encima del botón pagar
        bad.forEach(function (i) { var h = fldHint(i, L); if (h) showHint(i, h); });
        msg.textContent = T.err_fields + (nm ? ' (' + nm.trim() + ')' : ''); msg.hidden = false;
        if (pay && pay.parentNode && msg.nextElementSibling !== payAnc(pay)) payAnc(pay).parentNode.insertBefore(msg, payAnc(pay));
        ev('book_missing_fields'); ev('book_missing_' + (bad[0].name || 'date')); bad[0].focus();
        try { bad[0].scrollIntoView({ block: 'center' }); } catch (x) {}
        return; }
      if (form._vehBad && form._vehBad()) { msg.textContent = form._vehBad(); msg.hidden = false; ev('book_veh_seats'); return; }
      if (grp === 'pb' && (shiftIdx | 0) === 0 && date && /^\d{4}-\d{2}-\d{2}$/.test(date.value) && [1, 3, 5].indexOf(new Date(date.value + 'T12:00:00').getDay()) < 0) { msg.textContent = X(L, 'El barco de las 11:30 AM sale solo lunes, miércoles y viernes. Ese día elige el barco de las 2:30 PM.', 'The 11:30 AM boat runs only on Monday, Wednesday and Friday. For that day, choose the 2:30 PM boat.'); msg.hidden = false; ev('book_pb_am_day'); return; } // proveedora 8-dic
      if (grp === 'snk' && shiftIdx === 1 && c && +c.value > 0) { msg.textContent = X(L, 'El barco de las 3:00 PM es solo para adultos (18+). Con niños, elige el barco familiar de las 12:00 PM.', 'The 3:00 PM boat is adults only (18+). With children, choose the 12:00 PM family boat.'); msg.hidden = false; ev('book_snk_kids_pm'); return; }
      var zw = zonaWa();
      if (zw) { msg.textContent = zw === 'macao' ? X(L, 'Desde hoteles de Macao la tarifa es distinta por la distancia: te la confirmamos por WhatsApp. Te abrimos el chat con tu reserva escrita.', 'From Macao hotels the rate is different because of the distance: we confirm it on WhatsApp. We open the chat with your booking already written.')
          : X(L, 'No encontramos ese hotel en nuestra ruta de recogida y el precio depende de la zona. Confírmanos tu hotel (o tu ubicación de Google Maps) por WhatsApp y te damos el total exacto. Te abrimos el chat con tu reserva escrita.', 'We could not find that hotel on our pickup route, and the price depends on the area. Confirm your hotel (or your Google Maps location) on WhatsApp and we will give you the exact total. We open the chat with your booking already written.');
        msg.hidden = false; ev('book_zone_wa_' + zw); try { window.open(waLink(zonaWaText()), '_blank', 'noopener'); } catch (e) {} return; }
      if (vipZone()) { msg.textContent = X(L, 'Desde hoteles de Cap Cana y Macao la Saona VIP se reserva por WhatsApp. Te abrimos el chat con tu reserva escrita.', 'From Cap Cana and Macao hotels the Saona VIP is booked on WhatsApp. We open the chat with your booking already written.'); msg.hidden = false; ev('book_vip_zone'); try { window.open(waLink(waText()), '_blank', 'noopener'); } catch (e) {} return; }
      if (zLow()) { msg.textContent = zCap(hv0()) ? X(L, 'En hoteles de Cap Cana este tour sale desde 4 personas. Escríbenos por WhatsApp y te ayudamos.', 'From Cap Cana hotels this tour runs with 4 people or more. Message us on WhatsApp and we will help you.') : X(L, 'En hoteles de Uvero Alto este tour sale desde 2 personas. Escríbenos por WhatsApp y te ayudamos.', 'From Uvero Alto hotels this tour runs with 2 people or more. Message us on WhatsApp and we will help you.'); msg.hidden = false; ev(zCap(hv0()) ? 'book_zone_min4' : 'book_zone_min2'); try { window.open(waLink(waText()), '_blank', 'noopener'); } catch (e) {} return; }
      msg.hidden = true;
      cvBookOnce(); ev('book_submit'); fbev('InitiateCheckout');
      var hp = $('[name=website]', form);
      var body = new URLSearchParams({
        tour: form.dataset.tour, slug: form.dataset.slug, date: date.value, adults: a.value, children: c ? c.value : '0', infants: $('[name=infants]', form) ? $('[name=infants]', form).value : '0',
        hotel: pickupValue(), name: $('[name=name]', form) ? $('[name=name]', form).value.trim() : '',
        whatsapp: (function (v) { var d = v.replace(/\D/g, ''); return (d.length === 10 && v.trim().charAt(0) !== '+') ? '1' + d : d; })($('[name=whatsapp]', form) ? $('[name=whatsapp]', form).value : ''), email: $('[name=email]', form).value.trim(),
        lang: L, website: hp ? hp.value : '', pickup_time: curTime(), fuente: SRC, veh: veh && veh.length ? vc.map(function (n) { return n || 0; }).join(',') : ''
      });
      pay.disabled = true; pay.textContent = T.opening;
      var ctl = window.AbortController ? new AbortController() : null, timer = setTimeout(function () { if (ctl) ctl.abort(); }, 25000);
      fetch(/saman/.test(form.dataset.slug || '') ? SAM_HOOK : HOOK, { method: 'POST', body: body, signal: ctl ? ctl.signal : undefined, credentials: 'omit', referrerPolicy: 'strict-origin' })
        .then(function (r) { return r.json(); })
        .then(function (j) {
          clearTimeout(timer);
          if (j && j.ok && typeof j.url === 'string' && j.url.indexOf('https://checkout.stripe.com/') === 0) { ev('stripe_checkout'); window.location.assign(j.url); return; }
          throw new Error('no url');
        })
        .catch(function () {
          clearTimeout(timer); pay.disabled = false; refresh();
          msg.textContent = T.err_pay; msg.hidden = false; ev('book_pay_error'); if (chat) chat.focus();
        });
    });
    $$('input', form).forEach(function (i) { i.addEventListener('input', function () { if (i.getAttribute('aria-invalid') === 'true') i.setAttribute('aria-invalid', 'false'); if (i._hint) i._hint.hidden = true; if (!$('[aria-invalid="true"]', form)) msg.hidden = true; }); });
    // landing "Saona mañana": fecha ya puesta en el primer día que se puede reservar (mañana, o pasado mañana tras las 10 PM RD)
    if (dp && dpRoot.hasAttribute('data-preset') && !date.value) dp.pick(dp.first);
  }
  // bebés gratis (0–4 en Saona/Catalina/Santo Domingo, 0–1 en Snorkel/Caballos): campo propio, no cambia el total; va a Make como infants → menores2
  var BB = { es: ['Bebés', ' (gratis)', ' bebé', ' bebés', 'Quitar uno', 'Agregar uno'], en: ['Babies', ' (free)', ' baby', ' babies', 'Remove one', 'Add one'], fr: ['Bébés', ' (gratuit)', ' bébé', ' bébés', 'Retirer', 'Ajouter'], pt: ['Bebês', ' (grátis)', ' bebê', ' bebês', 'Remover', 'Adicionar'], de: ['Babys', ' (gratis)', ' Baby', ' Babys', 'Entfernen', 'Hinzufügen'], it: ['Neonati', ' (gratis)', ' neonato', ' neonati', 'Rimuovi', 'Aggiungi'], pl: ['Niemowlęta', ' (gratis)', ' niemowlę', ' niemowląt', 'Usuń', 'Dodaj'] };
  function bbWord(L, n) { var w = BB[lg(L)] || BB.en; return n + (+n === 1 ? w[2] : w[3]); }
  $$('form.bk').forEach(function (form) {
    var c = $('[name=children]', form); if (!c || $('[name=infants]', form) || /party/.test(form.dataset.slug || '')) return;
    var cf = c.closest('.fld'), lb = cf ? $('.lbl', cf) : null; if (!cf || !lb) return;
    var m = (lb.textContent || '').match(/(\d+)\s*[–-]\s*\d+/), mx = m ? Math.max(0, +m[1] - 1) : 4;
    var w = BB[lg(form.dataset.lang)] || BB.en, id = (form.id || 'bk') + '-l-inf';
    var f = document.createElement('div'); f.className = 'fld fld-inf';
    f.innerHTML = '<span class="lbl" id="' + id + '"></span><div class="step" role="group" aria-labelledby="' + id + '"><button type="button" class="sb" data-step="-1">−</button><input name="infants" type="number" inputmode="numeric" min="0" max="6" value="0" aria-labelledby="' + id + '"><button type="button" class="sb" data-step="1">+</button></div>';
    $('.lbl', f).textContent = w[0] + ' 0–' + mx + w[1];
    var bs = $$('.sb', f); bs[0].setAttribute('aria-label', w[4]); bs[1].setAttribute('aria-label', w[5]);
    cf.parentNode.insertBefore(f, cf.nextSibling);
  });
  $$('form.bk').forEach(setup);
  // 'Tocó Reservar': first tap on any booking button (Check dates / Book now) or inside the booking form, once per page view
  var cvBookSent = false;
  function cvBookOnce() { if (!cvBookSent) { cvBookSent = true; conv(CV_BOOK); } }
  document.addEventListener('click', function (e) {
    var t = e.target && e.target.closest ? e.target.closest('a[href="#bk-side"],[data-open="bk-modal"],.hero-cta,.lb-cta,form.bk,.qk') : null;
    if (t) cvBookOnce();
  }, true);
  $$('form.bk').forEach(function (f) { var once = false; f.addEventListener('focusin', function () { if (!once) { once = true; ev('book_start'); } }); f.addEventListener('click', function () { if (!once) { once = true; ev('book_start'); } }); });

  // mobile modal
  var modal = $('#bk-modal'), lastFocus = null;
  function openM() { if (!modal) return; ev('book_open'); lastFocus = document.activeElement; modal.hidden = false; document.body.classList.add('lock'); var f = $('input,button.pay,a.chat', modal); if (f) f.focus(); $$('.qk').forEach(function (q) { if (q.sheetPass) q.sheetPass(); }); }
  function closeM() { if (!modal) return; modal.hidden = true; document.body.classList.remove('lock'); if (lastFocus) lastFocus.focus(); }
  $$('[data-open]').forEach(function (b) { b.addEventListener('click', openM); });
  // Solo abre la hoja si el enlace es de esta misma página y la hoja existe. Antes el "Reservar" del bloque final de las
  // páginas de precio (saona-island.html#bk-side, etc.) se cancelaba en el celular sin abrir nada: esas páginas no tienen hoja.
  function samePage(a) { var h = a.getAttribute('href') || ''; return !h || h.charAt(0) === '#' || (a.pathname === location.pathname && !!a.hash); }
  $$('.hero-cta, .final-b a[href="#bk-hero"]').forEach(function (a) {
    a.addEventListener('click', function (e) { if (modal && samePage(a) && window.matchMedia('(max-width:979px)').matches) { e.preventDefault(); openM(); } });
  });
  if (modal) {
    modal.addEventListener('click', function (e) { if (e.target === modal || e.target.hasAttribute('data-close')) closeM(); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !modal.hidden) closeM(); });
  }

  // hotel finder: the customer types the hotel and sees the pickup time (and the $85 zone rule) before booking
  function hotelFinder(inp, out, L, slug, cb) {
    var sent = false;
    function show() {
      var v = inp.value.trim(), t = pickupTime(slug, v, 0), z = PK_GROUP[slug] === 'isl' && slug !== 'saona-vip' && ZONE85.test(normH(v)), m = '';
      if (t) m = X(L, 'Tu recogida: ', 'Your pickup: ') + t + X(L, '. Te la confirmamos por WhatsApp el día antes.', '. We confirm it on WhatsApp the day before.');
      else if (v.length >= 3) m = X(L, 'Te confirmamos la hora de recogida por WhatsApp.', 'We confirm your pickup time on WhatsApp.');
      if (m && slug === 'saona-vip' && PK_GROUP[slug] === 'isl' && ZONE85.test(normH(v))) m += zUv(v) ? X(L, ' Desde hoteles de Uvero Alto la VIP cuesta $135 por adulto, $75 niños 5–8, desde 2 personas (incluye el transporte desde tu zona).', ' From Uvero Alto hotels the VIP is $135 per adult, $75 children 5–8, from 2 people (transport from your area included).') : X(L, ' Desde Cap Cana y Macao la VIP se reserva por WhatsApp.', ' From Cap Cana and Macao the VIP is booked on WhatsApp.');
      if (m && z) m += slug === 'saona-island' && zUv(v) ? X(L, ' Desde hoteles de Uvero Alto: $90 por adulto, $52.50 niños 5–8 para 2 o 3 personas (incluye el transporte desde tu zona); 4 o más: $85 / $42.50.', ' From Uvero Alto hotels: $90 per adult, $52.50 children 5–8 for 2 or 3 people (transport from your area included); 4 or more: $85 / $42.50.') : slug === 'saona-island' && zMc(v) ? X(L, ' Desde hoteles de Macao: $75 por adulto, $37.50 niños 5–8 + $60 de transporte por reserva ($30 ida y $30 vuelta) para 1 a 3 personas; 4 o más: $85 / $42.50.', ' From Macao hotels: $75 per adult, $37.50 children 5–8 + $60 transport per booking ($30 each way) for 1 to 3 people; 4 or more: $85 / $42.50.') : zCap(v) ? X(L, ' Desde hoteles de Cap Cana: $85 por adulto, $42.50 niños 5–8, mínimo 4 personas.', ' From Cap Cana hotels: $85 per adult, $42.50 children 5–8, minimum 4 people.') : X(L, ' Desde hoteles de Macao y Uvero Alto: $85 por adulto, $42.50 niños 5–8, desde 2 personas.', ' From Macao and Uvero Alto hotels: $85 per adult, $42.50 children 5–8, from 2 people.');
      if (m && farHot(slug, v)) m += slug === 'party-boat' ? X(L, ' Desde hoteles de Uvero Alto, Cap Cana y Macao: $75 por persona (incluye el transporte desde tu zona).', ' From Uvero Alto, Cap Cana and Macao hotels: $75 per person (transport from your area included).') : X(L, ' Desde hoteles de Uvero Alto, Cap Cana y Macao: $75 por adulto, $37.50 niños (incluye el transporte desde tu zona).', ' From Uvero Alto, Cap Cana and Macao hotels: $75 per adult, $37.50 children (transport from your area included).');
      if (out) { out.textContent = m; out.hidden = !m; out.classList.toggle('ok', !!t); }
      if (t && !sent) { sent = true; ev('hotel_time_seen'); }
      if (cb) cb(v, t);
    }
    inp.addEventListener('input', show); inp.addEventListener('change', show);
    if (inp.form) inp.form.addEventListener('submit', function (e) { e.preventDefault(); inp.blur(); });
    show();
  }
  $$('form.hf-pk').forEach(function (f) {
    var inp = $('[name=hotel]', f), L = lg(f.dataset.lang), slug = f.dataset.slug, box = $(f.dataset.wa || '#wa-pk'), wa = box ? $('a[href*="wa.me/"]', box) : null, base = wa ? wa.href : '', own = $('.hf-wa', f);
    if (!inp) return;
    hotelFinder(inp, $('.hf-r', f), L, slug, function (v, t) {
      var link = v ? waLink((S[L] || S.en).wa_msg.replace('{tour}', f.dataset.tourL || '') + '. Hotel: ' + v + (t ? X(L, ' (recogida ', ' (pickup ') + t.split(' · ')[0] + ')' : '') + X(L, '. Mi fecha: ', '. My date: ')) : base;
      if (wa) wa.href = link;
      if (own) { own.href = link || own.href; own.hidden = v.length < 3; }
      // the desktop booking form gets the same hotel, so step 2 arrives filled in
      var side = document.getElementById('bk-side'), sh = side ? $('[name=hotel]', side) : null;
      if (sh && v && sh.value !== v) { sh.value = v; sh.dispatchEvent(new Event('input', { bubbles: true })); }
    });
  });

  // quick booking on the mobile offer card: date + people + live total on the first screen, then the full form opens prefilled
  $$('.qk').forEach(function (q) {
    var L = lg(q.dataset.lang), ad = parseFloat(q.dataset.adult) || 0, ch = parseFloat(q.dataset.child) || 0;
    var qa = $('[name=adults]', q), qc = $('[name=children]', q), qt = $('.qk-t', q), go = $('.qk-go', q);
    function clampQ(inp) { var v = parseInt(inp.value, 10), mn = +inp.min, mx = +inp.max; if (isNaN(v)) v = mn; inp.value = Math.max(mn, Math.min(mx, v)); }
    var qh = $('[name=hotel]', q), qwa = $('.qk-wa', q), TQ = S[L] || S.en, qtl = q.dataset.tourL || '', qsl = q.dataset.slug || '';
    function qz() { return !!qh && PK_GROUP[qsl] === 'isl' && ZONE85.test(normH(qh.value)); }
    function upd() {
      var qtg = q.dataset.target && document.getElementById(q.dataset.target), z = qz(), zf = ofSlug(qsl || (qtg && qtg.dataset.slug) || '') ? OF : 1, qs2 = qsl || (qtg && qtg.dataset.slug) || '', qmc = z ? mcTotal(qs2, qh.value, +qa.value || 0, +qc.value || 0) : 0; if (qmc) qt.textContent = money(qmc); else if (z && uvSlug(qs2) && zUv(qh.value) && (qs2 === 'saona-vip' || (+qa.value || 0) + (+qc.value || 0) < 4)) { var qv = qs2 === 'saona-vip'; qt.textContent = money((+qa.value || 0) * (qv ? 135 : 90) + (+qc.value || 0) * (qv ? 75 : 52.5)); } else if (qh && farHot(qs2, qh.value)) qt.textContent = money(ofR2((+qa.value || 0) * 75 * zf + (+qc.value || 0) * 37.5 * zf)); else qt.textContent = money(ofR2((+qa.value || 0) * (z ? 85 * zf : ad) + (+qc.value || 0) * (z ? 42.5 * zf : ch)));
      if (qwa) { var d = $('input[name=date]', q), t = TQ.wa_msg.replace('{tour}', qtl);
        if (d && d.value) t += TQ.wa_on.replace('{d}', fmtDate(d.value, L));
        t += TQ.wa_for.replace('{a}', qa.value); if (+qc.value > 0) t += TQ.wa_kids.replace('{c}', qc.value) + KR(qc);
        var hv = qh ? qh.value.trim() : ''; if (hv) { var pt = pickupTime(qsl, hv, 0); t += '. Hotel: ' + hv + (pt ? X(L, ' (recogida ', ' (pickup ') + pt.split(' · ')[0] + ')' : ''); }
        qwa.href = waLink(t + '.'); }
    }
    // 1-ene: al tocar "Mañana" en el móvil nada cambiaba a la vista (la barra seguía en "$75 por adulto · Ver fechas" y el botón con el total
    // quedaba tapado debajo). Con fecha puesta, la barra dice el total, el día y cuántos van, y el botón pasa a "Continuar".
    // Prueba: tools/check_barra_fecha_1ene.js. Medir 8-ene: bar_ready, bar_continue, book_step2 por sesión.
    var mb = $('.mbar'), mbB = mb && $('[data-open="bk-modal"]', mb), barOn = false;
    function bar() {
      var d = $('input[name=date]', q); if (!mbB || !d || !d.value) return;
      var n = (+qa.value || 0) + (+(qc && qc.value) || 0), x = d.value.split('-'), pw = { en: ['person', 'people'], es: ['persona', 'personas'], fr: ['personne', 'personnes'], pt: ['pessoa', 'pessoas'], de: ['Person', 'Personen'], it: ['persona', 'persone'], pl: ['osoba', n < 5 ? 'osoby' : 'osób'] }[L] || ['person', 'people'];
      var dt = new Intl.DateTimeFormat({ es: 'es-DO', fr: 'fr-FR', pt: 'pt-BR', de: 'de-DE', it: 'it-IT', pl: 'pl-PL' }[L] || 'en-US', { weekday: 'short', day: 'numeric', month: 'short' }).format(new Date(+x[0], +x[1] - 1, +x[2]));
      var fr = $('.mbar-from', mb), sp = $('.mbar-p span:not(.mbar-from)', mb); if (fr) fr.hidden = true;
      $('.mbar-p b', mb).textContent = qt.textContent; if (sp) sp.textContent = dt + ' · ' + n + ' ' + pw[n === 1 ? 0 : 1];
      mbB.textContent = { en: 'Continue', es: 'Continuar', fr: 'Continuer', pt: 'Continuar', de: 'Weiter', it: 'Continua', pl: 'Dalej' }[L] || 'Continue';
      mb.classList.add('on-date'); if (!barOn) { barOn = true; ev('bar_ready'); mbB.addEventListener('click', function () { ev('bar_continue'); }); }
    }
    var fresh = false, nxT; /* 28-dic: fecha o personas tocadas en la tarjeta y aún no pasadas al formulario */
    var qdp = picker($('.dp', q), L, function () { fresh = true; upd(); bar(); ev('date_selected'); });
    new MutationObserver(bar).observe(qt, { childList: true, characterData: true, subtree: true });
    // con 2 personas el total no cambia al elegir fecha y algunos navegadores no avisan si el texto es el mismo: también con cada toque
    ['click', 'change'].forEach(function (k) { q.addEventListener(k, function () { setTimeout(bar, 0); }); });
    if (qh) hotelFinder(qh, $('.hf-r', q), L, qsl, upd);
    $$('.sb', q).forEach(function (b) { b.addEventListener('click', function () { var inp = $('input', b.parentNode); inp.value = (+inp.value || 0) + (+b.dataset.step); clampQ(inp); fresh = true; upd(); ev('passengers_changed'); }); });
    [qa, qc].forEach(function (inp) { inp.addEventListener('change', function () { clampQ(inp); fresh = true; upd(); }); });
    upd();
    // hide the fixed bottom bar only while the card's own book button is on screen; on the first screen that button
    // sits just below the fold, so the bar stays up and a book button is always visible
    if ('IntersectionObserver' in window) new IntersectionObserver(function (en) { document.body.classList.toggle('qk-on', en[0].isIntersecting); }, { threshold: 0.15 }).observe(qwa || go || q);
    // pasa fecha, personas y hotel de la tarjeta al formulario; con fecha, sigue directo al paso 2
    function pass() {
      var f = document.getElementById(q.dataset.target); if (!f) return false;
      fresh = false;
      var fa = $('[name=adults]', f), fc = $('[name=children]', f);
      if (fa) fa.value = qa.value; if (fc) fc.value = qc.value;
      if (qdp.input.value) { var fdp = $('.dp', f), fin = $('input[name=date]', f);
        if (fin) fin.value = qdp.input.value;
        if (fdp) { $('.dp-v', fdp).textContent = $('.dp-v', q).textContent; fdp.classList.add('has'); var fb = $('.dp-btn', fdp); if (fb) fb.setAttribute('aria-invalid', 'false'); } }
      var fh = $('[name=hotel]', f); if (qh && fh && qh.value.trim()) { fh.value = qh.value.trim(); fh.dispatchEvent(new Event('input', { bubbles: true })); }
      if (fa) fa.dispatchEvent(new Event('change'));
      // date already chosen: skip straight to pickup + contact
      var nx = $('.bk-next', f); clearTimeout(nxT); if (qdp.input.value && nx) nxT = setTimeout(function () { nx.click(); }, 0);
      return true;
    }
    go.addEventListener('click', function () { if (pass()) ev('continue_clicked'); });
    // 28-dic: la hoja también se abre desde la barra de abajo y otros enlaces; antes salía sin la fecha ya elegida en la tarjeta y había
    // que elegirla dos veces. Prueba: tools/check_fecha_hoja_28dic.js. Medir 4-ene: evento sheet_kept.
    q.sheetPass = function () { var f = document.getElementById(q.dataset.target); if (fresh && f && modal && modal.contains(f) && pass()) ev('sheet_kept'); };
  });

  // hotel autocomplete: suggestions appear under the field while the customer types (same on iPhone and Android)
  // [name, area]. Uvero Alto and Cap Cana names must match ZONE85 (the $85 zone); the label is checked against ZONE85 when shown.
  var HOTELS = [
    ['Zoetry Agua','Uvero Alto'],['Sivory Punta Cana','Uvero Alto'],['Excellence Punta Cana','Uvero Alto'],['Excellence El Carmen','Uvero Alto'],['Finest Punta Cana','Uvero Alto'],
    ['Sirenis Punta Cana','Uvero Alto'],['Breathless Punta Cana','Uvero Alto'],['Secrets Tides Punta Cana','Uvero Alto'],['Dreams Onyx','Uvero Alto'],['Live Aqua Punta Cana','Uvero Alto'],
    ['Wyndham Alltra Punta Cana','Uvero Alto'],['Nickelodeon Punta Cana','Uvero Alto'],['Royalton Chic Punta Cana','Uvero Alto'],['Ocean El Faro','Uvero Alto'],['Dreams Punta Cana','Uvero Alto'],
    ['Hard Rock Punta Cana','Macao'],['Dreams Macao','Macao'],
    ['Riu Palace Bávaro','Bávaro'],['Riu Palace Punta Cana','Bávaro'],['Riu Palace Macao','Bávaro'],['Riu Republica','Bávaro'],['Riu Naiboa','Bávaro'],['Riu Bambu','Bávaro'],
    ['Occidental Caribe','Bávaro'],['Occidental Punta Cana','Bávaro'],['Royalton Bávaro','Bávaro'],['Royalton Punta Cana','Bávaro'],['Royalton Splash Punta Cana','Bávaro'],
    ['Majestic Elegance','Bávaro'],['Majestic Colonial','Bávaro'],['Majestic Mirage','Bávaro'],['Bahía Príncipe','Bávaro'],['Iberostar Selection Bávaro','Bávaro'],['Iberostar Dominicana','Bávaro'],
    ['Iberostar Punta Cana','Bávaro'],['Ocean Blue & Sand','Bávaro'],['Punta Cana Princess','Bávaro'],['Bávaro Princess','Bávaro'],['Caribe Deluxe Princess','Bávaro'],['Vik Arena Blanca','Bávaro'],
    ['Grand Palladium','Bávaro'],['Hotel Maracas Punta Cana','Bávaro'],['Impressive Punta Cana','Bávaro'],['Vista Sol Punta Cana','Bávaro'],['Whala Bávaro','Bávaro'],['Dreams Royal Beach','Bávaro'],['Secrets Royal Beach','Bávaro'],
    ['Meliá Caribe Beach','Bávaro'],['Paradisus Palma Real','Bávaro'],['Lopesan Costa Bávaro','Bávaro'],['Lopesan Caoba Lagoon','Bávaro'],['Lopesan Serenity Bay','Bávaro'],
    ['Lopesan Splash Cove','Bávaro'],['Barceló Bávaro Palace','Bávaro'],['Barceló Bávaro Beach','Bávaro'],
    ['Dreams Palm Beach','Cabeza de Toro'],['Dreams Flora','Cabeza de Toro'],['Jewel Palm Beach','Cabeza de Toro'],['Be Live Collection','Cabeza de Toro'],['Natura Park','Cabeza de Toro'],
    ['Serenade Punta Cana','Cabeza de Toro'],['Catalonia Bávaro','Cabeza de Toro'],['Catalonia Royal Bávaro','Cabeza de Toro'],['Sunscape Coco Punta Cana','Cabeza de Toro'],['Radisson Blu Punta Cana','Cabeza de Toro'],
    ['Club Med Punta Cana','Punta Cana'],['Four Points Punta Cana','Punta Cana'],['The Westin Puntacana','Punta Cana'],['Tortuga Bay','Punta Cana'],['TRS Turquesa','Punta Cana'],
    ['Sanctuary Cap Cana','Cap Cana'],['Hyatt Ziva Cap Cana','Cap Cana'],['Hyatt Zilara Cap Cana','Cap Cana'],['Secrets Cap Cana','Cap Cana'],['Eden Roc Cap Cana','Cap Cana'],
    ['TRS Cap Cana','Cap Cana'],['Ancora Punta Cana','Cap Cana'],['Margaritaville Island Reserve Cap Cana','Cap Cana'],
    ['Viva Dominicus','Bayahibe'],['Iberostar Hacienda Dominicus','Bayahibe'],['Dreams Dominicus','Bayahibe'],['Sunscape Dominicus','Bayahibe'],['Cadaqués Caribe','Bayahibe'],['Hilton La Romana','Bayahibe'],
    ['Casa de Campo','La Romana'],['Bahía La Romana','La Romana'],['La Estancia','La Romana']
  ];
  function hotelAC(inp) {
    var form = inp.form, L = lg(form && form.dataset.lang ? form.dataset.lang : document.documentElement.lang);
    var isl = !!form && PK_GROUP[form.dataset.slug] === 'isl' && form.dataset.slug !== 'saona-vip', box = inp.parentNode, cur = -1, items = [];
    inp.setAttribute('autocomplete', 'off'); inp.setAttribute('autocorrect', 'off'); inp.setAttribute('spellcheck', 'false'); inp.removeAttribute('list');
    inp.setAttribute('role', 'combobox'); inp.setAttribute('aria-autocomplete', 'list'); inp.setAttribute('aria-expanded', 'false');
    var ul = document.createElement('ul'); ul.className = 'ac'; ul.id = (inp.id || ('ac' + Math.random().toString(36).slice(2))) + '-ac'; ul.setAttribute('role', 'listbox'); ul.hidden = true;
    inp.setAttribute('aria-controls', ul.id); box.classList.add('ac-w'); box.appendChild(ul);
    function close() { ul.hidden = true; cur = -1; inp.setAttribute('aria-expanded', 'false'); inp.removeAttribute('aria-activedescendant'); }
    function choose(h) { inp.value = h[0]; close(); ['input', 'change'].forEach(function (k) { inp.dispatchEvent(new Event(k, { bubbles: true })); }); ev('hotel_pick'); }
    function mark(i) { $$('li', ul).forEach(function (li, k) { li.setAttribute('aria-selected', k === i ? 'true' : 'false'); }); cur = i;
      if (i >= 0) { inp.setAttribute('aria-activedescendant', ul.id + '-' + i); ul.children[i].scrollIntoView({ block: 'nearest' }); } }
    function show() {
      var q = normH(inp.value).trim();
      if (q.length < 2) { close(); return; }
      var words = q.split(' ');
      items = HOTELS.filter(function (h) { var n = normH(h[0] + ' ' + h[1]); return words.every(function (w) { return n.indexOf(' ' + w) >= 0; }); }).slice(0, 7);
      if (!items.length || (items.length === 1 && normH(items[0][0]) === normH(inp.value))) { close(); return; }
      ul.innerHTML = '';
      items.forEach(function (h, i) {
        var li = document.createElement('li'), b = document.createElement('b'), s = document.createElement('span');
        li.id = ul.id + '-' + i; li.setAttribute('role', 'option'); li.setAttribute('aria-selected', 'false');
        b.textContent = h[0];
        s.textContent = h[1] + (isl && ZONE85.test(normH(h[0])) ? (form && form.dataset.slug === 'saona-island' && zUv(h[0]) ? X(L, ' · $90 por adulto (4+ personas: $85)', ' · $90 per adult (4+ people: $85)') : form && form.dataset.slug === 'saona-island' && zMc(h[0]) ? X(L, ' · $75 + $60 de transporte (4+ personas: $85)', ' · $75 + $60 transport (4+ people: $85)') : zCap(h[0]) ? X(L, ' · $85 por adulto, mín. 4 personas', ' · $85 per adult, min. 4 people') : X(L, ' · $85 por adulto, desde 2 personas', ' · $85 per adult, from 2 people')) : '');
        li.appendChild(b); li.appendChild(s);
        // pointerdown + preventDefault: the field keeps focus; the click below chooses (choosing here let the click land on "I don't know my hotel")
        li.addEventListener('pointerdown', function (e) { e.preventDefault(); });
        li.addEventListener('click', function (e) { e.preventDefault(); if (!ul.hidden) choose(h); });
        ul.appendChild(li);
      });
      var was = ul.hidden; ul.style.top = (inp.offsetTop + inp.offsetHeight) + 'px';
      ul.hidden = false; cur = -1; inp.setAttribute('aria-expanded', 'true');
      if (was) try { ul.scrollIntoView({ block: 'nearest' }); } catch (e) {}
    }
    inp.addEventListener('input', function (e) { if (e.isTrusted) show(); });
    inp.addEventListener('focus', show);
    inp.addEventListener('blur', function () { setTimeout(close, 150); });
    inp.addEventListener('keydown', function (e) {
      if (ul.hidden) return;
      if (e.key === 'ArrowDown') { e.preventDefault(); mark(Math.min(items.length - 1, cur + 1)); }
      else if (e.key === 'ArrowUp') { e.preventDefault(); mark(Math.max(0, cur - 1)); }
      else if (e.key === 'Enter' && cur >= 0) { e.preventDefault(); choose(items[cur]); }
      else if (e.key === 'Escape') { e.stopPropagation(); close(); }
    });
  }
  $$('input[name=hotel], input[name=near]').forEach(hotelAC);
  $$('input[name=email]').forEach(function (i) { i.setAttribute('inputmode', 'email'); i.setAttribute('autocapitalize', 'off'); i.setAttribute('spellcheck', 'false'); });

  // booking in two steps (sidebar and phone sheet): 1) date + people → "Check availability"  2) availability confirmed, pickup + contact + pay
  function twoStep(fm) {
    var L = lg(fm.dataset.lang), T = S[L];
    var dIn = $('[name=date]', fm), payB = $('button.pay', fm);
    // Carlos 6-dic-2026: quien se va sin pagar y sin dejar número no vuelve. WhatsApp OPCIONAL en el paso 2, junto al correo,
    // con su permiso explícito (para la confirmación y sus dudas). No es obligatorio: Stripe sigue pidiendo el teléfono al pagar.
    (function () {
      var em0 = $('[name=email]', fm), box = em0 && em0.closest('.row2, .fld');
      if (!box || $('[name=whatsapp]', fm) || fm.dataset.mode !== 'pay') return;
      var W = { en: ['WhatsApp (optional): we can message you there with your confirmation and answers', '+1 555 123 4567'],
        es: ['WhatsApp (opcional): te escribimos ahí la confirmación y respondemos tus dudas', '+1 555 123 4567'],
        fr: ['WhatsApp (facultatif) : nous pouvons vous y envoyer la confirmation et répondre à vos questions', '+33 6 12 34 56 78'],
        pt: ['WhatsApp (opcional): podemos te mandar a confirmação e tirar suas dúvidas por lá', '+55 11 91234 5678'],
        de: ['WhatsApp (optional): Dort schicken wir Ihnen die Bestätigung und beantworten Fragen', '+49 151 23456789'],
        it: ['WhatsApp (facoltativo): ti scriviamo lì la conferma e rispondiamo ai tuoi dubbi', '+39 312 345 6789'],
        pl: ['WhatsApp (opcjonalnie): wyślemy tam potwierdzenie i odpowiemy na pytania', '+48 512 345 678'] }[lg(fm.dataset.lang)];
      var d = document.createElement('div'); d.className = 'fld wa-opt';
      var id = 'wa-' + Math.random().toString(36).slice(2, 8);
      d.innerHTML = '<label for="' + id + '"></label><input id="' + id + '" name="whatsapp" type="tel" maxlength="22" autocomplete="tel" inputmode="tel">';
      $('label', d).textContent = W[0]; $('input', d).placeholder = W[1];
      box.parentNode.insertBefore(d, box.nextSibling);
    })();
    var s1 = [$('.fld.dp', fm), $('.row2', fm), $('.bk-veh', fm)].filter(Boolean);
    var s2 = [$('.pk-shift', fm), $('.pk-sel', fm), $('[name=name]', fm) && $('[name=name]', fm).closest('.fld'), $('[name=whatsapp]', fm) && $('[name=whatsapp]', fm).closest('.row2, .fld'), $('[name=email]', fm) && $('[name=email]', fm).closest('.row2, .fld'), $('.hint', fm), payB].filter(Boolean);
    if (!(dIn && payB && s1.length >= 2 && s2.length >= 4)) return;
    // paso 2 (Clarity 23–26 nov): el primer campo era un cuadro vacío con solo "Correo"; la mayoría se iba sin escribirlo.
    // Decimos para qué es (el ticket) y mostramos el formato. Solo cambia el texto del campo.
    (function () {
      var em = $('[name=email]', fm), lb = em && em.id ? $('label[for="' + em.id + '"]', fm) : null; if (!em) return;
      var EM = { en: ['Email (your ticket goes here)', 'you@email.com'], es: ['Correo (ahí te llega tu ticket)', 'tu@correo.com'],
        fr: ['E-mail (pour recevoir votre billet)', 'vous@email.com'], pt: ['E-mail (seu ticket chega aqui)', 'voce@email.com'],
        de: ['E-Mail (hierhin kommt Ihr Ticket)', 'sie@email.de'], it: ['Email (qui ti arriva il biglietto)', 'tu@email.it'],
        pl: ['E-mail (tu wyślemy bilet)', 'ty@email.com'] }[lg(L)] || ['Email (your ticket goes here)', 'you@email.com'];
      if (lb) lb.textContent = EM[0]; if (!em.placeholder) em.placeholder = EM[1];
      em.setAttribute('inputmode', 'email'); em.setAttribute('autocapitalize', 'off'); em.setAttribute('spellcheck', 'false');
    })();
    // paso 2 (Clarity 23-nov): quien llega al pago abre las preguntas de cancelación, lluvia y pago seguro y se va sin volver.
    // Cancelación y pago seguro ya están bajo el botón (.bk-notes / .bk-trust); faltaba la lluvia. Mismo texto que las FAQ.
    var WX = { en: 'Bad weather? If we cancel, you pick a new date or a full refund.', es: '¿Mal tiempo? Si cancelamos, eliges otra fecha o el reembolso completo.',
      fr: 'Mauvais temps ? Si nous annulons, vous choisissez une autre date ou le remboursement intégral.', pt: 'Mau tempo? Se cancelarmos, você escolhe outra data ou o reembolso total.',
      de: 'Schlechtes Wetter? Sagen wir ab, wählen Sie ein neues Datum oder die volle Erstattung.', it: 'Maltempo? Se annulliamo, scegli una nuova data o il rimborso completo.',
      pl: 'Zła pogoda? Jeśli odwołamy, wybierasz nowy termin albo pełny zwrot.' }[lg(L)];
    if (!fm.querySelector('[data-wx]')) {
      var notes = $('.bk-notes', fm), wli = document.createElement('li'); wli.setAttribute('data-wx', ''); wli.textContent = WX;
      if (notes) notes.appendChild(wli);
      else { var wul = document.createElement('ul'); wul.className = 'bk-notes'; wul.appendChild(wli); var tb = $('.bk-trust', fm) || payB; tb.parentNode.insertBefore(wul, tb.nextSibling); }
    }
    // Clarity 18–25 nov: 11 de 14 que eligieron hotel no escribieron el nombre y se fueron a leer cancelación, lluvia y pago.
    // Esas garantías estaban DEBAJO del botón (fuera de pantalla en el celular). Una línea justo encima del botón (Carlos sí, 25-nov).
    var AS = { en: '✓ Free cancellation up to 24 h before, full refund. If the port closes for weather, pick another date or get your money back. Card payment via Stripe; no cash.',
      es: '✓ Cancelas gratis hasta 24 h antes y te devolvemos todo. Si el puerto cierra por lluvia, eliges otra fecha o el reembolso. Pagas con tarjeta en Stripe; nada en efectivo.',
      fr: '✓ Annulation gratuite jusqu’à 24 h avant, remboursement intégral. Si le port ferme à cause de la météo, choisissez une autre date ou le remboursement. Paiement par carte via Stripe ; pas d’espèces.',
      pt: '✓ Cancelamento grátis até 24 h antes, reembolso total. Se o porto fechar pelo tempo, você escolhe outra data ou o reembolso. Pagamento com cartão pela Stripe; nada em dinheiro.',
      de: '✓ Kostenlose Stornierung bis 24 h vorher, volle Erstattung. Schließt der Hafen wegen des Wetters, wählen Sie ein neues Datum oder Ihr Geld zurück. Kartenzahlung über Stripe; kein Bargeld.',
      it: '✓ Cancellazione gratuita fino a 24 h prima, rimborso completo. Se il porto chiude per il maltempo, scegli un’altra data o il rimborso. Pagamento con carta tramite Stripe; niente contanti.',
      pl: '✓ Bezpłatne anulowanie do 24 h przed, pełny zwrot. Jeśli port zamkną z powodu pogody, wybierasz inny termin albo zwrot pieniędzy. Płatność kartą przez Stripe; bez gotówki.' }[lg(L)];
    if (AS && !fm.querySelector('.bk-assure')) {
      var asP = document.createElement('p'); asP.className = 'bk-assure'; asP.textContent = AS;
      payB.parentNode.insertBefore(asP, payB); s2.splice(s2.indexOf(payB), 0, asP);
    }
    if (fm.hasAttribute('data-one')) { fm.classList.add('st2'); kbFit(fm, payB); return; } // todo a la vista (landing "mañana")
    // paso 2: el hotel va primero y el correo después (orden del HTML). El 25-nov se puso el correo arriba para recuperar más reservas, pero en
    // 17–23 dic se fueron 47 de 57 sin tocar nada, y los 2 pagos web de la semana traían el hotel puesto y veían su hora de recogida.
    // Prueba: tools/check_paso2_hotel_23dic.js. Medir 31-dic: hotel_pick/book_step2 (base 18 %) y book_submit/book_step2 (base 10 %).
    var nxt = document.createElement('button'); nxt.type = 'button'; nxt.className = 'btn btn-sea btn-block btn-lg bk-next';
    var sum = document.createElement('div'); sum.className = 'bk-sum ok'; sum.hidden = true;
    var sumT = document.createElement('b'), sumS = document.createElement('span'), sumE = document.createElement('button');
    sumT.className = 'bk-ok'; sumE.type = 'button'; sumE.className = 'bk-edit'; sumE.textContent = T.change;
    sum.appendChild(sumT); sum.appendChild(sumS); sum.appendChild(sumE);
    // Clarity 7-dic: los 3 que pagaron Party Boat (2 por WhatsApp con mensaje prellenado, link en 5 min) vs 3 de Saona que
    // llegaron al paso 2 (8–27 min, fecha+personas+hotel) y se fueron sin pagar ni escribir: el atajo a WhatsApp estaba
    // debajo del botón fijo de pago. Lo subimos al resumen del paso 2 con fecha, personas y hotel. El pago web sigue primero.
    // Medir 15-dic: wa_step2 y chats nuevos "Quiero reservar … para el …" vs book_step2.
    (function () {
      if (fm.dataset.mode !== 'pay') return;
      var W2 = { es: '¿Dudas? Reserva por WhatsApp: te mandamos el link de pago con estos datos', en: 'Questions? Book on WhatsApp: we’ll send your payment link with these details',
        fr: 'Une question ? Réservez sur WhatsApp : on vous envoie le lien de paiement avec ces infos', pt: 'Dúvidas? Reserve pelo WhatsApp: mandamos o link de pagamento com estes dados',
        de: 'Fragen? Per WhatsApp buchen: wir senden Ihnen den Zahlungslink mit diesen Angaben', it: 'Dubbi? Prenota su WhatsApp: ti mandiamo il link di pagamento con questi dati',
        pl: 'Pytania? Zarezerwuj na WhatsAppie: wyślemy link do płatności z tymi danymi' }[lg(L)];
      var w2 = document.createElement('a'); w2.className = 'bk-wa2'; w2.target = '_blank'; w2.rel = 'noopener'; w2.textContent = W2; w2.href = waLink('');
      var w2t = function () {
        var a = $('[name=adults]', fm), c = $('[name=children]', fm), h = $('[name=hotel]', fm), nr = $('[name=near]', fm);
        var t = T.wa_msg.replace('{tour}', fm.dataset.tourL || fm.dataset.tour || '');
        if (dIn.value) t += T.wa_on.replace('{d}', fmtDate(dIn.value, L));
        if (a) t += T.wa_for.replace('{a}', a.value);
        if (c && +c.value > 0) t += T.wa_kids.replace('{c}', c.value) + KR(c);
        var hv = (h && !h.disabled && h.value.trim()) || (nr && nr.value.trim()) || '';
        if (hv) t += '. Hotel: ' + hv;
        return t + '.';
      };
      var upd = function () { w2.href = waLink(w2t()); };
      w2.addEventListener('pointerdown', upd); w2.addEventListener('focus', upd);
      w2.addEventListener('click', function () { upd(); ev('wa_step2'); });
      sum.appendChild(w2);
      // 10-dic (Clarity 3–9 dic): 19 sesiones en el paso 2 → 3 a Stripe → 1 pago web; el enlace de arriba: 0 toques. Quien toca un
      // botón de WhatsApp sí compra (7 sesiones → 3 pagos). Botón WhatsApp visible al lado de "Pagar" (barra fija
      // del móvil), con la reserva ya escrita. El pago web sigue siendo el botón grande. Medir 17-dic: wa_step2b, chats "Quiero reservar…" y pagos.
      var WB = { es: ['WhatsApp', 'Preguntar por WhatsApp con esta reserva ya escrita'], en: ['WhatsApp', 'Ask on WhatsApp with this booking already written'],
        fr: ['WhatsApp', 'Demander sur WhatsApp avec cette réservation déjà écrite'], pt: ['WhatsApp', 'Perguntar no WhatsApp com esta reserva já escrita'],
        de: ['WhatsApp', 'Auf WhatsApp fragen, Buchung schon ausgefüllt'], it: ['WhatsApp', 'Chiedi su WhatsApp con questa prenotazione già scritta'],
        pl: ['WhatsApp', 'Zapytaj na WhatsAppie z gotową rezerwacją'] }[lg(L)] || ['WhatsApp', 'Ask on WhatsApp'];
      var wb = document.createElement('a'); wb.className = 'bk-wa3'; wb.target = '_blank'; wb.rel = 'noopener'; wb.href = waLink(''); wb.hidden = true;
      wb.setAttribute('aria-label', WB[1]); wb.title = WB[1];
      wb.innerHTML = '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.1l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.5-.3z"/></svg><span></span>';
      wb.lastChild.textContent = WB[0];
      var updB = function () { wb.href = waLink(w2t()); };
      wb.addEventListener('pointerdown', updB); wb.addEventListener('focus', updB);
      wb.addEventListener('click', function () { updB(); ev('wa_step2b'); try { if (typeof waLog === 'function') waLog(fm, 'paso 2 (boton)'); } catch (e) {} });
      fm._wb = wb;
    })();
    var note = document.createElement('p'); note.className = 'bk-step'; note.textContent = T.step1;
    var anc = s1[0].parentNode.classList.contains('row2') ? s1[0].parentNode : s1[0];
    anc.parentNode.insertBefore(note, anc);
    anc.parentNode.insertBefore(sum, anc);
    payB.parentNode.insertBefore(nxt, payB);
    var amount = function () { var m = (payB.textContent || '').match(/\$[\d,.]+/); return m ? m[0] : ''; };
    // total explained under the button, so "$150" never reads as the price per person
    var brk = document.createElement('p'); brk.className = 'bk-brk'; nxt.parentNode.insertBefore(brk, nxt.nextSibling);
    if (fm._wb) { var prow = document.createElement('div'); prow.className = 'pay-row'; payB.parentNode.insertBefore(prow, payB); prow.appendChild(fm._wb); prow.appendChild(payB); }
    var dlf = PK_GROUP[fm.dataset.slug] === 'dlf'; // el parque confirma el lugar después del pago: aquí no se dice "disponible"
    var label = function () {
      nxt.textContent = dlf ? X(L, 'Continuar', 'Continue') : T.avail;
      var t = amount(), a = $('[name=adults]', fm), c = $('[name=children]', fm);
      if (!t || !a) { brk.textContent = ''; return; }
      if ($('.bk-veh', fm)) { brk.textContent = T.brk_veh.replace('{t}', t); return; }
      var na = +a.value || 1, nc = c ? (+c.value || 0) : 0;
      var p = na + (na === 1 ? T.adult : T.adults) + (nc > 0 ? ' + ' + nc + (nc === 1 ? T.child : T.children) : ' × ' + money(fm._far && fm._far() ? 75 : parseFloat(fm.dataset.adult || '75'))) + (fm._mc && fm._mc() ? X(fm.dataset.lang, ' + $60 de transporte', ' + $60 transport') : '') + (ofSlug(fm.dataset.slug) ? ' (−10%)' : '');
      brk.textContent = T.brk.replace('{p}', p).replace('{t}', t);
    };
    var showStep = function (step) {
      s1.forEach(function (el) { el.hidden = step === 2; });
      s2.forEach(function (el) { el.hidden = step === 1; });
      nxt.hidden = step === 2; brk.hidden = step === 2; sum.hidden = step === 1;
      if (fm._wb) fm._wb.hidden = step === 1;
      fm.classList.toggle('st2', step === 2);
      if (fm._syncSun) fm._syncSun();
      note.textContent = step === 1 ? T.step1 : T.step2;
      // 24-dic: en el teléfono la línea de zonas (3 renglones en francés) empujaba adultos y niños debajo del botón fijo: en el paso 1 va
      // después de los contadores y en el paso 2 vuelve arriba. Prueba: tools/check_compartir_24dic.js
      var zl = $('.bk-zone', fm), r2 = $('.row2', fm), tp = $('.bk-top', fm);
      if (zl && r2 && tp && fm.closest && fm.closest('.modal')) { if (step === 1) r2.parentNode.insertBefore(zl, r2.nextSibling); else { var pr = $('.bk-price', tp); tp.insertBefore(zl, pr ? pr.nextSibling : tp.firstChild); } }
      if (step === 1) label();
    };
    // 31-dic (24–31 dic en Punta Cana: 40 de 46 se fueron del paso 2 sin escribir el correo; el botón de pagar ya se ve): si el hotel ya viene puesto y
    // está en la tabla, se resume en una línea con su hora y "Cambiar", y el correo queda como único dato por llenar. El enlace de WhatsApp de arriba se
    // esconde solo en ese caso (sigue el botón junto a pagar). Prueba: tools/check_hotel_resumido_31dic.js. Medir 7-ene: book_submit/book_step2 (base 13 %, meta 20 %).
    var hotelSum = function () {
      var box = $('.pk-sel', fm), h = $('[name=hotel]', fm); fm.classList.remove('hsum'); if (!box || !h || !fm._hotelOk || !fm._hotelOk()) return;
      var row = $('.pk-hs', box);
      if (!row) {
        row = document.createElement('p'); row.className = 'pk-hs'; var hb = document.createElement('b'), hc = document.createElement('button'); hc.type = 'button'; hc.className = 'bk-edit'; hc.textContent = T.change;
        hc.addEventListener('click', function () { fm.classList.remove('hsum'); ev('hsum_change'); try { h.focus(); h.select(); } catch (e) {} });
        row.appendChild(hb); row.appendChild(hc); box.insertBefore(row, box.firstChild);
      }
      row.firstChild.textContent = '\ud83c\udfe8 ' + h.value.trim(); fm.classList.add('hsum'); ev('hsum_show');
    };
    nxt.addEventListener('click', function () {
      var msgE = $('.msg', fm);
      if (!(dIn.value && dIn.value >= tomorrow(tourOf(fm)))) {
        var b = $('.dp-btn', fm); if (b) { b.setAttribute('aria-invalid', 'true'); setTimeout(function () { b.click(); }, 0); }
        if (msgE) { msgE.textContent = T.pick_date; msgE.hidden = false; }
        return;
      }
      var vb2 = fm._vehBad && fm._vehBad(); if (vb2) { if (msgE) { msgE.textContent = vb2; msgE.hidden = false; } return; }
      if (msgE) msgE.hidden = true;
      var dv = $('.dp-v', fm), a = $('[name=adults]', fm), c = $('[name=children]', fm);
      var ppl = $('.bk-veh', fm) ? a.value + ({ es: [' persona', ' personas'], fr: [' personne', ' personnes'], pt: [' pessoa', ' pessoas'], de: [' Person', ' Personen'], it: [' persona', ' persone'], pl: [' osoba', ' os.'] }[lg(L)] || [' person', ' people'])[a.value === '1' ? 0 : 1] : a.value + (a.value === '1' ? T.adult : T.adults) + (c && +c.value > 0 ? ', ' + c.value + T.kids : '') + ($('[name=infants]', fm) && +$('[name=infants]', fm).value > 0 ? ', ' + bbWord(L, $('[name=infants]', fm).value) : '');
      sumT.textContent = (dlf ? X(L, 'Tu fecha: {d}', 'Your date: {d}') : T.avail_ok).replace('{d}', dv ? dv.textContent : dIn.value);
      sumS.textContent = ppl + ' · ' + amount();
      var hh = $('[name=hotel]', fm); // la hora sale sola al elegir hotel: se dice aquí, donde miran al llegar
      if (hh && !hh.value.trim() && PK_GROUP[fm.dataset.slug] && !(fm._sunset && fm._sunset())) { var sh = document.createElement('small'); sh.className = 'bk-hh'; sh.style.cssText = 'display:block;margin-top:4px;font-weight:600'; sh.textContent = X(L, 'Escribe tu hotel y ves tu hora de recogida.', 'Type your hotel to see your pickup time.'); sh.addEventListener('click', function () { ev('hh_tap'); try { hh.focus(); } catch (e) {} }); /* 25-dic: Clarity ing8q9 tocó este aviso y no pasaba nada */ sumS.appendChild(sh); }
      showStep(2); ev('book_step2');
      hotelSum();
      saveRs(fm, { d: dIn.value, a: a ? a.value : '2', c: c ? c.value : '0', i: $('[name=infants]', fm) ? $('[name=infants]', fm).value : '0', amt: amount(), ppl: ppl });
      // en el celular no abrimos el teclado solo: tapaba "Aún no sé mi hotel", el correo y el botón de pago (Clarity 16-nov, kvryb7)
      var h = $('[name=hotel]', fm), touch = window.matchMedia && window.matchMedia('(pointer: coarse)').matches;
      if (h && !h.closest('[hidden]')) { if (touch) { try { sum.scrollIntoView({ block: 'start' }); } catch (e) {} } else { var em2 = $('[name=email]', fm); ((em2 && h.value.trim() && !em2.value.trim() && !em2.closest('[hidden]')) ? em2 : h).focus({ preventScroll: true }); } }
      // 25-dic: en computadora la columna de reserva mide la pantalla y el paso 2 ~1.600 px: subimos la página hasta que la columna quede entera a la
      // vista y la dejamos en "Paso 2", para que hotel, correo y el botón de pagar (pegado abajo) se vean sin bajar. Prueba: tools/check_pagar_visible_pc_25dic.js
      try { var asd = fm.closest ? fm.closest('.tb-side') : null; if (asd && !touch) { var dy = asd.getBoundingClientRect().top - 16; if (dy > 0) window.scrollBy(0, dy); asd.scrollTop += note.getBoundingClientRect().top - asd.getBoundingClientRect().top - 14; } } catch (e) {}
    });
    sumE.addEventListener('click', function () { showStep(1); });
    // 8-dic: retomar la reserva guardada (fecha + personas) y dejarla en el paso 2
    fm._resume = function (o) {
      if (!fm._dp || !o || !o.d) return false;
      showStep(1); fm._dp.pick(o.d); if (dIn.value !== o.d) return false;
      [['adults', o.a], ['children', o.c], ['infants', o.i]].forEach(function (x) { var i = $('[name=' + x[0] + ']', fm); if (i && x[1] != null) { i.value = x[1]; try { i.dispatchEvent(new Event('change')); } catch (e) {} } });
      ['hotel', 'email'].forEach(function (k) { var i = $('[name=' + k + ']', fm); if (i && !i.value && o[k]) { i.value = o[k]; try { i.dispatchEvent(new Event('change')); } catch (e) {} } });
      label(); nxt.click(); return true;
    };
    ['hotel', 'email'].forEach(function (k) { var i = $('[name=' + k + ']', fm); if (i) i.addEventListener('change', function () { var v = i.value.trim(); if (v && (k !== 'email' || /^[^\s@]+@[^\s@]+\.[^\s@.]{2,}$/.test(v))) saveRs(fm, null, k, v.slice(0, 80)); }); });
    kbFit(fm, payB);
    $$('.sb, input', fm).forEach(function (el) { el.addEventListener('click', function () { setTimeout(label, 0); }); el.addEventListener('change', function () { setTimeout(label, 0); }); });
    new MutationObserver(label).observe(payB, { childList: true, characterData: true, subtree: true });
    showStep(1);
  }
  // celular: al escribir hotel o correo el teclado tapa el botón de pago. Correo: subimos lo justo para ver campo + botón;
  // teclado muestra "Siguiente" en hotel y "Ir" en correo (Enter en correo = pagar). Carlos 17-nov.
  function kbFit(fm, payB) {
    (function () {
      var em = $('[name=email]', fm), ht = $('[name=hotel]', fm), nr = $('[name=near]', fm), vv = window.visualViewport;
      if (ht) ht.setAttribute('enterkeyhint', 'next'); if (nr) nr.setAttribute('enterkeyhint', 'next');
      if (!em || !payB) return; em.setAttribute('enterkeyhint', 'go');
      var sp = function (el) { for (var n = el.parentElement; n && n !== document.body; n = n.parentElement) { var o = getComputedStyle(n).overflowY; if ((o === 'auto' || o === 'scroll') && n.scrollHeight > n.clientHeight) return n; } return null; };
      var fit = function () {
        if (document.activeElement !== em) return;
        var top = vv ? vv.offsetTop : 0, bot = top + (vv ? vv.height : window.innerHeight) - 10;
        var d = payB.getBoundingClientRect().bottom - bot; if (d <= 0) return;
        d = Math.min(d, em.getBoundingClientRect().top - top - 30); if (d <= 0) return;
        var c = sp(em); if (c) c.scrollTop += d; else window.scrollBy(0, d);
      };
      em.addEventListener('focus', function () { [250, 600].forEach(function (t) { setTimeout(fit, t); }); });
      if (vv) vv.addEventListener('resize', fit); else window.addEventListener('resize', fit);
      [ht, nr].forEach(function (i) { if (i) i.addEventListener('keydown', function (e) { if (e.key === 'Enter' && !e.defaultPrevented) { e.preventDefault(); em.focus(); } }); });
    })();
  }
  // 8-dic (0 ventas; Clarity hoy: 3 de 3 visitas de Saona con intención eligieron fecha y personas, vieron "Disponible"
  // en el paso 2 y se fueron; wspqbx volvió 3 veces en 2 días y empezó de cero cada vez). Guardamos en el teléfono
  // (localStorage, nada se envía) tour + fecha + personas al llegar al paso 2, y quien vuelve ve "Retoma tu reserva"
  // con un toque que lo deja en el paso 2. Medir 15-dic: rs_shown, rs_click, rs_restored, book_submit tras rs_click.
  var RSK = 'epc_resume';
  function getRs() { try { var o = JSON.parse(localStorage.getItem(RSK) || 'null'); return o && o.d ? o : null; } catch (e) { return null; } }
  function dropRs() { try { localStorage.setItem(RSK, 'null'); } catch (e) {} }
  function saveRs(fm, o, k, v) {
    try {
      var cur = getRs() || {};
      if (o) { cur = { p: location.pathname, slug: fm.dataset.slug || '', tour: fm.dataset.tourL || fm.dataset.tour || '', t: Date.now(), hotel: cur.p === location.pathname ? cur.hotel : '', email: cur.email || '' }; for (var x in o) cur[x] = o[x]; }
      else if (cur.p === location.pathname || (cur.slug && cur.slug === fm.dataset.slug)) { cur[k] = v; } else return;
      localStorage.setItem(RSK, JSON.stringify(cur));
    } catch (e) {}
  }
  $$('form.bk[data-mode="pay"]').forEach(twoStep);
  // 1-ene: quien paga por la web y compra otro tour lo hace en minutos (delfines 11:02, snorkel 11:06; Saona y Santo Domingo en 3 min), pero los enlaces
  // de esta página abrían el tour vacío. Ahora UNA propuesta: el día siguiente al tour pagado, con total, hotel, personas y correo ya puestos (abre en
  // el paso 2). Con niños no se pone total: cada tour tiene sus edades y las eligen ellos. No cambia precios ni el cobro. La venta queda marcada en la
  // fuente como "2tour-gracias". Prueba: tools/check_segundo_tour_gracias_1ene.js. Medir 8-ene: st_shown, st_click y ventas con "2tour-gracias".
  (function () {
    if (window.EIM_CFG || !/thanks\.html$/.test(location.pathname)) return; // Cancún (EIM_CFG) vende un solo tour
    var main = $('main .wrap'), K = 'epc_2t', o = getRs(), sv = null;
    try { sv = JSON.parse(localStorage.getItem(K) || 'null'); } catch (e) {}
    if (sv && !(Date.now() - sv.t < 7 * 864e5)) sv = null;
    if (o && o.slug && Date.now() - o.t < 864e5) {
      o = { d: o.d, a: +o.a || 0, k: (+o.c || 0) + (+o.i || 0), hotel: o.hotel || '', email: o.email || '', t: Date.now(), done: (sv ? sv.done : []).concat(o.slug) };
      if (sv && sv.d > o.d) o.d = sv.d;
      if (!o.hotel) { try { o.hotel = sessionStorage.getItem('epc_hotel') || ''; } catch (e) {} }
      try { localStorage.setItem(K, JSON.stringify(o)); } catch (e) {}
    } else o = sv;
    if (!main || !o || !/^\d{4}-\d{2}-\d{2}$/.test(o.d) || o.a < 1 || o.a + o.k > 9) return;
    if (/bayahibe|romana|dominicus|casa de campo|cadaqu|estancia|crucero|cruise/i.test(o.hotel)) return; // otra zona: la recogida no es la misma
    var L = lg(document.documentElement.lang), sl = ['snorkeling-punta-cana'].concat(o.k ? [] : ['party-boat']).filter(function (x) { return o.done.indexOf(x) < 0; })[0]; if (!sl) return;
    var pt = o.d.split('-'), d = new Date(+pt[0], +pt[1] - 1, +pt[2] + 1), f0 = firstDay(sl); if (d < f0) d = f0; d = nextSale(sl, d);
    var iso2 = d.getFullYear() + '-' + ('0' + (d.getMonth() + 1)).slice(-2) + '-' + ('0' + d.getDate()).slice(-2), far = farHot(sl, o.hotel), pa = (far ? 75 : 65) * (typeof OF === 'number' && ofSlug(sl) ? OF : 1), tot = money(pa * o.a);
    var loc = { es: 'es-DO', fr: 'fr-FR', pt: 'pt-BR', de: 'de-DE', it: 'it-IT', pl: 'pl-PL' }[L] || 'en-US', dt = new Intl.DateTimeFormat(loc, { weekday: 'long', day: 'numeric', month: 'long' }).format(d), ht = o.hotel.slice(0, 60);
    var T = {
      en: ['Snorkeling on {d}?', 'Hip hop party boat on {d}?', '3 hours by catamaran: reef with gear included, natural pool and open bar.', 'Catamaran with open bar, music and a swim. Adults 18+.', '{t} in total for {n}', '1 adult|{n} adults', 'pickup at {h}', 'hotel pickup included', 'Free cancellation up to 24 hours before.', 'Book it · {t}', 'Kids aged 2 to 11 pay half.', 'See days and total', 'Another day'],
      es: ['¿Snorkel el {d}?', '¿Party boat hip hop el {d}?', '3 horas en catamarán: arrecife con equipo incluido, piscina natural y open bar.', 'Catamarán con open bar, música y baño. Mayores de 18.', '{t} en total para {n}', '1 adulto|{n} adultos', 'recogida en {h}', 'recogida en el hotel incluida', 'Cancelación gratis hasta 24 horas antes.', 'Reservarlo · {t}', 'Los niños de 2 a 11 años pagan la mitad.', 'Ver días y total', 'Otro día'],
      fr: ['Snorkeling le {d} ?', 'Party boat hip hop le {d} ?', '3 heures en catamaran : récif avec équipement inclus, piscine naturelle et open bar.', 'Catamaran avec open bar, musique et baignade. Réservé aux plus de 18 ans.', '{t} au total pour {n}', '1 adulte|{n} adultes', 'prise en charge : {h}', 'prise en charge à l’hôtel incluse', 'Annulation gratuite jusqu’à 24 heures avant.', 'Réserver · {t}', 'Les enfants de 2 à 11 ans paient moitié prix.', 'Voir les dates et le total', 'Un autre jour'],
      pt: ['Snorkel: {d}?', 'Party boat hip hop: {d}?', '3 horas de catamarã: recife com equipamento incluído, piscina natural e open bar.', 'Catamarã com open bar, música e banho de mar. Maiores de 18 anos.', '{t} no total para {n}', '1 adulto|{n} adultos', 'busca em {h}', 'busca no hotel incluída', 'Cancelamento grátis até 24 horas antes.', 'Reservar · {t}', 'Crianças de 2 a 11 anos pagam metade.', 'Ver dias e total', 'Outro dia'],
      de: ['Schnorcheln am {d}?', 'Hip-Hop-Partyboot am {d}?', '3 Stunden mit dem Katamaran: Riff mit Ausrüstung inklusive, Naturpool und Open Bar.', 'Katamaran mit Open Bar, Musik und Badestopp. Ab 18 Jahren.', '{t} insgesamt für {n}', '1 Erwachsenen|{n} Erwachsene', 'Abholung: {h}', 'Abholung am Hotel inklusive', 'Kostenlose Stornierung bis 24 Stunden vorher.', 'Buchen · {t}', 'Kinder von 2 bis 11 Jahren zahlen die Hälfte.', 'Tage und Gesamtpreis ansehen', 'Anderer Tag'],
      it: ['Snorkeling {d}?', 'Party boat hip hop {d}?', '3 ore in catamarano: barriera con attrezzatura inclusa, piscina naturale e open bar.', 'Catamarano con open bar, musica e bagno. Solo maggiorenni.', '{t} in totale per {n}', '1 adulto|{n} adulti', 'partenza da {h}', 'trasporto dall’hotel incluso', 'Cancellazione gratuita fino a 24 ore prima.', 'Prenota · {t}', 'I bambini da 2 a 11 anni pagano la metà.', 'Vedi giorni e totale', 'Un altro giorno'],
      pl: ['Snorkeling: {d}?', 'Party boat hip hop: {d}?', '3 godziny katamaranem: rafa ze sprzętem w cenie, naturalny basen i open bar.', 'Katamaran z open barem, muzyką i kąpielą. Od 18 lat.', '{t} łącznie za {n}', '1 osobę dorosłą|{n} dorosłych', 'odbiór: {h}', 'odbiór z hotelu w cenie', 'Bezpłatne odwołanie do 24 godzin przed wycieczką.', 'Rezerwuj · {t}', 'Dzieci od 2 do 11 lat płacą połowę.', 'Zobacz dni i cenę', 'Inny dzień']
    }[L]; if (!T) return;
    var pb = sl === 'party-boat', dir = location.pathname.replace(/thanks\.html$/, ''), page = dir + sl + '.html', um = 'utm_source=2tour-gracias', hq = ht && !/\d{2,}/.test(ht) ? '&hotel=' + encodeURIComponent(ht) : '';
    var w = document.createElement('section'), nn = T[5].split('|'), rec = ht ? T[6].replace('{h}', ht) : T[7]; w.className = 'share-b st2-b';
    w.innerHTML = '<h2></h2><p></p><p><b></b></p><div class="share-r"><a class="btn btn-sea"></a><a class="btn btn-ghost"></a></div>';
    $('h2', w).textContent = T[pb ? 1 : 0].replace('{d}', dt); var ps = $$('p', w), as = $$('a', w); ps[0].textContent = T[pb ? 3 : 2] + (o.k ? ' ' + T[10] : '');
    $('b', w).textContent = o.k ? rec.charAt(0).toUpperCase() + rec.slice(1) + '. ' + T[8] : T[4].replace('{t}', tot).replace('{n}', nn[o.a === 1 ? 0 : 1].replace('{n}', o.a)) + ', ' + rec + '. ' + T[8];
    as[0].textContent = o.k ? T[11] : T[9].replace('{t}', tot); as[0].href = o.k ? page + '?' + um + hq + '#bk-side' : page + '?resume=1&' + um;
    if (o.k) as[1].parentNode.removeChild(as[1]); else { as[1].textContent = T[12]; as[1].href = page + '?' + um + hq + '#bk-side'; as[1].addEventListener('click', function () { ev('st_other'); }); }
    as[0].addEventListener('click', function () { ev('st_click');
      if (!o.k) try { localStorage.setItem(RSK, JSON.stringify({ p: page, slug: sl, tour: pb ? 'Party Boat' : 'Snorkel', d: iso2, a: o.a, c: 0, i: 0, hotel: o.hotel, email: o.email, t: Date.now() })); } catch (e) {} });
    var rf = $('[data-ref]', main), at = rf || $('.intro', main); if (at) at.parentNode.insertBefore(w, at.nextSibling); else main.appendChild(w); ev('st_shown');
  })();
  // 24-dic: "suma a tu gente". Tras pagar, un botón manda el link del mismo tour con fecha y hotel ya puestos; cada quien paga lo suyo.
  // El link lleva utm_source=share, así la venta queda marcada en la fuente. Medir 7-ene: share_booking, share_copy, share_arrive y ventas con "share".
  (function () {
    if (!/(thanks|gracias)\.html$/.test(location.pathname)) return;
    var main = $('main .wrap'), o = getRs(), K = 'epc_share';
    try {
      if (o && o.p && o.d && Date.now() - o.t < 864e5) { o = { p: o.p, d: o.d, tour: o.tour, hotel: o.hotel || sessionStorage.getItem('epc_hotel') || '', t: o.t }; localStorage.setItem(K, JSON.stringify(o)); }
      else o = JSON.parse(localStorage.getItem(K) || 'null');
    } catch (e) { return; }
    if (!main || !o || !/^\/[\w\/.-]*$/.test(o.p) || !/^\d{4}-\d{2}-\d{2}$/.test(o.d) || Date.now() - o.t > 2 * 864e5) return;
    var L = document.documentElement.lang || 'en', d = o.d.split('-'), ht = /\d{2,}/.test(o.hotel || '') ? '' : (o.hotel || '').slice(0, 60); // con número de casa no: es una dirección
    var dt = new Intl.DateTimeFormat({ es: 'es-DO', fr: 'fr-FR', pt: 'pt-BR', de: 'de-DE', it: 'it-IT', pl: 'pl-PL' }[L.slice(0, 2)] || 'en-US', { weekday: 'long', day: 'numeric', month: 'long', year: 'numeric' }).format(new Date(+d[0], +d[1] - 1, +d[2]));
    var url = location.origin + o.p + '?date=' + o.d + (ht ? '&hotel=' + encodeURIComponent(ht) : '') + '&utm_source=share#bk-side';
    var txt = X(L, 'Reservé {t} para el {d}. Si vienes, reserva aquí tu lugar con la misma fecha', 'I booked {t} for {d}. If you are coming, book your spot here for the same date').replace('{t}', o.tour || X(L, 'el tour', 'the tour')).replace('{d}', dt) + (ht ? X(L, ' y el mismo hotel', ' and the same hotel') : '') + ': ' + url;
    var w = document.createElement('section'); w.className = 'share-b';
    w.innerHTML = '<h2></h2><p></p><div class="share-r"><button type="button" class="btn btn-sea"></button><button type="button" class="btn btn-ghost"></button></div>';
    $('h2', w).textContent = X(L, '¿Vienen más contigo?', 'Is anyone else coming with you?');
    $('p', w).textContent = (ht ? X(L, 'Mándales este link: ya lleva el tour, la fecha y tu hotel.', 'Send them this link: the tour, the date and your hotel are already filled in.') : X(L, 'Mándales este link: ya lleva el tour y la fecha.', 'Send them this link: the tour and the date are already filled in.')) + X(L, ' Cada quien paga lo suyo.', ' Everyone pays for their own spot.');
    var bs = $$('button', w); bs[0].textContent = X(L, 'Mandar el link', 'Send the link'); bs[1].textContent = X(L, 'Copiar link', 'Copy link');
    bs[0].addEventListener('click', function () {
      ev('share_booking');
      if (navigator.share) navigator.share({ text: txt }).catch(function () {}); else window.open('https://wa.me/?text=' + encodeURIComponent(txt), '_blank', 'noopener');
    });
    bs[1].addEventListener('click', function () {
      ev('share_copy'); var ok = function () { bs[1].textContent = X(L, 'Copiado', 'Copied'); };
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(url).then(ok, function () { window.prompt('', url); }); else window.prompt('', url);
    });
    var fd = $('[data-found]', main); if (fd) main.insertBefore(w, fd); else main.appendChild(w);
    ev('share_shown');
  })();
  (function () {
    var o = getRs(); if (!o) return;
    var paid = 0; try { paid = +localStorage.getItem('sf_paid') || 0; } catch (e) {}
    if (/thanks\.html$/.test(location.pathname) || paid > o.t) { dropRs(); return; }
    var age = Date.now() - o.t;
    if (o.d < tomorrow((o.tour || '') + ' ' + (o.slug || '')) || age > 14 * 864e5) { dropRs(); return; }
    var here = location.pathname === o.p || (!!o.slug && !!$('form.bk[data-mode="pay"][data-slug="' + o.slug + '"]')), qs = new URLSearchParams(location.search);
    var isMob = function () { return window.matchMedia('(max-width:979px)').matches; };
    var restore = function () {
      var mf = $('form#bk-m[data-mode="pay"]'), useM = isMob() && modal && mf;
      if (useM) openM();
      var fm = useM ? mf : ($('form#bk-side[data-mode="pay"]') || $('form.bk[data-mode="pay"]'));
      if (!fm || !fm._resume) return false;
      if (!useM) { try { fm.scrollIntoView({ block: 'start' }); } catch (e) {} }
      return fm._resume(o);
    };
    if (here && qs.get('resume') === '1') { setTimeout(function () { if (restore()) ev('rs_restored'); }, 400); return; }
    if (age < 3 * 60 * 1000) return; // misma visita: no molestar
    var L = lg((document.documentElement.lang || 'en').slice(0, 2));
    var TX = { en: ['Continue your booking', 'Continue'], es: ['Retoma tu reserva', 'Continuar'], fr: ['Reprenez votre réservation', 'Continuer'],
      pt: ['Retome sua reserva', 'Continuar'], de: ['Buchung fortsetzen', 'Weiter'], it: ['Riprendi la tua prenotazione', 'Continua'], pl: ['Wróć do rezerwacji', 'Dalej'] }[L] || ['Continue your booking', 'Continue'];
    var loc = { es: 'es-DO', fr: 'fr-FR', pt: 'pt-BR', de: 'de-DE', it: 'it-IT', pl: 'pl-PL' }[L] || 'en-US', p = o.d.split('-');
    var dt = new Intl.DateTimeFormat(loc, { weekday: 'short', day: 'numeric', month: 'short' }).format(new Date(+p[0], +p[1] - 1, +p[2]));
    var bar = document.createElement('div'); bar.className = 'rsm'; bar.setAttribute('role', 'region'); bar.setAttribute('aria-label', TX[0]);
    bar.innerHTML = '<button type="button" class="x" aria-label="×">×</button><b></b><span></span><a class="btn btn-sea"></a>';
    $('b', bar).textContent = TX[0]; $('span', bar).textContent = [o.tour, dt, o.ppl, o.amt].filter(Boolean).join(' · ');
    var go = $('a', bar); go.textContent = TX[1] + ' →'; go.href = o.p + '?resume=1';
    go.addEventListener('click', function (e) { ev('rs_click'); if (here) { e.preventDefault(); bar.parentNode.removeChild(bar); if (restore()) ev('rs_restored'); } });
    $('.x', bar).addEventListener('click', function () { bar.parentNode.removeChild(bar); ev('rs_closed'); dropRs(); });
    var put = function () { if (document.body.classList.contains('lock')) { setTimeout(put, 3000); return; } document.body.appendChild(bar); document.body.classList.add('rs-on'); ev('rs_shown'); };
    setTimeout(put, 1200);
  })();
  // textos que cambian con el corte de las 10 PM RD (landing "mañana"): [data-early] antes, [data-late] después
  (function () { var bf = $('form.bk[data-tour]'), lt = lateCut(tourOf(bf)); $$('[data-early]').forEach(function (el) { el.hidden = lt; }); $$('[data-late]').forEach(function (el) { el.hidden = !lt; }); })();

  // "save this tour": one email, no payment → Make (Leads sheet + email with pickup time + alert)
  var leadDone = false;
  try { leadDone = localStorage.getItem('epc_lead') === '1'; } catch (err) {}
  function setupLead(f) {
    var L = lg(f.dataset.lang), T = S[L];
    var em = $('[name=email]', f), btn = $('button[type=submit]', f), msg = $('.msg', f), ok = $('.lead-ok', f), hp = $('[name=website]', f);
    var hotel = $('[name=hotel]', f), when = $('[name=when]', f);
    if (!em || !btn) return;
    em.setAttribute('inputmode', 'email'); em.setAttribute('autocapitalize', 'off'); em.setAttribute('spellcheck', 'false');
    var once = false;
    f.addEventListener('focusin', function () { if (!once) { once = true; ev('lead_start'); } });
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var v = em.value.trim();
      if (!(em.checkValidity() && /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v))) { em.setAttribute('aria-invalid', 'true'); if (msg) { msg.textContent = T.lead_email; msg.hidden = false; } em.focus(); return; }
      em.setAttribute('aria-invalid', 'false'); if (msg) msg.hidden = true;
      var q = ''; try { var u = new URLSearchParams(window.location.search); q = (u.get('gad_campaignid') ? 'ads ' + u.get('gad_campaignid') : (u.get('utm_source') || document.referrer || 'direct')); } catch (err) {}
      var body = new URLSearchParams({
        email: v, hotel: hotel ? hotel.value.trim() : '', when: when ? when.value.trim() : '',
        tour: f.dataset.tour || 'Saona Island', slug: f.dataset.slug || 'saona-island', lang: L,
        pickup_time: hotel ? pickupTime(f.dataset.slug || 'saona-island', hotel.value, 0).split(' · ')[0] : '', // solo la hora: Make deja POR CONFIRMAR si va con el punto (caso Sandra 19-nov)
        source: ('web ' + q).slice(0, 120), website: hp ? hp.value : ''
      });
      var old = btn.textContent; btn.disabled = true; btn.textContent = '…';
      var ctl = window.AbortController ? new AbortController() : null, timer = setTimeout(function () { if (ctl) ctl.abort(); }, 20000);
      fetch(f.dataset.hook || LEAD_HOOK, { method: 'POST', body: body, signal: ctl ? ctl.signal : undefined, credentials: 'omit', referrerPolicy: 'strict-origin' })
        .then(function (r) { if (!r.ok) throw new Error('bad'); return r.text(); })
        .then(function () {
          clearTimeout(timer); ev('lead_submit'); leadDone = true;
          try { localStorage.setItem('epc_lead', '1'); } catch (err) {}
          $$('.lead-r, .save-r, .hp, button[type=submit], .lead-fine', f).forEach(function (el) { el.hidden = true; });
          if (ok) { ok.textContent = T.lead_ok; ok.hidden = false; }
          var bar = f.closest('.save'); if (bar) setTimeout(function () { bar.remove(); }, 6000);
        })
        .catch(function () { clearTimeout(timer); btn.disabled = false; btn.textContent = old; if (msg) { msg.textContent = T.lead_err; msg.hidden = false; } ev('lead_error'); });
    });
    $$('input', f).forEach(function (i) { i.addEventListener('input', function () { if (i.getAttribute('aria-invalid') === 'true') i.setAttribute('aria-invalid', 'false'); }); });
  }
  $$('form.lead').forEach(setupLead);

  // slide-up "save this tour" after 45 s or 55% scroll, once per visit, never after a lead or while a sheet is open
  var leadIn = $('#lead-in');
  if (leadIn && !leadDone) {
    var shown = false, dismissed = false;
    try { dismissed = sessionStorage.getItem('epc_save') === '1'; } catch (err) {}
    var L2 = lg(leadIn.dataset.lang), T2 = S[L2];
    var showSave = function () {
      if (shown || dismissed || leadDone) return;
      if (document.body.classList.contains('lock') || document.body.classList.contains('sf-tz-on')) { setTimeout(showSave, 4000); return; }
      shown = true;
      var bar = document.createElement('div'); bar.className = 'save'; bar.setAttribute('role', 'dialog'); bar.setAttribute('aria-label', T2.save_t);
      bar.innerHTML = '<button type="button" class="x" aria-label="' + T2.close + '">×</button><b></b><p></p>' +
        '<form class="lead" novalidate><div class="save-r"><input name="email" type="email" maxlength="80" required autocomplete="email" placeholder="you@email.com" aria-label="Email"><button class="btn btn-sea" type="submit"></button></div>' +
        '<div class="hp" aria-hidden="true"><label>Website<input name="website" tabindex="-1" autocomplete="off"></label></div><p class="msg" role="alert" hidden></p><p class="lead-ok" role="status" hidden></p></form>';
      $('b', bar).textContent = T2.save_t; $('p', bar).textContent = T2.save_p; $('button[type=submit]', bar).textContent = T2.save_b;
      if (L2 !== 'en') $('input[name=email]', bar).placeholder = { es: 'tu@correo.com', fr: 'vous@email.com', pt: 'voce@email.com', de: 'sie@email.de', it: 'tu@email.it', pl: 'ty@email.com' }[L2];
      var lf = $('form.lead', bar); lf.dataset.lang = L2; lf.dataset.tour = leadIn.dataset.tour; lf.dataset.slug = leadIn.dataset.slug;
      document.body.appendChild(bar); setupLead(lf); ev('save_bar_shown');
      $('.x', bar).addEventListener('click', function () { bar.remove(); dismissed = true; try { sessionStorage.setItem('epc_save', '1'); } catch (err) {} ev('save_bar_closed'); });
    };
    // phones: no timer, only after real scroll (on a small screen the bar covered the page while people were still reading)
    if (window.innerWidth >= 760) setTimeout(showSave, 45000);
    var onScroll = function () {
      var h = document.documentElement, pct = (h.scrollTop + window.innerHeight) / Math.max(1, h.scrollHeight);
      if (pct > 0.55) { window.removeEventListener('scroll', onScroll); setTimeout(showSave, 1500); }
    };
    window.addEventListener('scroll', onScroll, { passive: true });
  }

  // photo viewer: tapping a gallery photo opens it large (was a dead click)
  var gimgs = $$('.gal img, picture.m1 img, picture.m2 img, picture.m3 img, .hlc img, .art-pics img');
  if (gimgs.length) {
    var es2 = (document.documentElement.lang || 'en').indexOf('es') === 0;
    var lb = document.createElement('div'); lb.className = 'lb'; lb.hidden = true;
    lb.setAttribute('role', 'dialog'); lb.setAttribute('aria-modal', 'true'); lb.setAttribute('aria-label', X(PL, 'Foto', 'Photo'));
    lb.innerHTML = '<button type="button" class="lb-x" aria-label="' + (X(PL, 'Cerrar', 'Close')) + '">×</button><button type="button" class="lb-p" aria-label="' + (X(PL, 'Anterior', 'Previous')) + '">‹</button><img alt=""><button type="button" class="lb-n" aria-label="' + (X(PL, 'Siguiente', 'Next')) + '">›</button><p class="lb-cap"><span class="lb-num"></span><span class="lb-txt"></span></p>' +
      (document.getElementById('bk-side') ? '<a class="btn btn-sea lb-cta" href="#bk-side">' + (X(PL, 'Elige tu fecha · $', 'Pick a date · $')) + (document.getElementById('bk-side').dataset.adult || '75') + (X(PL, ' por adulto', ' per adult')) + '</a>' : (document.querySelector('.art-cta a.btn-sea') ? '<a class="btn btn-sea lb-out" href="' + document.querySelector('.art-cta a.btn-sea').getAttribute('href') + '">' + document.querySelector('.art-cta a.btn-sea').textContent + '</a>' : ''));
    document.body.appendChild(lb);
    var lbImg = $('img', lb), cur = 0, sx = null;
    var srcOf = function (im) { var so = im.parentNode && im.parentNode.querySelector ? im.parentNode.querySelector('source[srcset]') : null; if (so) { var c = so.getAttribute('srcset').split(',').map(function (x) { return x.trim().split(' ')[0]; }); if (c.length) return c[c.length - 1]; } return im.currentSrc || im.src; };
    var lbNum = $('.lb-num', lb), lbTxt = $('.lb-txt', lb);
    var show = function (i) { cur = (i + gimgs.length) % gimgs.length; lbImg.src = srcOf(gimgs[cur]); lbImg.alt = gimgs[cur].alt || ''; if (lbNum) lbNum.textContent = (cur + 1) + ' / ' + gimgs.length; if (lbTxt) lbTxt.textContent = gimgs[cur].alt || ''; };
    var open = function (i) { show(i); lb.hidden = false; document.body.classList.add('lock'); ev('photo_open'); };
    var close = function () { lb.hidden = true; document.body.classList.remove('lock'); };
    gimgs.forEach(function (im, i) { im.style.cursor = 'zoom-in'; im.addEventListener('click', function () { open(i); }); });
    var base = function (u) { return (u || '').split('/').pop().replace(/-\d+\.(webp|jpg)$/, ''); };
    $$('.v2-strip img').forEach(function (im) { var k = base(im.getAttribute('src')), j = 0;
      gimgs.forEach(function (g, i) { if (base(g.getAttribute('src')) === k) j = i; });
      im.style.cursor = 'zoom-in'; im.addEventListener('click', function () { open(j); }); });
    $$('.hlc li').forEach(function (li) { var im = li.querySelector('img'), j = Array.prototype.indexOf.call(gimgs, im); if (j < 0) return;
      li.style.cursor = 'zoom-in'; li.addEventListener('click', function (e) { if (e.target !== im) open(j); }); });
    // Clarity 25-nov: tocar un paso del día ("Playa de Saona", "Piscina natural"…) no hacía nada. Ahora abre la foto de ese paso
    // (por palabras del título en el alt), o la primera foto de esa sección. El paso de recogida va a la tabla de horarios (goPk).
    var STOP = /^(saona|isla|island|hacia|desde|from|with|your|tour|after|vers|para|pour|nach|dalla|regreso|return)$/;
    $$('ol.day li, ol.iti li').forEach(function (li) { if (li.closest('a,button')) return;
      var tt = ((li.querySelector('b') || li).textContent || '').toLowerCase();
      if (/recogida|pickup|pick-up|ramassage|recolha|abholung|prelievo|odbi[oó]r/.test(tt) && document.getElementById('pickup')) return;
      var ws = tt.split(/[^a-záéíóúñüçàèìòùâêîôûäößąćęłńśźż]+/).filter(function (w) { return w.length > 3 && !STOP.test(w); });
      var best = -1, bs = 0; gimgs.forEach(function (g, i) { var a = (g.alt || '').toLowerCase(), n = 0; ws.forEach(function (w) { if (a.indexOf(w) >= 0) n++; }); if (n > bs) { bs = n; best = i; } });
      if (best < 0) { var sec = li.closest('section, .split'), f = sec ? sec.querySelector('picture img') : null; best = f ? Array.prototype.indexOf.call(gimgs, f) : -1; }
      if (best < 0) return;
      li.style.cursor = 'zoom-in'; li.addEventListener('click', function () { open(best); ev('deadtap_day'); }); });
    lbImg.addEventListener('click', function (e) { e.stopPropagation(); show(cur + 1); });
    $('.lb-x', lb).addEventListener('click', close);
    var lbCta = $('.lb-cta', lb);
    if (lbCta) lbCta.addEventListener('click', function (e) { e.stopPropagation(); close(); ev('photo_book_cta'); });
    $('.lb-p', lb).addEventListener('click', function (e) { e.stopPropagation(); show(cur - 1); });
    $('.lb-n', lb).addEventListener('click', function (e) { e.stopPropagation(); show(cur + 1); });
    lb.addEventListener('click', function (e) { if (e.target === lb) close(); });
    document.addEventListener('keydown', function (e) { if (lb.hidden) return; if (e.key === 'Escape') close(); if (e.key === 'ArrowLeft') show(cur - 1); if (e.key === 'ArrowRight') show(cur + 1); });
    lb.addEventListener('touchstart', function (e) { sx = e.touches[0].clientX; }, { passive: true });
    lb.addEventListener('touchend', function (e) { if (sx === null) return; var dx = e.changedTouches[0].clientX - sx; if (Math.abs(dx) > 40) show(cur + (dx < 0 ? 1 : -1)); sx = null; });
  }

  // dead clicks (Clarity 23-nov, saona-island EN/ES): taps on the hero photo/price, the "Save ~$45" pill
  // and the booking-box stars did nothing. Hero + pill now take you to the booking form; stars go to reviews.
  var bkT = document.getElementById('bk-side');
  // 16-dic (Clarity 3 d: clics muertos en la portada de party-boat EN 6, catalina, saona, snorkel desde ChatGPT): en el
  // celular #bk-side mide 0×0 (el formulario lateral solo existe en escritorio), así que tocar la foto/título de arriba
  // hacía scrollIntoView de algo invisible = nada. Ahora va a lo que SÍ se ve: tarjeta rápida (.qk) resaltada, o la hoja
  // "Reservar" del móvil. Prueba: tools/check_hero_tap_16dic.js. Medir 23-dic: eventos deadtap_hero_qk / deadtap_hero_sheet.
  var goBk = function (src) { if (!bkT) return;
    var seen = function (el) { return !!(el && el.offsetParent !== null && el.offsetWidth > 0 && el.offsetHeight > 0); };
    var q = $('.qk'), t = seen(bkT) ? bkT : (seen(q) ? q : null), how = '';
    if (!t) { var mb = $$('[data-open="bk-modal"]').filter(seen)[0]; if (mb) { mb.click(); ev('deadtap_' + src + '_sheet'); return; } t = bkT; }
    if (t === q) { how = '_qk'; q.style.transition = 'box-shadow .3s'; q.style.boxShadow = '0 0 0 3px var(--sea, #0e7c86)';
      setTimeout(function () { q.style.boxShadow = ''; }, 1600); }
    try { t.scrollIntoView({ behavior: 'smooth', block: t === q ? 'center' : 'start' }); } catch (err) { t.scrollIntoView(); } ev('deadtap_' + src + how); };
  // 18-dic (Clarity 3 d: atv EN desde ChatGPT 5 clics muertos; snorkel EN 1 + quickback): ATV, delfines, caballos, barco
  // privado y snorkel (35 páginas, 7 idiomas) tienen portada <section class="th"> sin .th-tour, así que el arreglo del
  // 16-dic no les llegaba. Misma acción para la portada de cualquier página con reserva.
  var hero = $('.th-tour') || (bkT ? $('main > section.th') : null);
  if (hero && bkT) {
    hero.style.cursor = 'pointer';
    hero.addEventListener('click', function (e) { if (e.target.closest('a,button,input,select,label,summary')) return; goBk('hero'); });
  }
  $$('.v2-save').forEach(function (el) { if (!bkT || el.closest('a,button')) return; el.style.cursor = 'pointer'; el.setAttribute('role', 'link'); el.setAttribute('tabindex', '0');
    el.addEventListener('click', function () { goBk('save'); });
    el.addEventListener('keydown', function (e) { if (e.key === 'Enter') goBk('save'); }); });
  // Clarity 25-nov: "Hotel pickup included" / "Recogida en el hotel incluida" (fila de garantías y chips) era un clic muerto.
  // Ahora lleva a la tabla de horarios de recogida (#pickup) o, si la página no la tiene, al formulario de reserva.
  var pkT = document.getElementById('pickup'), PKR = /pickup|pick-up|recogida|ramassage|prise en charge|recolha|busca no hotel|abholung|prelievo|odbi[oó]r/i;
  var goPk = function () { var t = pkT || bkT; if (!t) return; try { t.scrollIntoView({ behavior: 'smooth', block: 'start' }); } catch (err) { t.scrollIntoView(); } ev('deadtap_pickup'); };
  // Clarity 7-dic (fr/party-boat, Canadá, ChatGPT): tocó "Prise en charge à l’hôtel incluse" del bloque de oferta, no pasó nada y se fue a WhatsApp.
  // Ahora también el sello de la oferta (.offer-key) y la lista "incluye" (.offer-inc) llevan a la tabla de recogida; FR y PT añadidos al patrón.
  $$('.trust-row .ti, .trust-in .ti, ul.chips li, ol.day li, ol.iti li, .offer-key span, ul.offer-inc li').forEach(function (el) {
    if (el.closest('a,button') || el.querySelector('a,button')) return;
    if (!PKR.test((el.querySelector('b') || el).textContent || '') || !(pkT || bkT)) return;
    if (el.matches('ol.day li, ol.iti li') && !pkT) return;
    el.style.cursor = 'pointer'; el.setAttribute('role', 'link'); el.setAttribute('tabindex', '0');
    el.addEventListener('click', goPk); el.addEventListener('keydown', function (e) { if (e.key === 'Enter') goPk(); }); });
  var revT = document.getElementById('reviews');
  // Clarity 20-dic (saona-island.html#bk-side: clics muertos en 2 de 2 sesiones): en el celular las estrellas "5.0 en Google"
  // están dentro de la hoja Reservar (#bk-m); el scroll se hacía en la página de atrás y la hoja seguía igual = nada pasaba.
  // Ahora, si está dentro de la hoja abierta, se cierra la hoja y se baja a las reseñas.
  $$('.bk-rate').forEach(function (el) { if (!revT || el.closest('a,button')) return; el.style.cursor = 'pointer';
    el.setAttribute('role', 'link'); el.setAttribute('tabindex', '0');
    var goRev = function () { var inM = !!(modal && !modal.hidden && modal.contains(el));
      if (inM) { lastFocus = null; closeM(); }
      var go = function () { try { revT.scrollIntoView({ behavior: 'smooth', block: 'start' }); } catch (err) { revT.scrollIntoView(); } };
      if (inM && window.requestAnimationFrame) requestAnimationFrame(go); else go();
      ev(inM ? 'deadtap_stars_sheet' : 'deadtap_stars'); };
    el.addEventListener('click', goRev); el.addEventListener('keydown', function (e) { if (e.key === 'Enter') goRev(); }); });
  // Clarity 2-dic (horseback-riding desde ChatGPT: clics muertos en 2 de 7 sesiones): las tarjetas de opción con precio
  // (.opt-card: Atardecer/Macao, Funtastic/Excellence) parecen botones y no hacían nada. Ahora abren la hoja de reserva
  // (celular) o bajan al formulario (PC) y marcan esa misma opción si el formulario la tiene (mismo nombre).
  var optCards = $$('.opt-cards .opt-card');
  var mob = function () { return !!(modal && $('form.bk', modal) && window.matchMedia('(max-width:979px)').matches); };
  optCards.forEach(function (card) { if (card.closest('a,button') || card.querySelector('a,button') || !bkT) return;
    // solo si el formulario tiene esa misma opción (si no, el precio del formulario no coincidiría con la tarjeta)
    var cn = ((card.querySelector('h3') || card).textContent || '').trim();
    if (!$$('.bk-opts .opt-n', bkT).some(function (n) { return n.textContent.trim() === cn; })) {
      // Clarity 3-dic (dolphin-explorer EN desde ChatGPT: 5 clics muertos en 1 sesion): el formulario de delfines no tiene
      // opciones. Tarjeta con el mismo precio del formulario ($120) -> abre la reserva; otra (Excellence $199, por WhatsApp) -> WhatsApp.
      var pm = ((card.querySelector('.opt-pr') || card).textContent || '').match(/\$\s?(\d+)/), alt = null;
      if (!$('.bk-opts', bkT) && pm && pm[1] === String(bkT.getAttribute('data-adult') || '')) {
        alt = function () { if (mob()) openM(); else { try { bkT.scrollIntoView({ behavior: 'smooth', block: 'start' }); } catch (err) { bkT.scrollIntoView(); } } ev('deadtap_optcard'); };
      } else {
        var wa = $$('a[href*="wa.me/"]').filter(function (a) { return /[?&]text=/.test(a.href); })[0] || $('a[href*="wa.me/"]');
        if (!wa) return;
        alt = function () { var h = wa.href.split('?')[0], q = '';
          try { q = new URL(wa.href).searchParams.get('text') || ''; } catch (err) {}
          window.open(h + '?text=' + encodeURIComponent((q ? q + ' · ' : '') + cn), '_blank', 'noopener'); ev('deadtap_optcard_wa'); };
      }
      card.style.cursor = 'pointer'; card.setAttribute('role', 'link'); card.setAttribute('tabindex', '0');
      card.addEventListener('click', alt); card.addEventListener('keydown', function (e) { if (e.key === 'Enter') alt(); });
      return;
    }
    var go = function () { var m = mob(), f = m ? $('form.bk', modal) : bkT; if (!f) return;
      var nm = ((card.querySelector('h3') || card).textContent || '').trim();
      $$('.bk-opts label', f).forEach(function (lb) { var n = $('.opt-n', lb), r = $('input', lb);
        if (n && r && n.textContent.trim() === nm && !r.checked) { r.checked = true; r.dispatchEvent(new Event('change', { bubbles: true })); } });
      if (m) openM(); else { try { f.scrollIntoView({ behavior: 'smooth', block: 'start' }); } catch (err) { f.scrollIntoView(); } }
      ev('deadtap_optcard'); };
    card.style.cursor = 'pointer'; card.setAttribute('role', 'link'); card.setAttribute('tabindex', '0');
    card.addEventListener('click', go); card.addEventListener('keydown', function (e) { if (e.key === 'Enter') go(); }); });
  // Clarity 2-dic: los chips del heroe ("Sunset 4-6 PM", "Free cancellation up to 24 h"...) parecen botones.
  // Los que no son de recogida (esos ya van a #pickup) abren ahora la reserva: hoja en celular, formulario en PC.
  $$('section.th ul.chips li').forEach(function (el) {
    if (el.hasAttribute('role') || el.closest('a,button') || el.querySelector('a,button') || !bkT) return;
    var go = function () { if (mob()) openM(); else { try { bkT.scrollIntoView({ behavior: 'smooth', block: 'start' }); } catch (err) { bkT.scrollIntoView(); } } ev('deadtap_chip'); };
    el.style.cursor = 'pointer'; el.setAttribute('role', 'link'); el.setAttribute('tabindex', '0');
    el.addEventListener('click', go); el.addEventListener('keydown', function (e) { if (e.key === 'Enter') go(); }); });
  // Clarity 26-dic (snorkeling-punta-cana EN desde ChatGPT, 3 d: 16 clics muertos en 2 de 7 sesiones; es la página de
  // ChatGPT con más llegadas): en la tarjeta de oferta de arriba (.offer) el precio "$65 per adult", "Kids 2–11…" y las 3
  // filas con icono ("Snorkeling on the reef", "Open bar on board", "Natural pool") parecen tocables y no hacían nada.
  // Ahora abren el calendario de la misma tarjeta (elegir fecha = siguiente paso); si no se ve, la reserva (hoja o formulario).
  // Las de recogida ya van a #pickup (tienen role). Prueba: tools/check_oferta_tap_26dic.js. Medir 2-ene: deadtap_offer*.
  $$('.offer .offer-p, .offer .offer-kids, .offer .offer-key span, .offer ul.offer-inc li').forEach(function (el) {
    if (el.hasAttribute('role') || el.closest('a,button') || el.querySelector('a,button,input,select') || !bkT) return;
    var go = function () { var off = el.closest('.offer'), db = off ? $('.qk .dp-btn', off) : null;
      if (db && db.offsetParent !== null) { setTimeout(function () { db.click(); }, 0); ev('deadtap_offer_date'); return; } // 28-dic: en el mismo toque el cierre por clic fuera del calendario lo cerraba al instante
      if (mob()) openM(); else { try { bkT.scrollIntoView({ behavior: 'smooth', block: 'start' }); } catch (err) { bkT.scrollIntoView(); } }
      ev('deadtap_offer'); };
    el.style.cursor = 'pointer'; el.setAttribute('role', 'link'); el.setAttribute('tabindex', '0');
    el.addEventListener('click', go); el.addEventListener('keydown', function (e) { if (e.key === 'Enter') go(); }); });
  // Clarity 29-dic (3 d): buggy.html 24 clics muertos en 2 de 2 sesiones. En la tarjeta de oferta de buggy/ATV la lista de precios
  // por vehículo ("Single buggy · $80", "Double buggy · $90"…) y las 3 fotos de arriba parecían tocables y no hacían nada.
  // Ahora abren la reserva (hoja en el móvil, formulario en escritorio), donde se elige el vehículo. Prueba: tools/check_buggy_precio_29dic.js.
  // Medir 5-ene: eventos deadtap_vehrow / deadtap_strip y clics muertos de buggy.html -> 0.
  $$('.offer ul.v2-safe li, .offer .v2-strip img').forEach(function (el) {
    var row = el.tagName === 'LI';
    if (row && !/\$\s?\d/.test(el.textContent)) return; // solo filas con precio
    if (el.hasAttribute('role') || el.closest('a,button') || (row && el.querySelector('a,button,input,select')) || !bkT) return;
    var go = function () { if (mob()) openM(); else { try { bkT.scrollIntoView({ behavior: 'smooth', block: 'start' }); } catch (err) { bkT.scrollIntoView(); } }
      ev(row ? 'deadtap_vehrow' : 'deadtap_strip'); };
    el.style.cursor = 'pointer'; el.setAttribute('role', 'link'); el.setAttribute('tabindex', '0');
    el.addEventListener('click', go); el.addEventListener('keydown', function (e) { if (e.key === 'Enter') go(); }); });
  // Clarity 4-dic y 7-dic (paginas de hotel desde ChatGPT: excellence-el-carmen 2 clics muertos; es/excursiones-desde-sunscape-coco
  // 13 clics muertos en 6 sesiones): en la tabla "Tour · Recogida · Precio" solo el nombre del tour era enlace.
  // Ahora toda la fila es tocable: si el enlace es un tour con formulario, va directo a la reserva (#bk-side); si no, al mismo enlace.
  var TBK = /(^|\/)(saona-island|catalina-island|santo-domingo|snorkeling-punta-cana|party-boat|horseback-riding|buggy|atv|dolphin-explorer)\.html$/;
  $$('.art-tbl tbody tr').forEach(function (tr) {
    var c0 = tr.cells && tr.cells[0], links = $$('a[href]', tr);
    if (!c0 || links.length !== 1 || !c0.contains(links[0]) || $('button,input,select', tr)) return;
    var a = links[0], h = a.getAttribute('href') || '';
    if (!/^[a-z0-9\/._-]+\.html(#[a-z0-9_-]+)?$/i.test(h)) return;
    var dest = (h.indexOf('#') < 0 && TBK.test(h)) ? h + '#bk-side' : h;
    tr.style.cursor = 'pointer';
    tr.addEventListener('click', function (e) { if (e.target.closest('a,button,summary')) return; ev('deadtap_tblrow'); window.location.href = dest; }); });

  // Clarity 23-dic (saona-island-from-bavaro-princess, ChatGPT): clics muertos en 2 de 4 sesiones. En las 355 páginas
  // "Saona desde tu hotel" (7 idiomas) la tabla Hotel · Recogida · Hora · Precio no tenía ningún enlace: tocar "7:30 AM" o
  // "lobby" no hacía nada. Ahora cada fila lleva al mismo destino que el botón de arriba (reserva con el hotel ya puesto).
  // Prueba: tools/check_tabla_hotel_23dic.js. Medir 30-dic: evento deadtap_hoteltbl y clics muertos en esas páginas.
  (function () {
    var art = $('article[data-hotel-exacto]'), cta = $('.top-cta a.btn[href]');
    if (!art || !cta) return;
    var dest = cta.getAttribute('href') || '';
    if (!/^[a-z0-9\/._%-]+\.html(\?[^#]*)?(#[a-z0-9_-]+)?$/i.test(dest)) return;
    $$('.art-tbl', art).forEach(function (tb) {
      if ($('a[href],button,input,select', tb)) return;
      $$('tr', tb).forEach(function (tr) {
        tr.style.cursor = 'pointer';
        tr.addEventListener('click', function () { ev('deadtap_hoteltbl'); window.location.href = dest; }); }); }); })();

  // 28-dic (Clarity: clics muertos en la tabla de escalas de La Romana): tocar la fila de tu barco abre WhatsApp
  // con barco y fecha ya escritos; las escalas que ya pasaron (hora RD) se ocultan. Filas con data-cd (tools/crucero_filas_28dic.py).
  (function () {
    var tb = $('.cr-tbl'), go = $('.lp-go[href^="https://wa.me/"]');
    if (!tb || !go) return;
    var base = go.getAttribute('href'), q = base.indexOf('?text=');
    if (q < 0) return;
    var msg = decodeURIComponent(base.slice(q + 6));
    var rd = new Date(Date.now() - 4 * 3600 * 1000), hoy = rd.toISOString().slice(0, 10), ocultas = 0;
    $$('tr[data-cd]', tb).forEach(function (tr) {
      if (tr.getAttribute('data-cd') < hoy) { tr.hidden = true; ocultas++; return; }
      var c = tr.cells; if (!c || c.length < 2) return;
      var barco = c[1].textContent.trim(), dia = c[0].textContent.trim();
      var n = 0, txt = msg.replace(/___/g, function (m) { n++; return n === 1 ? barco : n === 2 ? dia : m; });
      tr.classList.add('cr-go'); tr.setAttribute('role', 'link'); tr.tabIndex = 0;
      var abrir = function () { ev('deadtap_cruise_row'); window.open(base.slice(0, q) + '?text=' + encodeURIComponent(txt), '_blank', 'noopener'); };
      tr.addEventListener('click', abrir);
      tr.addEventListener('keydown', function (e) { if (e.key === 'Enter') abrir(); });
    });
    if (ocultas) tb.classList.add('cr-past-hidden');
  })();

  // pagó: Sofia deja de recordarle la reserva a medias
  if (/thanks\.html$/.test(location.pathname)) { try { localStorage.setItem('sf_paid', String(Date.now())); } catch (err) {} }
  // página de gracias: "¿Cómo nos encontraste?" (un toque, una vez). Va a Clarity y a la pestaña "Clics WhatsApp" del Sheet (boton = "encuesta: ...").
  var fnd = $('[data-found]');
  if (fnd) {
    var fref = '';
    try { var fq = new URLSearchParams(window.location.search).get('ref'); if (fq && /^EPC-[0-9]{12}-[0-9]{1,3}$/.test(fq)) fref = fq; } catch (err) {}
    var fdone = false; try { fdone = !!localStorage.getItem('epc_found_' + (fref || 'x')); } catch (err) {}
    if (fdone) fnd.hidden = true;
    fnd.addEventListener('click', function (e) {
      var b = e.target.closest ? e.target.closest('button[data-v]') : null; if (!b || fdone) return;
      fdone = true; var v = b.getAttribute('data-v');
      try { localStorage.setItem('epc_found_' + (fref || 'x'), v); } catch (err) {}
      try { if (typeof window.clarity === 'function') { window.clarity('set', 'encontro', v); window.clarity('event', 'found_' + v); } } catch (err) {}
      try {
        var body = new URLSearchParams({ fuente: SRC, pagina: window.location.pathname, idioma: document.documentElement.lang || '', tour: fref, boton: 'encuesta: ' + v,
          dispositivo: window.matchMedia && window.matchMedia('(max-width: 760px)').matches ? 'movil' : 'pc' });
        if (window.fetch) fetch(WA_HOOK, { method: 'POST', body: body, keepalive: true, credentials: 'omit', referrerPolicy: 'strict-origin' }).catch(function () {});
        else if (navigator.sendBeacon) navigator.sendBeacon(WA_HOOK, body);
      } catch (err) {}
      $('.found-o', fnd).hidden = true; $('.found-ok', fnd).hidden = false;
    });
  }
  // payment cancelled notice / thanks reference (only plain query values, never injected as HTML)
  try {
    var q = new URLSearchParams(window.location.search);
    if (q.get('cancelled') === '1') { var n = $('[data-cancelled]'); if (n) { n.textContent = X(PL, 'El pago no se completó, así que el tour todavía no está reservado. Puedes intentarlo de nuevo o escribirnos.', 'Your payment wasn\u2019t completed, so the tour isn\u2019t booked yet. You can try again or message us.'); n.hidden = false; } }
    var ref = q.get('ref'), box = $('[data-ref]');
    if (ref && box && /^EPC-[0-9]{12}-[0-9]{1,3}$/.test(ref)) { $('b', box).textContent = ref; box.hidden = false; }
    // 1-ene: quien acaba de pagar y toca WhatsApp aquí mandaba un texto de "quiero reservar, ¿me envían el link?". Ahora dice que ya pagó y su referencia.
    if (/thanks\.html$/.test(location.pathname)) { var okR = ref && /^EPC-[0-9]{12}-[0-9]{1,3}$/.test(ref) ? ' (' + ref + ')' : '', hi = { es: '¡Hola! Acabo de pagar mi reserva en la web', en: 'Hi! I just paid for my booking on the website', fr: 'Bonjour ! Je viens de payer ma réservation sur le site', pt: 'Olá! Acabei de pagar minha reserva no site', de: 'Hallo! Ich habe gerade meine Buchung auf der Website bezahlt', it: 'Ciao! Ho appena pagato la mia prenotazione sul sito', pl: 'Dzień dobry! Właśnie zapłaciłem(-am) za rezerwację na stronie' }[lg(document.documentElement.lang)];
      $$('a[href*="wa.me/"]').forEach(function (x) { x.setAttribute('data-wa-raw', '1'); x.href = waLink(hi + okR + '.'); }); }
  } catch (err) { /* old browser: notices stay hidden */ }

  // hero video: the photo shows first; only the video that fits the screen is downloaded, after the page has loaded,
  // and it fades in once it really plays. Slow / data-saver connections keep the photo. Never a play button.
  var media = $('.hero-media');
  if (media) {
    var startVid = function () {
      var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
      var c = navigator.connection || {};
      var slow = c.saveData || /(^|-)[23]g$/.test(c.effectiveType || '');
      var mob = window.matchMedia('(max-width:760px)').matches;
      var v = $(mob ? '.hv-m' : '.hv-d', media);
      if (reduce || slow || !v || !v.getAttribute('data-src')) { media.classList.add('novid'); return; }
      // autoplay can be refused (iPhone Low Power Mode, some in-app browsers): keep the photo and retry on the first touch or scroll
      var retried = false, evs = ['touchstart', 'pointerdown', 'scroll', 'keydown'];
      var retry = function () {
        if (retried) return; retried = true;
        evs.forEach(function (e) { window.removeEventListener(e, retry, true); });
        try { var q = v.play(); if (q && q.catch) q.catch(function () { media.classList.add('novid'); }); } catch (err) { media.classList.add('novid'); }
      };
      var fail = function () { if (retried || v.error) { media.classList.add('novid'); return; } evs.forEach(function (e) { window.addEventListener(e, retry, { capture: true, passive: true }); }); };
      v.muted = true; v.defaultMuted = true; v.setAttribute('muted', ''); v.playsInline = true;
      v.addEventListener('playing', function () { media.classList.remove('novid'); media.classList.add('vplay'); });
      v.addEventListener('error', function () { media.classList.add('novid'); });
      v.preload = 'auto'; v.src = v.getAttribute('data-src');
      try { var p = v.play(); if (p && p.catch) p.catch(fail); } catch (err) { fail(); }
      document.addEventListener('visibilitychange', function () { if (!document.hidden && !media.classList.contains('novid')) { var q = v.play(); if (q && q.catch) q.catch(function () {}); } });
    };
    if (document.readyState === 'complete') setTimeout(startVid, 300);
    else window.addEventListener('load', function () { setTimeout(startVid, 300); });
  }

  // ---------- reserva a medias (20-nov) ----------
  // Si alguien llega al paso 2, escribe un correo válido y se va sin pagar, guardamos su reserva (una vez por correo y tour)
  // para que Make le mande UN solo correo con su reserva lista. Clarity 14–20 nov: 13 llegaron al paso 2 y solo 1 pagó.
  var HALF_HOOK = 'https://hook.us2.make.com/pm9fpulxtr8ptub5lwp91qq6f436ephj';
  $$('form.bk').forEach(function (fm) {
    if (fm.dataset.mode !== 'pay') return;
    var em = $('[name=email]', fm); if (!em) return;
    var sent = false, paid = false, tmr = 0;
    var ok = function () {
      var hp = $('[name=website]', fm), v = em.value.trim();
      return fm.classList.contains('st2') && /^[^\s@]+@[^\s@]+\.[a-z]{2,}$/i.test(v) && !(hp && hp.value);
    };
    var val = function (n) { var x = $('[name=' + n + ']', fm); return x && x.value ? String(x.value).trim() : ''; };
    var send = function (why) {
      if (sent || paid || !ok()) return;
      var key = 'epc_half_' + (fm.dataset.slug || '') + '_' + em.value.trim().toLowerCase();
      try { if (localStorage.getItem(key)) { sent = true; return; } localStorage.setItem(key, String(Date.now())); } catch (e) {}
      sent = true; clearTimeout(tmr);
      var pb = $('.pay', fm), m = pb ? (pb.textContent || '').match(/\$[\d,.]+/) : null;
      var body = new URLSearchParams({
        email: em.value.trim(), tour: fm.dataset.tourL || fm.dataset.tour || '', slug: fm.dataset.slug || '', fecha: val('date'),
        adultos: val('adults') || '0', ninos: val('children') || '0', bebes: val('infants') || '0',
        hotel: val('hotel'), whatsapp: val('whatsapp').replace(/[^\d+]/g, '').slice(0, 16), total: m ? m[0] : '', lang: fm.dataset.lang || document.documentElement.lang || 'en',
        pagina: 'https://excursionspuntacana.net' + location.pathname, fuente: SRC, motivo: why
      });
      ev('book_half_saved');
      try {
        if (window.fetch) fetch(HALF_HOOK, { method: 'POST', body: body, keepalive: true, credentials: 'omit', referrerPolicy: 'strict-origin' }).catch(function () {});
        else if (navigator.sendBeacon) navigator.sendBeacon(HALF_HOOK, body);
      } catch (e) {}
    };
    // pulsó "Reservar y pagar" con todo bien: ese camino ya tiene su propio recordatorio, aquí no se guarda nada
    fm.addEventListener('submit', function () { if (ok()) { paid = true; clearTimeout(tmr); } }, true);
    em.addEventListener('change', function () { clearTimeout(tmr); if (ok()) tmr = setTimeout(function () { send('3min'); }, 180000); });
    document.addEventListener('visibilitychange', function () { if (document.visibilityState === 'hidden') send('salio'); });
    window.addEventListener('pagehide', function () { send('cerro'); });
    // 2-dic (Clarity 26-nov→2-dic): 26 llegaron al paso 2 y ~3 enviaron; muchos planean el viaje en PC (EE. UU., 11–37 min).
    // Opción visible para quien aún no paga: guardar la reserva y recibir por correo el link para pagar luego
    // (misma ruta "reserva a medias": Make 7124173 guarda, 7124207 manda UN correo 8 AM–9 PM RD). Sin descuentos ni plazos.
    if (fm.hasAttribute('data-one')) return;
    var payB = $('button.pay', fm); if (!payB) return;
    var LT = { en: ['Not ready to pay? Email me this booking', 'We email you your date, total and the link to pay when you’re ready. No payment now.', 'Saved! We’ll email you this booking with the link to pay (check spam just in case).', 'Write your email above first.'],
      es: ['¿Aún no pagas? Envíame esta reserva por correo', 'Te mandamos por correo tu fecha, el total y el link para pagar cuando quieras. Sin pagar ahora.', '¡Guardada! Te enviamos esta reserva por correo con el link para pagar (revisa spam por si acaso).', 'Primero escribe tu correo arriba.'],
      fr: ['Pas prêt à payer ? Envoyez-moi cette réservation', 'Nous vous envoyons par e-mail la date, le total et le lien pour payer quand vous voulez. Rien à payer maintenant.', 'Enregistrée ! Nous vous envoyons cette réservation par e-mail avec le lien pour payer (vérifiez les spams).', 'Saisissez d’abord votre e-mail ci-dessus.'],
      pt: ['Ainda não vai pagar? Envie esta reserva por e-mail', 'Enviamos por e-mail a data, o total e o link para pagar quando quiser. Nada a pagar agora.', 'Salva! Enviamos esta reserva por e-mail com o link para pagar (confira o spam).', 'Primeiro escreva seu e-mail acima.'],
      de: ['Noch nicht bezahlen? Buchung per E-Mail senden', 'Wir senden Ihnen Datum, Gesamtpreis und den Zahlungslink per E-Mail. Jetzt keine Zahlung.', 'Gespeichert! Wir senden Ihnen diese Buchung mit dem Zahlungslink per E-Mail (bitte auch Spam prüfen).', 'Bitte zuerst oben Ihre E-Mail eingeben.'],
      it: ['Non paghi ora? Inviami questa prenotazione', 'Ti inviamo via email data, totale e il link per pagare quando vuoi. Nessun pagamento ora.', 'Salvata! Ti inviamo questa prenotazione via email con il link per pagare (controlla lo spam).', 'Prima scrivi la tua email qui sopra.'],
      pl: ['Nie płacisz teraz? Wyślij mi tę rezerwację', 'Wyślemy e-mailem datę, kwotę i link do płatności, kiedy zechcesz. Teraz bez płatności.', 'Zapisane! Wyślemy tę rezerwację e-mailem z linkiem do płatności (sprawdź też spam).', 'Najpierw wpisz swój e-mail powyżej.'] }[lg(fm.dataset.lang || document.documentElement.lang)] || null;
    if (!LT) return;
    var box = document.createElement('div'); box.className = 'bk-paylater'; box.style.cssText = 'margin:10px 0 2px;text-align:center';
    var lb = document.createElement('button'); lb.type = 'button'; lb.className = 'later-btn'; lb.textContent = LT[0];
    lb.style.cssText = 'background:none;border:0;padding:6px 4px;color:inherit;font:inherit;font-weight:600;text-decoration:underline;cursor:pointer';
    var lp = document.createElement('p'); lp.style.cssText = 'margin:2px 0 0;font-size:.85em;opacity:.8'; lp.textContent = LT[1];
    var lo = document.createElement('p'); lo.setAttribute('role', 'status'); lo.style.cssText = 'margin:6px 0 0;font-size:.9em;font-weight:600'; lo.hidden = true;
    box.appendChild(lb); box.appendChild(lp); box.appendChild(lo);
    payAnc(payB).insertAdjacentElement('afterend', box);
    var vis = function () { box.hidden = !fm.classList.contains('st2'); };
    vis(); if (window.MutationObserver) new MutationObserver(vis).observe(fm, { attributes: true, attributeFilter: ['class'] });
    lb.addEventListener('click', function () {
      ev('later_click');
      if (!ok()) { em.setAttribute('aria-invalid', 'true'); lo.textContent = LT[3]; lo.hidden = false; try { em.focus(); } catch (e) {} return; }
      em.setAttribute('aria-invalid', 'false');
      send('boton'); ev('later_saved');
      lb.hidden = true; lp.hidden = true; lo.textContent = LT[2]; lo.hidden = false;
    });
  });

  // Reseñas reales junto al botón de pagar (Carlos 30-nov): 2 frases cortas de las reseñas que ya están en la página,
  // con el nombre. Sin enlace a Google y sin decir cuántas hay. Solo en el paso de pagar.
  (function () {
    var rs = document.querySelectorAll('#reviews .rv'); if (!rs.length) return;
    var items = [];
    for (var i = 0; i < rs.length && items.length < 2; i++) {
      var q = rs[i].querySelector('q'), b = rs[i].querySelector('.rv-by b');
      if (!q || !b) continue;
      var full = (q.textContent || '').replace(/\s+/g, ' ').trim(), ss = full.match(/[^.!?]+[.!?]+/g) || [full], t = '';
      for (var k = 0; k < ss.length; k++) { var nx = (t + ' ' + ss[k].trim()).trim(); if (t && nx.length > 110) break; t = nx; }
      if (t.length > 120) t = t.slice(0, 117).replace(/\s+\S*$/, '') + '…';
      var n = (b.textContent || '').trim(); if (t && n) items.push([t, n]);
    }
    if (!items.length) return;
    var st = document.createElement('style');
    st.textContent = '.bk-revs{margin:0 0 10px;padding:0;list-style:none;display:grid;gap:6px}' +
      '.bk-revs li{font-size:.84rem;line-height:1.35;color:var(--ink-2,#33505c);padding:8px 10px;border-radius:10px;background:#F6F9FA;border:1px solid #E3ECEF}' +
      '.bk-revs .s{color:#F5A623;letter-spacing:1px;margin-right:4px}.bk-revs b{color:var(--ink,#0C2836);font-weight:600}' +
      'form.bk:has(.bk-next:not([hidden])) .bk-revs{display:none}';
    document.head.appendChild(st);
    Array.prototype.forEach.call(document.querySelectorAll('form.bk[data-mode="pay"]'), function (f) {
      var btn = f.querySelector('button.pay'); if (!btn || f.querySelector('.bk-revs')) return;
      var ul = document.createElement('ul'); ul.className = 'bk-revs';
      items.forEach(function (it) {
        var li = document.createElement('li'), s = document.createElement('span'), q = document.createElement('span'), b = document.createElement('b');
        s.className = 's'; s.setAttribute('aria-hidden', 'true'); s.textContent = '★★★★★';
        q.textContent = '“' + it[0] + '” — '; b.textContent = it[1];
        li.appendChild(s); li.appendChild(q); li.appendChild(b); ul.appendChild(li);
      });
      payAnc(btn).parentNode.insertBefore(ul, payAnc(btn));
    });
  })();

  // 8-dic "Fecha primero" (Clarity 7 d, móvil): en Saona el 44 % de los toques son pasar fotos y el botón del visor
  // ("Pick a date") tuvo 0 toques; en Party Boat lo más tocado es "Mañana · fecha" porque está en la primera pantalla;
  // en las portadas (fr/ 17 vistas, 7 toques) no hay fecha a la vista. Ahora "¿Cuándo vas?" con Mañana / Pasado mañana /
  // Otra fecha sale donde la gente ya mira: visor de fotos, primera pantalla de la portada y botón principal de las páginas
  // de hotel. Un toque = fecha elegida y reserva abierta. Medir 15-dic: eventos dq_* y qk_start + book_start por visita.
  (function () {
    var mob = function () { return window.matchMedia('(max-width:979px)').matches; };
    var vis = function (el) { return !!(el && el.offsetParent !== null); };
    // a dónde va la fecha: tarjeta rápida (.qk) si se ve; si no, la hoja del móvil; si no, el formulario a la vista
    function target() {
      var q = $('.qk'); if (q && vis(q) && $('.dp-q', q)) return { el: q, sheet: false };
      if (mob() && modal && $('#bk-m .dp-q')) return { el: $('#bk-m'), sheet: true };
      var f = $$('form.bk').filter(function (x) { return vis(x) && $('.dp-q', x); })[0]; return f ? { el: f, sheet: false } : null;
    }
    function go(t, d, src) {
      if (t.sheet) openM();
      var b = d ? $('.dp-qb[data-d="' + d + '"]', t.el) : null;
      if (!t.sheet) { try { t.el.scrollIntoView({ behavior: 'smooth', block: 'center' }); } catch (e) { t.el.scrollIntoView(); } }
      if (b) b.click(); else { var db = $('.dp-btn', t.el); if (db) setTimeout(function () { db.click(); }, t.sheet ? 0 : 350); }
      ev('dq_' + src + (d ? '' : '_other'));
    }
    function strip(src, L, onPick) {
      var t0 = target(); if (!t0) return null;
      var qbs = $$('.dp-qb', $('.dp-q', t0.el)); if (!qbs.length) return null;
      var w = document.createElement('div'); w.className = 'dq dq-' + src;
      var h = document.createElement('p'); h.className = 'dq-h'; h.textContent = X(L, '¿Cuándo vas?', 'When are you going?'); w.appendChild(h);
      var r = document.createElement('div'); r.className = 'dq-r';
      qbs.forEach(function (q) {
        var b = document.createElement('button'); b.type = 'button'; b.className = 'dq-b'; b.innerHTML = q.innerHTML.replace(' · <span', '<span'); /* 8-dic: en columna el ' · ' quedaba colgando */ b.dataset.d = q.dataset.d;
        b.addEventListener('click', function (e) { e.stopPropagation(); if (onPick) onPick(); var t = target(); if (t) go(t, b.dataset.d, src); });
        r.appendChild(b);
      });
      var o = document.createElement('button'); o.type = 'button'; o.className = 'dq-b dq-o'; o.textContent = X(L, 'Otra fecha', 'Other date');
      o.addEventListener('click', function (e) { e.stopPropagation(); if (onPick) onPick(); var t = target(); if (t) go(t, '', src); });
      r.appendChild(o); w.appendChild(r); return w;
    }
    // 1) visor de fotos: las fechas reemplazan al botón "Elige tu fecha" (0 toques en 7 días)
    var lbx = $('.lb'), lbc = lbx && $('.lb-cta', lbx);
    if (lbc) {
      var sl = strip('photo', PL, function () { lbx.hidden = true; document.body.classList.remove('lock'); });
      if (sl) lbc.parentNode.replaceChild(sl, lbc);
    }
    // 2) portada en móvil: fechas en la primera pantalla, encima de "Reservar"
    var hc = $('.offer .hero-cta');
    if (hc && !$('.qk') && vis(hc)) { var sh = strip('home', PL), ot = $('.offer .offer-top'); if (sh) { if (ot && ot.parentNode === hc.parentNode) ot.parentNode.insertBefore(sh, ot.nextSibling); else hc.parentNode.insertBefore(sh, hc); } }
    // 2b) 8-dic noche (Carlos: "Party Boat está vendiendo… hay que poner todos los productos top"): en Party Boat lo más
    // tocado es "Mañana · fecha" en la primera pantalla. Donde la primera pantalla no tiene fechas (Saona ES y Saona VIP,
    // plantilla x-first) un marcador data-dq las pone encima del botón. Medir 15-dic: dq_top.
    $$('[data-dq]').forEach(function (ph) { var s = strip(ph.getAttribute('data-dq'), PL); if (s) ph.parentNode.replaceChild(s, ph); else ph.parentNode.removeChild(ph); });
    // 2c) portada: tours top con precio y "Mañana · fecha" → página del tour con la fecha puesta (?date=). Medir 15-dic: tt_date, tt_open.
    $$('.tt-c[data-href]').forEach(function (c) {
      var a = $('.tt-d', c), href = c.getAttribute('data-href') || '';
      $$('a', c).forEach(function (x) { if (x !== a) x.addEventListener('click', function () { ev('tt_open'); }); });
      if (!a) return;
      var L = PL, d = firstDay(href); if (c.getAttribute('data-nosun') && d.getDay() === 0) d = new Date(d.getFullYear(), d.getMonth(), d.getDate() + 1);
      d = nextSale(href, d);
      var rd = new Date(Date.now() - 4 * 3600 * 1000), today = new Date(rd.getUTCFullYear(), rd.getUTCMonth(), rd.getUTCDate()), k = Math.round((d - today) / 864e5);
      var nm = relName(L, d);
      var loc = { es: 'es-DO', fr: 'fr-FR', pt: 'pt-BR', de: 'de-DE', it: 'it-IT', pl: 'pl-PL' }[lg(L)] || 'en-US', o = {};
      new Intl.DateTimeFormat(loc, { weekday: 'short', day: 'numeric', month: 'short' }).formatToParts(d).forEach(function (x) { o[x.type] = String(x.value).replace(/\.$/, ''); });
      a.href = href.replace('#', '?date=' + iso(d) + '#'); a.textContent = nm ? nm + ' · ' : '';
      var sp = document.createElement('span'); sp.className = 'dp-qd'; sp.textContent = lg(L) === 'en' ? o.weekday + ', ' + o.month + ' ' + o.day : o.weekday + ' ' + o.day + ' ' + o.month; a.appendChild(sp);
      a.addEventListener('click', function () { ev('tt_date'); });
    });
    // 3) páginas de hotel: el botón principal lleva la fecha a la página del tour (?date=) con un toque
    $$('.top-cta a.btn-sea[href*="#bk-side"]').forEach(function (a) {
      var href = a.getAttribute('href') || '', tk = href.charAt(0) === '#' ? location.pathname : href; /* 24-dic: en la página del propio tour el enlace es solo "#bk-side" y no se sabía qué tour era: ofrecía el 25-dic */ if (/samana|private-boat|barco-privado/.test(tk)) return; /* 31-dic: los delfines se pagan desde mañana (27-dic), así que también llevan fechas */
      var L = PL, d0 = firstDay(tk), loc = { es: 'es-DO', fr: 'fr-FR', pt: 'pt-BR', de: 'de-DE', it: 'it-IT', pl: 'pl-PL' }[L] || 'en-US';
      var fQ = new Intl.DateTimeFormat(loc, { weekday: 'short', day: 'numeric', month: 'short' });
      var lab = function (d) { var o = {}; fQ.formatToParts(d).forEach(function (x) { o[x.type] = String(x.value).replace(/\.$/, ''); }); return L === 'en' ? o.weekday + ', ' + o.month + ' ' + o.day : o.weekday + ' ' + o.day + ' ' + o.month; };
      var qn = [X(L, 'Mañana', 'Tomorrow'), X(L, 'Pasado mañana', 'Day after')];
      var w = document.createElement('div'); w.className = 'dq dq-hotel';
      var h = document.createElement('p'); h.className = 'dq-h'; h.textContent = a.textContent.trim() + ' · ' + X(L, '¿Cuándo vas?', 'When are you going?'); w.appendChild(h);
      var r = document.createElement('div'); r.className = 'dq-r';
      // 23-dic: el 24 y el 31-dic ofrecía "25-dic / 1-ene" en la Saona, que no sale (el calendario lo bloquea y el toque quedaba sin fecha)
      var ds = []; for (var i = 0; ds.length < 2 && i < 5; i++) { var di = new Date(d0.getFullYear(), d0.getMonth(), d0.getDate() + i); if (!noSale(tk, di)) ds.push(di); }
      ds.forEach(function (d) {
        var nm = relName(L, d);
        var b = document.createElement('a'); b.className = 'dq-b'; b.href = href.replace('#', (href.indexOf('?') > -1 ? '&' : '?') + 'date=' + iso(d) + '#');
        b.textContent = nm || ''; /* 8-dic: botón en columna, sin ' · ' colgando */ var sp = document.createElement('span'); sp.className = 'dp-qd'; sp.textContent = lab(d); b.appendChild(sp);
        b.addEventListener('click', function () { ev('dq_hotel'); }); r.appendChild(b);
      });
      var o = document.createElement('a'); o.className = 'dq-b dq-o'; o.href = href; o.textContent = X(L, 'Otra fecha', 'Other date');
      o.addEventListener('click', function () { ev('dq_hotel_other'); }); r.appendChild(o);
      w.appendChild(r); a.parentNode.parentNode.insertBefore(w, a.parentNode);
      // 23-dic: en el móvil, si las fechas quedan fuera de la primera pantalla (páginas "Saona desde tu hotel": a 820–1.030 px con
      // 664 visibles), suben justo debajo del título (que ya dice hotel, hora y precio). Texto y botón de siempre no se mueven.
      // Las páginas de zona (tours-from-/excursiones-desde-) no: ahí sube la tabla de tours con su botón Reservar (hp-top).
      // Prueba: tools/check_fechas_primera_pantalla_23dic.js. Medir 30-dic: dq_hotel + dq_hotel_other por visita a esas páginas.
      var h1 = $('main h1');
      if (h1 && mob() && h1.parentNode === w.parentNode && !/(tours-from|excursiones-desde)-/.test(location.pathname) && w.getBoundingClientRect().bottom + window.pageYOffset > window.innerHeight - 40) { h1.parentNode.insertBefore(w, h1.nextSibling); w.className += ' dq-up'; w.style.marginBottom = '16px'; }
    });
    // 3b) 23-dic: "¿Vas mañana? Sí…" es falso el 24-dic y el 31-dic (la Saona no sale el 25-dic ni el 1-ene): ese día se dice la verdad
    // y la próxima salida. En las páginas "mañana" el aviso va debajo del título. Prueba: tools/check_festivos_manana_23dic.js
    (function () {
      var rd = new Date(Date.now() - 4 * 3600 * 1000), tm = new Date(rd.getUTCFullYear(), rd.getUTCMonth(), rd.getUTCDate() + 1);
      var L = PL, hs = (location.pathname.replace(/.*\//, '').match(/^(horseback|paseo-a-caballo|party|snorkel)/) || [])[0]; if (/^paseo/.test(hs)) hs = 'horseback'; // 31-dic: también snorkel y Party Boat
      if (hs && noSale(hs, tm)) { // 29-dic: caballos, 31-dic y 1-ene seguidos: "¿Vas mañana?" es falso y se dice la próxima salida
        var nx = nextSale(hs, tm), fh = new Intl.DateTimeFormat({ es: 'es-DO', fr: 'fr-FR', pt: 'pt-BR', de: 'de-DE', it: 'it-IT', pl: 'pl-PL' }[lg(L)] || 'en-US', { day: 'numeric', month: 'long' });
        var mh = (hs === 'horseback' ? X(L, 'El paseo a caballo no sale el {a}. Próxima salida: {b}. Resérvalo aquí en línea.', 'Horseback riding does not run on {a}. Next departure: {b}. Book it here online.') : X(L, 'Este tour no sale el {a}. Próxima salida: {b}. Resérvalo aquí en línea.', 'This tour does not run on {a}. Next departure: {b}. Book it here online.')).replace('{a}', fh.format(tm)).replace('{b}', fh.format(nx));
        var hp = $$('p.tmrw,p.v2-tom'), hh = $('main h1');
        if (!hp.length && hh) { hp = [document.createElement('p')]; hp[0].className = 'tmrw'; hh.parentNode.insertBefore(hp[0], hh.nextSibling); }
        hp.forEach(function (p) { p.textContent = mh; p.style.fontWeight = '700'; }); return;
      }
      if (!saonaOff(tm) || /vip/.test(location.pathname)) return;
      var f = new Intl.DateTimeFormat({ es: 'es-DO', fr: 'fr-FR', pt: 'pt-BR', de: 'de-DE', it: 'it-IT', pl: 'pl-PL' }[lg(L)] || 'en-US', { day: 'numeric', month: 'long' });
      var msg = X(L, 'Isla Saona no sale el {a}. Próxima salida: {b}. Resérvala aquí en línea.', 'Saona Island does not run on {a}. Next departure: {b}. Book it here online.')
        .replace('{a}', f.format(tm)).replace('{b}', f.format(new Date(tm.getFullYear(), tm.getMonth(), tm.getDate() + 1)));
      var ps = $$(/\/saona-island(\.html)?$/.test(location.pathname) ? 'p.tmrw,p.v2-tom' : 'p.tmrw'); /* 28-dic: también la página de Saona */ ps.forEach(function (p) { p.textContent = msg; p.style.fontWeight = '700'; });
      var h = $('main h1'); if (!ps.length && h && /(saona-tomorrow|isla-saona-manana|excursions-tomorrow|excursiones-punta-cana-manana)/.test(location.pathname)) { var p = document.createElement('p'); p.className = 'tmrw'; p.textContent = msg; p.style.fontWeight = '700'; h.parentNode.insertBefore(p, h.nextSibling); }
    })();
    // 3c) 31-dic: el tour de esta página no sale mañana → debajo de "¿Cuándo vas?" se dice y se enlazan los que sí salen, con la fecha puesta.
    // Dato: /es/horseback-riding.html es la página que más recibe de ChatGPT (5 de 35 en 2 días) y con los caballos cerrados el 31-dic y el 1-ene se iba en 0 s.
    // La lista sale de noSale() + firstDay() (corte de las 10 PM). El 25-dic y el 1-ene no se enlaza ninguno. Samaná no sale los domingos.
    // Prueba: tools/check_manana_si_salen_31dic.js. Medir 4-ene: alt_tour_show, alt_tour_click.
    (function () {
      var f0 = $('form.bk[data-tour]'), hb = f0 ? null : $('.top-cta a.btn-sea[href*="#bk-side"]'), tk = f0 ? tourOf(f0) : hb ? hb.getAttribute('href') : ''; if (!tk) return;
      var rd = new Date(Date.now() - 4 * 3600 * 1000), tm = new Date(rd.getUTCFullYear(), rd.getUTCMonth(), rd.getUTCDate() + 1), sam = /saman[aá]/i;
      var cerr = function (t) { return noSale(t, tm) || (sam.test(t) && tm.getDay() === 0); };
      if (!cerr(tk)) return;
      var N = { 'saona-island': ['Saona Island', 'Isla Saona', 'Île Saona', 'Ilha Saona', 'Insel Saona', 'Isola Saona', 'Wyspa Saona'], 'party-boat': ['Party Boat', 'Party Boat', 'Party Boat', 'Party Boat', 'Party Boat', 'Party Boat', 'Party Boat'],
        'snorkeling-punta-cana': ['Snorkeling', 'Snorkel', 'Snorkeling', 'Snorkel', 'Schnorcheln', 'Snorkeling', 'Snorkeling'], 'catalina-island': ['Catalina Island', 'Isla Catalina', 'Île Catalina', 'Ilha Catalina', 'Insel Catalina', 'Isola Catalina', 'Wyspa Catalina'],
        'dolphin-explorer': ['Swim with dolphins', 'Nado con delfines', 'Nager avec les dauphins', 'Nado com golfinhos', 'Schwimmen mit Delfinen', 'Nuoto con i delfini', 'Pływanie z delfinami'], 'buggy': ['Dune buggy', 'Buggy', 'Buggy', 'Buggy', 'Buggy', 'Buggy', 'Buggy'],
        'horseback-riding': ['Horseback riding', 'Paseo a caballo', 'Balade à cheval', 'Passeio a cavalo', 'Reiten', 'Passeggiata a cavallo', 'Jazda konna'], 'santo-domingo': ['Santo Domingo', 'Santo Domingo', 'Saint-Domingue', 'Santo Domingo', 'Santo Domingo', 'Santo Domingo', 'Santo Domingo'] };
      var ix = ['en', 'es', 'fr', 'pt', 'de', 'it', 'pl'].indexOf(PL), fest = saonaOff(tm);
      var ok = Object.keys(N).filter(function (k) { return !cerr(k) && firstDay(k) <= tm && !fest; }).slice(0, 4);
      var at = f0 ? [$('.offer .dq'), $('.qk .dp-q'), $('.offer .hero-cta')].concat($$('form.bk .fld.dp')).filter(vis)[0] : $('.dq-hotel'); if (!ok.length || !at) return;
      var p = document.createElement('p'); p.className = 'alt-tm'; p.textContent = X(PL, 'Mañana, {a}, este tour no sale. Sí salen: ', 'Tomorrow, {a}, this tour does not run. These do: ')
        .replace('{a}', new Intl.DateTimeFormat({ es: 'es-DO', fr: 'fr-FR', pt: 'pt-BR', de: 'de-DE', it: 'it-IT', pl: 'pl-PL' }[PL] || 'en-US', { day: 'numeric', month: 'long' }).format(tm));
      ok.forEach(function (k, i) { if (i) p.appendChild(document.createTextNode(' · ')); var a = document.createElement('a'); a.href = k + '.html?date=' + iso(tm) + '#bk-side'; a.textContent = N[k][ix];
        a.addEventListener('click', function () { ev('alt_tour_click'); ev('alt_tour_click_' + k); }); p.appendChild(a); });
      at.parentNode.insertBefore(p, at.classList.contains('hero-cta') ? at : at.nextSibling); ev('alt_tour_show');
    })();
    // 24-dic: páginas de fechas (tools/fechas_tours_24dic.py): se esconden los días que ya no se pueden reservar
    $$('tr[data-d]').forEach(function (r) { var k = $('a[href*="date="]', r); if (r.getAttribute('data-d') < iso(firstDay(k ? k.getAttribute('href') : ''))) r.hidden = true; });
    // 4) llegada con ?date= (desde la página de hotel): la fecha ya elegida y la reserva a la vista
    try {
      var qd = new URLSearchParams(location.search).get('date');
      if (qd && /^\d{4}-\d{2}-\d{2}$/.test(qd)) {
        var sent = false, put = function () { var n = 0; ['.qk', '#bk-m', '#bk-side'].forEach(function (sel) { var r = $(sel), b = r && $('.dp-qb[data-d="' + qd + '"]', r); if (b && b.getAttribute('aria-pressed') !== 'true') { b.click(); n++; } });
          if (!n) $$('form.bk').forEach(function (fm) { var di = $('[name=date]', fm); if (fm._dp && di && !di.value && qd >= tomorrow(tourOf(fm))) { fm._dp.pick(qd); if (di.value) n++; } });
          if (n && !sent) { sent = true; if (/[?&]utm_source=share(&|$)/.test(location.search)) ev('share_arrive'); else ev('dq_arrive'); } };
        // dos pasadas: al cargar y después de que se abra la hoja de reserva por el #bk-side de la URL
        setTimeout(put, 120); window.addEventListener('load', function () { setTimeout(put, 700); });
      }
    } catch (e) {}
    // medición: tocar la tarjeta rápida del móvil (.qk) no contaba como inicio (book_start solo mira form.bk)
    $$('.qk').forEach(function (q) { var once = false; q.addEventListener('click', function () { if (!once) { once = true; ev('qk_start'); } }, true); });
  })();

  // Reseñas: se leen en la página; ya no abren Google (Carlos 24-nov: sacaba al visitante del flujo de reserva).
  // 4-dic: la pagina de hotel lleva el hotel hasta el formulario de reserva. ChatGPT manda a la gente a /tours-from-<hotel>;
  // asi no tienen que volver a escribir el hotel y ven su hora de recogida al llegar al paso 2.
  // 13-dic: páginas de hotel = aterrizaje n.º 1 de ChatGPT, pero la 1.ª pantalla solo mostraba la Saona y el scroll medio era 12–22 %.
  // La tabla "Tours y horas de recogida" sube justo debajo del H1 (antes de la intro) y cada tour lleva directo a su reserva (#bk-side, hotel ya guardado).
  (function () {
    try {
      if (!/(^|\/)(tours-from-|excursiones-desde-)/.test(location.pathname)) return;
      var intro = document.querySelector('.intro.big'), tb = document.querySelector('.art-tbl'), h2 = tb && tb.previousElementSibling;
      if (!intro || !tb || !h2 || h2.tagName !== 'H2' || !tb.querySelector('thead')) return;
      var L = lg(document.documentElement.lang), BK = { es: 'Reservar', en: 'Book', fr: 'Réserver', pt: 'Reservar', de: 'Buchen', it: 'Prenota', pl: 'Rezerwuj' }[L] || 'Book';
      intro.parentNode.insertBefore(h2, intro); intro.parentNode.insertBefore(tb, intro);
      h2.classList.add('hp-top'); tb.classList.add('hp-top');
      tb.querySelectorAll('tbody tr').forEach(function (tr) {
        var a = tr.querySelector('td a[href]'); if (!a) return;
        var slug = (a.getAttribute('href').split('/').pop() || '').replace('.html', '');
        a.setAttribute('href', a.getAttribute('href').split('#')[0] + '#bk-side');
        var last = tr.lastElementChild, b = document.createElement('a');
        b.className = 'hp-bk'; b.href = a.getAttribute('href'); b.textContent = BK + ' ›';
        last.appendChild(document.createElement('br')); last.appendChild(b);
        [a, b].forEach(function (x) { x.addEventListener('click', function () { ev('hp_tour'); ev('hp_tour_' + slug); }); });
      });
      ev('hp_top_shown');
    } catch (e) {}
  })();
  // 29-dic: la miga de las páginas de cadena dice "Ab Hard Rock", "Depuis Dreams Onyx", "Z Barceló", "Saindo de Riu", "Da Riu", y así llegaba al ticket.
  // Secrets Cap Cana decía solo "Secrets" (sin zona, precio de Bávaro) y las páginas por país escribían "Argentina" como hotel.
  // Prueba: tools/check_hotel_miga_29dic.js.
  function hotelMiga(p, t) {
    if (/desde-(argentina|chile|colombia|ecuador|espana|mexico|paraguay|peru|uruguay|cancun|punta-cana)\.|from-(cancun|punta-cana)\./.test(p)) return '';
    if (/from-secrets-cap-cana|desde-secrets-cap-cana/.test(p)) return 'Secrets Cap Cana';
    if (/from-hyatt-cap-cana|desde-hyatt-cap-cana/.test(p)) return 'Hyatt Ziva Cap Cana';
    return t.replace(/^(From|Desde|Depuis|Ab|Da|Z|Saindo d[eo])\s+/i, '');
  }
  (function () {
    var KEY = 'epc_hotel', p = location.pathname, h = '';
    try {
      if (/(tours-from-|excursiones-desde-|-from-|-desde-)/.test(p) && !/(hotel|airbnb|cruise|crucero)/i.test(p)) {
        var cr = document.querySelectorAll('.art-crumb span:not([aria-hidden])');
        h = cr.length ? hotelMiga(p, cr[cr.length - 1].textContent.trim()) : '';
        if (h) sessionStorage.setItem(KEY, h);
      }
      var q = new URLSearchParams(location.search).get('hotel');
      if (q) { h = q.slice(0, 80); sessionStorage.setItem(KEY, h); }
      if (!h) h = sessionStorage.getItem(KEY) || '';
    } catch (e) { }
    if (!h) return;
    document.querySelectorAll('form [name=hotel]').forEach(function (inp) {
      if (inp.value.trim()) return;
      var r = inp.form ? inp.form.querySelector('input[value=hotel]') : null;
      if (r && !r.checked) { r.checked = true; r.dispatchEvent(new Event('change', { bubbles: true })); }
      inp.value = h; inp.dispatchEvent(new Event('input', { bubbles: true })); inp.dispatchEvent(new Event('change', { bubbles: true }));
    });
  })();
})();
