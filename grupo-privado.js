/* Página de grupo privado (1-ene-2027): cada persona o familia paga su parte, precio por persona y tope de plazas.
   grupo-privado.html?g=CLAVE. Cobro y cupo: Make 7684815 (precio y estado del almacén 235630, cupo contando pagos en Stripe).
   No toca group.html ni el cobro genérico. */
(function () {
  'use strict';
  var PAY = 'https://hook.us2.make.com/mgto02axuxdhft4l3tkvvju5pggifi5h';
  var GRUPOS = {
    a2ad5e32ae3f: { titulo: 'Grupo de Erika', tour: 'Catamarán privado', fecha: [2027, 1, 2], img: 'snk_catamaran_aereo-800.jpg',
      inc: ['Catamarán privado solo para el grupo, unas 3 horas por la costa de Punta Cana', 'Recogida y regreso a tu hotel (por la tarde)', 'Parada para hacer snorkel', 'Parada en la piscina natural', 'Música a bordo', 'Snack y frutas', 'Ron, refrescos, Coca-Cola y cerveza'] }
  };
  var $ = function (s) { return document.querySelector(s); };
  var G = (new URLSearchParams(location.search).get('g') || '').replace(/\W/g, '');
  var d = GRUPOS[G], load = $('#gg-load');
  var off = function () { load.hidden = true; $('#gg-off').hidden = false; };
  if (!d) return off();
  var post = function (b) { return fetch(PAY, { method: 'POST', headers: { 'Content-Type': 'application/json' }, credentials: 'omit', body: JSON.stringify(b) }); };
  post({ g: G, info: 1 }).then(function (r) { return r.json(); }).then(function (i) {
    if (!i || !i.ok || i.abierto !== 1 || !(i.pp > 0) || !(i.quedan > 0)) return off();
    show(i);
  }).catch(off);

  function show(i) {
    $('#gg-h').textContent = d.titulo;
    document.title = d.titulo + ' · Excursions Punta Cana';
    $('#gg-date').textContent = d.tour + ' · ' + new Date(d.fecha[0], d.fecha[1] - 1, d.fecha[2]).toLocaleDateString('es', { weekday: 'long', year: 'numeric', month: 'long', day: 'numeric' });
    $('#gg-img').src = 'img/' + d.img;
    d.inc.forEach(function (x) { var li = document.createElement('li'); li.textContent = x; $('#gg-incl').appendChild(li); });
    $('#gg-pp').textContent = 'US$' + i.pp;
    $('#gg-q').textContent = 'Quedan ' + i.quedan;
    var f = $('#gg-f'), a = f.elements.adults, h = f.elements.hotel, horas = {};
    h.add(new Option('Elige tu hotel', ''));
    String(i.hoteles || '').split('|').forEach(function (x) { var p = x.split('='); if (!p[0]) return; horas[p[0]] = p[1] || ''; h.add(new Option(p[0], p[0])); });
    $('#gg-rec').textContent = Object.keys(horas).map(function (k) { return k + ': ' + horas[k]; }).join(' · ');
    var hora = function () { var x = horas[h.value]; $('#gg-hora').hidden = !x; $('#gg-hora').textContent = x ? 'Recogida aproximada en ' + h.value + ': ' + x + '. Cualquier cambio te lo avisamos por WhatsApp.' : ''; };
    h.addEventListener('change', hora);
    for (var n = 1; n <= i.quedan; n++) a.add(new Option(String(n), String(n)));
    var v = function (k) { return String(f.elements[k].value || '').trim(); };
    var tot = function () { $('#gg-tot').textContent = 'Total: US$' + (parseInt(v('adults'), 10) || 0) * i.pp; };
    f.addEventListener('change', tot); tot();
    $('#gg-wa').href = 'https://wa.me/18299621705?text=' + encodeURIComponent('Hola, tengo una pregunta sobre el ' + d.titulo);
    var msg = $('#gg-msg'), btn = $('#gg-btn'), lab = btn.textContent;
    var say = function (x) { msg.textContent = x; msg.hidden = false; btn.disabled = false; btn.textContent = lab; };
    f.addEventListener('submit', function (e) {
      e.preventDefault(); if (btn.disabled) return;
      var w = v('whatsapp').replace(/\D/g, '');
      if (v('name').length < 2 || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v('email')) || w.length < 10 || !v('hotel')) return say('Completa todos los campos y elige tu hotel (WhatsApp con código de país).');
      msg.hidden = true; btn.disabled = true; btn.textContent = 'Abriendo el pago seguro…';
      post({ g: G, adults: parseInt(v('adults'), 10) || 0, name: v('name'), email: v('email'), whatsapp: w, hotel: v('hotel'), website: v('website') })
        .then(function (r) { return r.json(); }).then(function (j) {
          if (j && j.ok && /^https:\/\/checkout\.stripe\.com\//.test(j.url)) { try { if (typeof clarity === 'function') clarity('event', 'grupo_pagar'); } catch (x) {} location.href = j.url; return; }
          if (j && j.error === 'lleno') return say(j.quedan > 0 ? 'Solo quedan ' + j.quedan + ' plazas. Elige ese número o menos.' : 'Ya están pagadas todas las plazas del grupo.');
          if (j && j.error === 'cerrado') return say('El pago de este grupo ya está cerrado. Escríbenos por WhatsApp y te ayudamos.');
          say('No se pudo abrir el pago. Intenta de nuevo en un minuto o escríbenos por WhatsApp al +1 (829) 962-1705.');
        }).catch(function () { say('No se pudo abrir el pago. Intenta de nuevo en un minuto o escríbenos por WhatsApp al +1 (829) 962-1705.'); });
    });
    window.addEventListener('pageshow', function (e) { if (e.persisted) { btn.disabled = false; btn.textContent = lab; } });
    load.hidden = true; $('#gg').hidden = false;
  }
})();
