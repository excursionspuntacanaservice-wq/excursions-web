/* Panel OCULTO de la organizadora (ballenas privado 6-feb-2027): quién pagó y cuántas personas cubre, sin montos.
   Datos: Make 7482941 lee las sesiones de Stripe pagadas con oferta GRUPO-WHALESTEPH; exige la clave ?k=. */
(function () {
  'use strict';
  var HOOK = 'https://hook.us2.make.com/tpjep25svlmt4kgbb1lsh3chjfnvyt8i', GROUP = 17;
  var $ = function (s) { return document.querySelector(s); };
  var k = new URLSearchParams(location.search).get('k') || '';
  var esc = function (x) { return String(x).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };
  function load() {
    $('#gp-load').hidden = false; $('#gp-load').textContent = 'Loading payments…';
    fetch(HOOK, { method: 'POST', headers: { 'Content-Type': 'application/json' }, credentials: 'omit', body: JSON.stringify({ k: k }) })
      .then(function (r) { return r.text(); }).then(function (t) {
        var rows = /^OK\n/.test(t) ? t.slice(3).split('\n').filter(Boolean).map(function (l) { var p = l.split('\t'); return { n: p[0] || '', a: parseInt(p[2], 10) || 1 }; }) : [];
        var tot = 0; rows.forEach(function (r) { tot += r.a; });
        $('#gp-sum').innerHTML = '<div>People covered<b>' + Math.min(tot, GROUP) + ' of ' + GROUP + '</b></div><div>Still to pay<b>' + Math.max(GROUP - tot, 0) + '</b></div>';
        $('#gp-sum').hidden = false;
        $('#gp-t tbody').innerHTML = rows.map(function (r, i) { return '<tr><td>' + (i + 1) + '</td><td>' + esc(r.n) + '</td><td>' + r.a + '</td></tr>'; }).join('');
        $('#gp-t').hidden = !rows.length;
        $('#gp-load').textContent = rows.length ? '' : 'Nobody has paid yet. Names appear here automatically after each payment.'; $('#gp-load').hidden = !!rows.length;
        var u = $('#gp-upd'); if (u) u.textContent = 'Last updated: ' + new Date().toLocaleTimeString([], { hour: 'numeric', minute: '2-digit' });
      }).catch(function () { $('#gp-load').textContent = 'Could not load the list. Try Refresh in a minute.'; });
  }
  $('#gp-rf').addEventListener('click', load); load();
})();
