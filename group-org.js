/* Panel OCULTO de organizadores del grupo Party Boat (Carlos 9-dic): lista de quién ya pagó (nombre, hotel, personas), sin montos.
   Datos: Make 7376004 lee las sesiones de Stripe pagadas del grupo; exige la clave ?k= del link privado. */
(function () {
  'use strict';
  var HOOK = 'https://hook.us2.make.com/7liak6rzp9gyyfp6z4t78t1c4bur73zd';
  var $ = function (s) { return document.querySelector(s); };
  var q = new URLSearchParams(location.search), k = q.get('k') || '', d = q.get('d');
  if (/^2027-02-1[78]$/.test(d || '')) $('#gp-share').href = 'group-party-boat-feb.html?d=' + d;
  $('#gp-share').textContent = 'https://excursionspuntacana.net/' + $('#gp-share').getAttribute('href');
  var DL = Date.parse('2026-12-24T03:59:00Z'), cdEl = $('#gp-cd');
  var tick = function () { var ms = DL - Date.now(); if (ms <= 0) { cdEl.textContent = 'deadline reached · late bookings are still open while there is room'; return; }
    var dd = Math.floor(ms / 864e5), h = Math.floor(ms % 864e5 / 36e5), m = Math.floor(ms % 36e5 / 6e4); cdEl.textContent = (dd ? dd + ' day' + (dd > 1 ? 's ' : ' ') : '') + h + ' h ' + m + ' min left'; };
  tick(); setInterval(tick, 30000);
  var esc = function (x) { return String(x).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };
  function load() {
    $('#gp-load').hidden = false; $('#gp-load').textContent = 'Loading bookings…';
    fetch(HOOK, { method: 'POST', headers: { 'Content-Type': 'application/json' }, credentials: 'omit', body: JSON.stringify({ k: k }) })
      .then(function (r) { return r.text(); }).then(function (t) {
        var rows = /^OK\n/.test(t) ? t.slice(3).split('\n').filter(Boolean).map(function (l) { var p = l.split('\t'); return { n: p[0] || '', h: p[1] || '', a: parseInt(p[2], 10) || 1 }; }) : [];
        var by = {}, tot = 0; rows.forEach(function (r) { by[r.h] = (by[r.h] || 0) + r.a; tot += r.a; });
        $('#gp-sum').innerHTML = '<div>Total people<b>' + tot + '</b></div>' + Object.keys(by).sort().map(function (h) { return '<div>' + esc(h) + '<b>' + by[h] + '</b></div>'; }).join('');
        $('#gp-sum').hidden = false;
        rows.sort(function (x, y) { return x.h.localeCompare(y.h) || x.n.localeCompare(y.n); });
        $('#gp-t tbody').innerHTML = rows.map(function (r, i) { return '<tr><td>' + (i + 1) + '</td><td>' + esc(r.n) + '</td><td>' + esc(r.h) + '</td><td>' + r.a + '</td></tr>'; }).join('');
        $('#gp-t').hidden = !rows.length;
        $('#gp-load').textContent = rows.length ? '' : 'Nobody has paid yet. Names appear here automatically after each payment.'; $('#gp-load').hidden = !!rows.length;
        var u = $('#gp-upd'); if (u) u.textContent = 'Last updated: ' + new Date().toLocaleTimeString([], { hour: 'numeric', minute: '2-digit' });
      }).catch(function () { $('#gp-load').textContent = 'Could not load the list. Try Refresh in a minute.'; });
  }
  $('#gp-rf').addEventListener('click', load); load();
})();
