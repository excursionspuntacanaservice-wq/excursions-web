/* Página OCULTA (noindex, fuera del sitemap) para organizadores de spring break (Carlos 9-dic). Mismo sistema de socios
   (sofia-bot /socios/alta, comisión automática US$10/adulto); su link apunta a la página de grupos spring break. */
(function () {
  'use strict';
  var API = 'https://sofia-bot-0s0d.onrender.com/socios/alta', WA = '18299621705', PAGE = 'https://excursionspuntacana.net/punta-cana-spring-break-party-boat.html';
  var $ = function (s) { return document.querySelector(s); };
  var ZW = ['​', '‌', '‍', '⁠'], ZA = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789';
  function zw(c) { var o = '⁤'; for (var k = 0; k < c.length; k++) { var n = ZA.indexOf(c[k]); if (n < 0) continue; o += ZW[(n >> 4) & 3] + ZW[(n >> 2) & 3] + ZW[n & 3]; } return o + '⁤'; }
  function show(code) {
    var link = PAGE + '?r=' + code;
    var waG = 'https://wa.me/' + WA + '?text=' + encodeURIComponent("Hi! Spring break group for the party boat: people / dates / hotels: " + zw(code));
    $('#og-link').textContent = link;
    $('#og-act').href = 'https://wa.me/' + WA + '?text=' + encodeURIComponent('Hi Sofía, I want to activate my partner account ✅' + zw(code));
    $('#og-txt').value = 'Spring break in Punta Cana 🌴 Party boat with open bar (18+), about 3 hours, pickup at our hotel. ' +
      '$65 per person, $55 if we are 30+, $50 if we are 50+. Free cancellation up to 24 h before, card payment.\n\nBook here: ' + link + '\nOr on WhatsApp: ' + waG;
    $('#og-form').hidden = true; $('#og-out').hidden = false;
    try { localStorage.setItem('og_code', code); } catch (e) {}
  }
  var f = $('#og-form'), msg = $('#og-msg');
  if (!f) return;
  $('#og-copy').addEventListener('click', function () { var t = $('#og-txt'); if (navigator.clipboard) navigator.clipboard.writeText(t.value); else { t.select(); document.execCommand('copy'); } this.textContent = 'Copied'; });
  f.addEventListener('submit', function (e) {
    e.preventDefault();
    var g = function (n) { var x = f.querySelector('[name=' + n + ']'); return x ? String(x.value || '').trim() : ''; };
    var digits = g('whatsapp').replace(/\D/g, '');
    if (!g('nombre') || digits.length < 10 || !g('hotel') || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(g('email')) || !f.querySelector('[name=ok]').checked) {
      msg.textContent = 'Please fill in every field (WhatsApp with country code) and tick the box.'; msg.hidden = false; return;
    }
    msg.hidden = true;
    var btn = f.querySelector('button[type=submit]'); btn.disabled = true;
    var fail = function () { btn.disabled = false; msg.textContent = 'It did not go through. Try again in a minute or write to us on WhatsApp +1 (829) 962-1705.'; msg.hidden = false; };
    fetch(API, { method: 'POST', headers: { 'Content-Type': 'application/json' }, credentials: 'omit', body: JSON.stringify({
      nombre: g('nombre'), whatsapp: digits.length === 10 ? '1' + digits : digits, email: g('email'), hotel: g('hotel'),
      puesto: g('puesto'), lang: 'en', website: g('website'), fuente: 'organizador-sb' }) })
      .then(function (r) { return r.json(); }).then(function (j) { if (j && j.ok && j.code) show(j.code); else fail(); }, fail);
  });
})();
