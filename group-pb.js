/* Portal OCULTO de grupo Party Boat (Carlos 9-dic): grupo de Sarah, feb 2027. Cada persona paga lo suyo a $50 (precio fijado en el
   servidor: Make 7374200, webhook propio; el checkout normal 6697046 no se toca). Fecha por ?d=2027-02-17 o 2027-02-18. */
(function () {
  'use strict';
  var HOOK = 'https://hook.us2.make.com/vq7oak0e5iulnhe99r1zuv17pbwx0dgg', PP = 50, OK = { '2027-02-17': 'Wednesday, February 17, 2027', '2027-02-18': 'Thursday, February 18, 2027' };
  var $ = function (s) { return document.querySelector(s); };
  /* Plazo real del grupo (Carlos 9-dic): 2 semanas para que todos paguen y coordinar las 3 recogidas. */
  var DL = Date.parse('2026-12-24T03:59:00Z'), cdEl = $('#gp-cd');
  var tick = function () { if (!cdEl) return; var ms = DL - Date.now(); if (ms <= 0) { cdEl.textContent = 'Sarah\'s deadline has passed, but late bookings are still open while there is room on the boat. You can still book your spot below.'; return; }
    var d = Math.floor(ms / 864e5), h = Math.floor(ms % 864e5 / 36e5), m = Math.floor(ms % 36e5 / 6e4); cdEl.textContent = (d ? d + ' day' + (d > 1 ? 's ' : ' ') : '') + h + ' h ' + m + ' min left'; };
  tick(); setInterval(tick, 30000);
  var f = $('#gp-form'); if (!f) return;
  var d = new URLSearchParams(location.search).get('d') || '';
  if (!OK[d]) { f.hidden = true; $('#gp-closed').hidden = false; return; }
  $('#gp-date').textContent = OK[d];
  var g = function (n) { var x = f.querySelector('[name=' + n + ']'); return x ? String(x.value || '').trim() : ''; };
  var tot = function () { $('#gp-tot').textContent = 'Total: US$' + (PP * (parseInt(g('adults'), 10) || 1)); };
  f.querySelector('[name=adults]').addEventListener('change', tot); tot();
  var msg = $('#gp-msg'), btn = $('#gp-btn');
  f.addEventListener('submit', function (e) {
    e.preventDefault();
    var wa = g('whatsapp').replace(/\D/g, '');
    if (g('name').length < 2 || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(g('email')) || wa.length < 10 || !g('hotel')) {
      msg.textContent = 'Please fill in every field (WhatsApp with country code).'; msg.hidden = false; return;
    }
    msg.hidden = true; btn.disabled = true; btn.textContent = 'Opening secure payment…';
    var fail = function () { btn.disabled = false; btn.textContent = 'Pay my spot securely'; msg.textContent = 'It did not go through. Try again in a minute or message us on WhatsApp +1 (829) 962-1705.'; msg.hidden = false; };
    fetch(HOOK, { method: 'POST', headers: { 'Content-Type': 'application/json' }, credentials: 'omit', body: JSON.stringify({
      tour: 'Party Boat', slug: 'party-boat', date: d, adults: parseInt(g('adults'), 10) || 1, children: 0, infants: 0,
      name: g('name'), email: g('email'), whatsapp: wa.length === 10 ? '1' + wa : wa, hotel: g('hotel'), lang: 'en',
      website: g('website'), fuente: 'grupo:SARAHFEB | portal grupo ' + d
    }) }).then(function (r) { return r.json(); }).then(function (j) {
      if (j && j.ok && /^https:\/\/checkout\.stripe\.com\//.test(j.url)) { try { if (typeof clarity === 'function') clarity('event', 'grupo_pagar'); } catch (e) {} location.href = j.url; } else fail();
    }).catch(fail);
  });
})();
