/* Página OCULTA de alta de socios referidores (partners.html: noindex, sin enlaces, fuera del sitemap). Carlos 4-dic 10 AM.
   Sofía (sofia-bot /socios/alta) crea un identificador interno opaco y lo manda a Make 7251786 (pestaña Socios + correos).
   El socio NUNCA ve ni dice un código (Carlos 10:31): su link y su QR rastrean solos; en WhatsApp viaja invisible.
   Activa sus avisos enviando el mensaje ya escrito a Sofía (o tocando "Activar" en la plantilla). */
(function () {
  'use strict';
  var API = 'https://sofia-bot-0s0d.onrender.com/socios/alta', WA = '18299621705', SITE = 'https://excursionspuntacana.net/';
  var L = 'es', Q = {}; try { Q = new URLSearchParams(location.search); } catch (e) {}
  var clean = function (x) { return String(x || '').toUpperCase().replace(/[^A-Z0-9]/g, '').slice(0, 14); };
  var INV = clean(Q.get && Q.get('inv')), SRC = String((Q.get && (Q.get('src') || Q.get('utm_source'))) || '').slice(0, 30);
  if (INV) { try { localStorage.setItem('sc_inv', INV); } catch (e) {} } else { try { INV = clean(localStorage.getItem('sc_inv')); } catch (e) {} }
  var $ = function (s) { return document.querySelector(s); };
  var $$ = function (s) { return Array.prototype.slice.call(document.querySelectorAll(s)); };

  function setLang(l) {
    L = l; document.documentElement.lang = l;
    $$('[data-lang]').forEach(function (s) { s.hidden = s.getAttribute('data-lang') !== l; });
    $$('.sc-lang button').forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-l') === l ? 'true' : 'false'); });
    $$('[data-t]').forEach(function (n) { var p = n.getAttribute('data-t').split('|'); n.textContent = l === 'en' ? p[1] : p[0]; });
    $$('[data-tl]').forEach(function (n) { var p = n.getAttribute('data-tl').split('|'); n.label = l === 'en' ? p[1] : p[0]; });
    var iv = $('#sc-inv'); if (iv && INV) { iv.hidden = false; iv.textContent = l === 'en' ? 'A coworker invited you. Sign up below and you get your own link and QR card.' : 'Te invitó un compañero. Regístrate abajo y recibes tu propio link y tu tarjeta QR.'; }
    try { localStorage.setItem('sc_lang', l); } catch (e) {}
  }
  $$('.sc-lang button').forEach(function (b) { b.addEventListener('click', function () { setLang(b.getAttribute('data-l')); }); });
  var start = 'es';
  try { start = new URLSearchParams(location.search).get('lang') || localStorage.getItem('sc_lang') || 'es'; } catch (e) {} // público: trabajadores de RD → español por defecto
  setLang(start === 'en' ? 'en' : 'es');
  try { var fsel = document.querySelector('select[name=fuente]'); if (fsel && SRC === 'wa') fsel.value = 'wa'; } catch (e) {} // viene del filtro de Sofía (8-dic)

  var ZW = ['​', '‌', '‍', '⁠'], ZA = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789';
  function zw(c) { var o = '⁤'; for (var k = 0; k < c.length; k++) { var n = ZA.indexOf(c[k]); if (n < 0) continue; o += ZW[(n >> 4) & 3] + ZW[(n >> 2) & 3] + ZW[n & 3]; } return o + '⁤'; }
  // Nada de códigos a la vista (Carlos 4-dic 10:31): el link y el QR rastrean solos; en WhatsApp el código va invisible.
  function show(code, lk, act) {
    var link = /^https:\/\/excursionspuntacana\.net\/[a-z0-9-]*(\.html)?\?r=[A-Z0-9]+$/.test(lk || '') ? lk : SITE + '?r=' + code;
    var waEn = 'https://wa.me/' + WA + '?text=' + encodeURIComponent("Hi! I'd like info about tours in Punta Cana" + zw(code));
    var waEs = 'https://wa.me/' + WA + '?text=' + encodeURIComponent('¡Hola! Quiero información de excursiones en Punta Cana' + zw(code));
    var en = 'Hi! 🌴 For your excursions in Punta Cana, this is the tour provider I recommend: Excursions Punta Cana.\n\n' +
      '✅ Direct prices: Saona Island from US$75 per adult, less than the hotel tour desk\n✅ Pickup at your hotel\n✅ Secure card payment (Apple Pay / Google Pay)\n✅ Ticket by email and WhatsApp\n✅ Free cancellation up to 24 hours before\n\n' +
      'Book here: ' + link + '\nOr on WhatsApp: ' + waEn;
    var es = '¡Hola! 🌴 Para tus excursiones en Punta Cana, este es el proveedor de excursiones que recomiendo: Excursions Punta Cana.\n\n' +
      '✅ Precios directos: Isla Saona desde US$75 por adulto, menos que en el tour desk del hotel\n✅ Recogida en tu hotel\n✅ Pago seguro con tarjeta (Apple Pay / Google Pay)\n✅ Ticket por correo y WhatsApp\n✅ Cancelación gratis hasta 24 horas antes\n\n' +
      'Reserva aquí: ' + link + '\nO por WhatsApp: ' + waEs;
    var card = 'https://sofia-bot-0s0d.onrender.com/socios/tarjeta/' + code + '.jpg'; $('#sc-card').src = card; $('#sc-card-dl').href = card + '?dl=1';
    $('#sc-activar').href = 'https://wa.me/' + WA + '?text=' + encodeURIComponent((L === 'en' ? 'Hi Sofía, I want to activate my partner account ✅' : 'Hola Sofía, quiero activar mi cuenta de socio ✅') + zw(code));
    var ab = $('#sc-act'); if (ab) { // ya activo (vino del chat con Sofía): no pedir otro paso, avisar que ya le escribimos
      if (act) ab.innerHTML = '<p><b>' + (L === 'en' ? '✅ Your alerts are on.' : '✅ Tus avisos ya están activos.') + '</b><br>' + (L === 'en' ? 'Sofía just sent you everything on WhatsApp: your link, the messages to forward and your QR card.' : 'Sofía ya te mandó todo por WhatsApp: tu link, los mensajes para reenviar y tu tarjeta QR.') + '</p>';
    }
    $('#sc-link').textContent = link;
    $('#sc-en').value = en; $('#sc-es').value = es;
    $('#sc-wa-en').href = 'https://wa.me/?text=' + encodeURIComponent(en);
    $('#sc-wa-es').href = 'https://wa.me/?text=' + encodeURIComponent(es);
    $('#sc-form').hidden = true; $('#sc-out').hidden = false; try { $('#alta').scrollIntoView({ behavior: 'smooth' }); } catch (e) {}
    try { localStorage.setItem('sc_code', code); localStorage.setItem('sc_link', link); if (act) localStorage.setItem('sc_act', '1'); } catch (e) {}
  }

  $$('[data-copy]').forEach(function (b) {
    b.addEventListener('click', function () {
      var n = document.getElementById(b.getAttribute('data-copy')), t = n.value !== undefined ? n.value : n.textContent;
      var done = function () { var o = b.textContent; b.textContent = L === 'en' ? 'Copied' : 'Copiado'; setTimeout(function () { b.textContent = o; }, 1500); };
      if (navigator.clipboard) navigator.clipboard.writeText(t).then(done, function () {}); else { if (n.select) { n.select(); document.execCommand('copy'); done(); } }
    });
  });

  var f = $('#sc-form'), msg = $('#sc-msg');
  f.addEventListener('submit', function (e) {
    e.preventDefault();
    var g = function (n) { var x = f.querySelector('[name=' + n + ']'); return x ? String(x.value || '').trim() : ''; };
    var phone = g('whatsapp').replace(/[^\d+]/g, ''), digits = phone.replace(/\D/g, '');
    var bad = !g('nombre') || digits.length < 10 || !g('hotel') || !g('puesto') || !f.querySelector('[name=ok]').checked ||
      (g('email') && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(g('email')));
    if (bad) { msg.textContent = L === 'en' ? 'Please fill in every field (WhatsApp with country code) and tick the box.' : 'Completa todos los campos (WhatsApp con código de país) y marca la casilla.'; msg.hidden = false; return; }
    msg.hidden = true;
    var pre = ''; try { pre = (new URLSearchParams(location.search).get('c') || '').toUpperCase().replace(/[^A-Z0-9]/g, ''); } catch (e) {}
    var body = { nombre: g('nombre'), whatsapp: digits.length === 10 ? '1' + digits : digits, email: g('email'),
      hotel: g('hotel'), puesto: g('puesto'), lang: L, website: g('website'), code: pre, inv: INV, fuente: g('fuente') || SRC };
    var btn = f.querySelector('button[type=submit]'); btn.disabled = true;
    var fail = function () { btn.disabled = false; msg.textContent = L === 'en' ? 'It did not go through. Try again in a minute or write to us on WhatsApp +1 (829) 962-1705.' : 'No se pudo registrar. Inténtalo en un minuto o escríbenos por WhatsApp al +1 (829) 962-1705.'; msg.hidden = false; };
    fetch(API, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body), credentials: 'omit' })
      .then(function (r) { return r.json(); })
      .then(function (j) { if (j && j.ok && j.code) show(j.code, j.link, !!j.activado); else fail(); }, fail);
  });

  try { var saved = localStorage.getItem('sc_code'); if (saved && /^[A-Z]{3,12}[0-9]{0,2}$/.test(saved)) show(saved, localStorage.getItem('sc_link'), localStorage.getItem('sc_act') === '1'); } catch (e) {}
  // Si cambia de idioma con la tarjeta abierta, el texto de activación sigue su idioma.
  $$('.sc-lang button').forEach(function (b) { b.addEventListener('click', function () { try { var c = localStorage.getItem('sc_code'); if (c && !$('#sc-out').hidden) show(c, localStorage.getItem('sc_link'), localStorage.getItem('sc_act') === '1'); } catch (e) {} }); });
})();
