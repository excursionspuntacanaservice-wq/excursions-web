/* Página de alta de socios referidores (socios.html). El código se arma aquí (NOMBRE + 2 últimos dígitos del WhatsApp)
   para mostrar el link al momento; Make 7251786 lo guarda en la pestaña Socios del Sheet y avisa a info@.
   Formato del código: letras + 2 dígitos. Nunca 4+ dígitos (eso es el código viejo que sube el precio a $85). */
(function () {
  'use strict';
  var HOOK = 'https://hook.us2.make.com/kjm04iovrfqp1i93svgcip4n8b4lgea8', WA = '18299621705', SITE = 'https://excursionspuntacana.net/';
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
  try { start = new URLSearchParams(location.search).get('lang') || localStorage.getItem('sc_lang') || ((navigator.language || '').slice(0, 2) === 'es' ? 'es' : 'en'); } catch (e) {}
  setLang(start === 'en' ? 'en' : 'es');

  function makeCode(name, phone) {
    var w = (name || '').trim().split(/\s+/)[0] || '';
    w = w.normalize ? w.normalize('NFD').replace(/[̀-ͯ]/g, '') : w;
    w = w.toUpperCase().replace(/[^A-Z]/g, '').slice(0, 8);
    if (w.length < 2) w = 'SOCIO';
    var d = (phone || '').replace(/\D/g, '');
    return w + (d.length >= 2 ? d.slice(-2) : String(10 + Math.floor(Math.random() * 90)));
  }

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
    var code = makeCode(g('nombre'), digits);
    var body = new URLSearchParams({ codigo: code, nombre: g('nombre'), whatsapp: digits.length === 10 ? '1' + digits : digits, email: g('email'),
      hotel: g('hotel'), puesto: g('puesto'), lang: L, website: g('website') });
    var btn = f.querySelector('button[type=submit]'); btn.disabled = true;
    // El link se muestra aunque Make tarde o falle: el código ya sirve; si no llegó, Carlos lo ve igual en la primera venta.
    fetch(HOOK, { method: 'POST', body: body, credentials: 'omit', referrerPolicy: 'strict-origin' }).catch(function () {}).then(function () { show(code); });
  });

  try { var saved = localStorage.getItem('sc_code'); if (saved && /^[A-Z]{2,10}[0-9]{2}$/.test(saved)) show(saved); } catch (e) {}
})();
