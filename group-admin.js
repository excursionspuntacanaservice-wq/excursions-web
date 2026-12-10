// Carlos 10-dic: quien ya pagó (en cualquier intento) NO sale en "Llenando / Caducado".
// Se cruza por correo, WhatsApp o nombre (Julianna abrió un pago, caducó y pagó con otra sesión).
function gaYaPago(r, paid) {
  var em = function (x) { return String(x || '').trim().toLowerCase(); };
  var ph = function (x) { return String(x || '').replace(/\D/g, ''); };
  var nm = function (x) { return String(x || '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z]+/g, ' ').trim(); };
  return paid.some(function (p) {
    return (em(r.e) && em(r.e) === em(p.e)) || (ph(r.w).length >= 7 && ph(r.w) === ph(p.w)) || (nm(r.n).length >= 3 && nm(r.n) === nm(p.n));
  });
}
if (typeof module !== 'undefined') module.exports = { gaYaPago: gaYaPago };
if (typeof document !== 'undefined') (function () {
  var HOOK = 'https://hook.us2.make.com/owhjmsfci9dgxhr3oh2oktelr0kew20r';
  var k = new URLSearchParams(location.search).get('k') || '';
  var $ = function (s) { return document.querySelector(s); };
  var esc = function (x) { return String(x == null ? '' : x).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };
  var rd = function (s) { return new Date(s * 1000).toLocaleString('es-DO', { timeZone: 'America/Santo_Domingo', day: '2-digit', month: 'short', hour: 'numeric', minute: '2-digit' }); };
  var usd = function (c) { return '$' + (Number(c) / 100).toFixed(0); };
  var wa = function (n) { n = String(n || '').replace(/\D/g, ''); return n ? '<a href="https://wa.me/' + n + '" target="_blank" rel="noopener">+' + n + '</a>' : ''; };
  function load() {
    $('#ca-msg').hidden = false; $('#ca-msg').textContent = 'Cargando…';
    fetch(HOOK, { method: 'POST', headers: { 'Content-Type': 'application/json' }, credentials: 'omit', body: JSON.stringify({ k: k }) })
      .then(function (r) { return r.text(); }).then(function (t) {
        if (!/^OK\n/.test(t)) { $('#ca-msg').textContent = 'Clave incorrecta o sin acceso.'; return; }
        var rows = t.slice(3).split('\n').filter(Boolean).map(function (l) { var p = l.split('\t'); return { t: +p[0] || 0, st: p[1], ps: p[2], n: p[3] || '', h: p[4] || '', a: parseInt(p[5], 10) || 0, c: +p[6] || 0, w: p[7] || '', e: p[8] || '' }; })
          .filter(function (r) { return !/prueba/i.test(r.n); });
        rows.sort(function (a, b) { return b.t - a.t; });
        var paid = rows.filter(function (r) { return r.ps === 'paid'; });
        var open = rows.filter(function (r) { return r.ps !== 'paid' && !gaYaPago(r, paid); });
        var pend = open;
        var ppl = paid.reduce(function (s, r) { return s + r.a; }, 0), money = paid.reduce(function (s, r) { return s + r.c; }, 0);
        var byH = {}; paid.forEach(function (r) { byH[r.h] = (byH[r.h] || 0) + r.a; });
        $('#ca-sum').innerHTML = '<div>Pagados<b>' + paid.length + '</b></div><div>Personas pagadas<b>' + ppl + '</b></div><div>Cobrado<b>' + usd(money) + '</b></div><div>Sin pagar (aún)<b>' + pend.filter(function (r) { return r.st === 'open'; }).length + '</b></div>' +
          Object.keys(byH).sort().map(function (h) { return '<div>' + esc(h) + '<b>' + byH[h] + '</b></div>'; }).join('');
        $('#ca-paid tbody').innerHTML = paid.map(function (r) { return '<tr><td>' + rd(r.t) + '</td><td>' + esc(r.n) + '</td><td>' + esc(r.h) + '</td><td>' + r.a + '</td><td>' + usd(r.c) + '</td><td>' + wa(r.w) + '</td><td>' + esc(r.e) + '</td></tr>'; }).join('') || '<tr><td colspan="7">Nadie ha pagado todavía.</td></tr>';
        $('#ca-open tbody').innerHTML = open.map(function (r) { var st = r.st === 'open' ? '<span class="st st-o">Llenando</span>' : '<span class="st st-x">Caducado</span>';
          return '<tr><td>' + rd(r.t) + '</td><td>' + st + '</td><td>' + esc(r.n) + '</td><td>' + esc(r.h) + '</td><td>' + r.a + '</td><td>' + usd(r.c) + '</td><td>' + wa(r.w) + '</td><td>' + esc(r.e) + '</td></tr>'; }).join('') || '<tr><td colspan="8">Nadie a medio pagar.</td></tr>';
        $('#ca-msg').hidden = true;
        $('#ca-upd').textContent = 'Actualizado: ' + new Date().toLocaleTimeString('es-DO', { timeZone: 'America/Santo_Domingo', hour: 'numeric', minute: '2-digit' });
      }).catch(function () { $('#ca-msg').textContent = 'No se pudo cargar. Toca Actualizar en un minuto.'; });
  }
  $('#ca-rf').addEventListener('click', load); load();
})();
