/* Página OCULTA de alta de socios referidores (partners.html: noindex, sin enlaces, fuera del sitemap). Carlos 4-dic 10 AM.
   Sofía (sofia-bot /socios/alta) crea el código (NOMBRE + 2 últimos dígitos del WhatsApp, único) y lo manda a Make 7251786
   (pestaña Socios del Sheet + correos). El socio activa su código escribiendo "ALTA CODIGO" a Sofía por WhatsApp: desde ahí
   le llegan las alertas de venta y puede escribir "mis ventas". Nunca 4+ dígitos (código viejo que sube el precio a $85). */
(function () {
  'use strict';
  var API = 'https://sofia-bot-0s0d.onrender.com/socios/alta', WA = '18299621705', SITE = 'https://excursionspuntacana.net/';
  var L = 'es';
  var $ = function (s) { return document.querySelector(s); };
  var $$ = function (s) { return Array.prototype.slice.call(document.querySelectorAll(s)); };

  function setLang(l) {
    L = l; document.documentElement.lang = l;
    $$('[data-lang]').forEach(function (s) { s.hidden = s.getAttribute('data-lang') !== l; });
    $$('.sc-lang button').forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-l') === l ? 'true' : 'false'); });
    $$('[data-t]').forEach(function (n) { var p = n.getAttribute('data-t').split('|'); n.textContent = l === 'en' ? p[1] : p[0]; });
    try { localStorage.setItem('sc_lang', l); } catch (e) {}
  }
  $$('.sc-lang button').forEach(function (b) { b.addEventListener('click', function () { setLang(b.getAttribute('data-l')); }); });
  var start = 'es';
  try { start = new URLSearchParams(location.search).get('lang') || localStorage.getItem('sc_lang') || 'es'; } catch (e) {} // público: trabajadores de RD → español por defecto
  setLang(start === 'en' ? 'en' : 'es');

  function show(code) {
    var link = SITE + '?r=' + code;
    var en = 'Hi! For Saona Island or any other tour in Punta Cana, this is the company I recommend 🌴\n' +
      'Hotel pickup, you pay online by card, ticket by email and free cancellation up to 24 hours before.\n' +
      'Book here: ' + link + '\n' +
      'Or on WhatsApp: +1 (829) 962-1705 (mention code ' + code + ')';
    var es = '¡Hola! Para Isla Saona o cualquier excursión en Punta Cana, esta es la empresa que te recomiendo 🌴\n' +
      'Te recogen en tu hotel, pagas en línea con tarjeta, te llega el ticket por correo y puedes cancelar gratis hasta 24 horas antes.\n' +
      'Reserva aquí: ' + link + '\n' +
      'O por WhatsApp: +1 (829) 962-1705 (di el código ' + code + ')';
    $('#sc-code').textContent = code;
    $('#sc-activar').href = 'https://wa.me/' + WA + '?text=' + encodeURIComponent('ALTA ' + code);
    $('#sc-link').textContent = link;
    $('#sc-en').value = en; $('#sc-es').value = es;
    $('#sc-wa-en').href = 'https://wa.me/?text=' + encodeURIComponent(en);
    $('#sc-wa-es').href = 'https://wa.me/?text=' + encodeURIComponent(es);
    $('#sc-form').hidden = true; $('#sc-out').hidden = false; try { $('#alta').scrollIntoView({ behavior: 'smooth' }); } catch (e) {}
    try { localStorage.setItem('sc_code', code); } catch (e) {}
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
      hotel: g('hotel'), puesto: g('puesto'), lang: L, website: g('website'), code: pre };
    var btn = f.querySelector('button[type=submit]'); btn.disabled = true;
    var fail = function () { btn.disabled = false; msg.textContent = L === 'en' ? 'It did not go through. Try again in a minute or write to us on WhatsApp +1 (829) 962-1705.' : 'No se pudo registrar. Inténtalo en un minuto o escríbenos por WhatsApp al +1 (829) 962-1705.'; msg.hidden = false; };
    fetch(API, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body), credentials: 'omit' })
      .then(function (r) { return r.json(); })
      .then(function (j) { if (j && j.ok && j.code) show(j.code); else fail(); }, fail);
  });

  try { var saved = localStorage.getItem('sc_code'); if (saved && /^[A-Z]{3,12}[0-9]{0,2}$/.test(saved)) show(saved); } catch (e) {}
})();
