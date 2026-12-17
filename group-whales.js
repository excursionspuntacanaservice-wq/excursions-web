/* Portal OCULTO grupo privado de ballenas (Carlos 16-dic): Travel With Class, 17 adultos, sáb 6-feb-2027, Dreams Playa Esmeralda.
   Una persona paga todo (US$4,000) o cada uno su parte (US$235.30). Precio fijado en el servidor: Make 7482938 (webhook propio;
   el checkout normal 6697046 no se toca). */
(function () {
  'use strict';
  var HOOK = 'https://hook.us2.make.com/tb2otuam5wpf0gcsduep55nymvyoy6le', PP = 235.3, ALL = 4000;
  var $ = function (s) { return document.querySelector(s); };
  var f = $('#gw-form'); if (!f) return;
  var g = function (n) { var x = f.querySelector('[name=' + n + ']'); return x ? String(x.value || '').trim() : ''; };
  var mode = function () { var r = f.querySelector('[name=mode]:checked'); return r ? r.value : 'all'; };
  var money = function (v) { return 'US$' + v.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 }); };
  var tot = function () { var m = mode(); $('#gw-ad').hidden = m === 'all';
    $('#gw-tot').textContent = 'Total: ' + money(m === 'all' ? ALL : Math.round(PP * (parseInt(g('adults'), 10) || 1) * 100) / 100); };
  f.addEventListener('change', tot); tot();
  var msg = $('#gw-msg'), btn = $('#gw-btn');
  f.addEventListener('submit', function (e) {
    e.preventDefault();
    var wa = g('whatsapp').replace(/\D/g, '');
    if (g('name').length < 2 || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(g('email')) || wa.length < 10) {
      msg.textContent = 'Please fill in every field (WhatsApp with country code).'; msg.hidden = false; return;
    }
    msg.hidden = true; btn.disabled = true; btn.textContent = 'Opening secure payment…';
    var fail = function () { btn.disabled = false; btn.textContent = 'Pay securely'; msg.textContent = 'It did not go through. Try again in a minute or message us on WhatsApp +1 (829) 962-1705.'; msg.hidden = false; };
    fetch(HOOK, { method: 'POST', headers: { 'Content-Type': 'application/json' }, credentials: 'omit', body: JSON.stringify({
      mode: mode(), adults: mode() === 'all' ? 17 : (parseInt(g('adults'), 10) || 1), children: 0, date: '2027-02-06',
      name: g('name'), email: g('email'), whatsapp: wa.length === 10 ? '1' + wa : wa, lang: 'en',
      website: g('website'), fuente: 'grupo:WHALESTEPH | portal ballenas ' + mode()
    }) }).then(function (r) { return r.json(); }).then(function (j) {
      if (j && j.ok && /^https:\/\/checkout\.stripe\.com\//.test(j.url)) { try { if (typeof clarity === 'function') clarity('event', 'grupo_pagar'); } catch (e) {} location.href = j.url; } else fail();
    }).catch(fail);
  });
})();
