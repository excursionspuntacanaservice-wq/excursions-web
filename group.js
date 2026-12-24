/* Página de grupo para cualquier grupo (24-dic): cada persona paga lo suyo. group.html?g=CODIGO y, para quien organiza,
   group-organizer.html?g=CODIGO&k=CLAVE. Tour, fecha, hoteles y precio vienen de Make 7576455; el cobro es Make 7576461,
   que vuelve a poner el precio en el servidor. El checkout normal y la página de febrero no se tocan. */
(function () {
  'use strict';
  var INFO = 'https://hook.us2.make.com/i9rfmkqimbchjklc3ldy4j1mwmaciiks', PAY = 'https://hook.us2.make.com/4mie7tdh1bj8sl24ggu1d5wbb0ayshq2';
  var $ = function (s) { return document.querySelector(s); };
  var q = new URLSearchParams(location.search), G = (q.get('g') || '').replace(/\W/g, '').toUpperCase(), K = q.get('k') || '';
  var L = q.get('l') || ((navigator.language || '').toLowerCase().indexOf('es') === 0 ? 'es' : 'en'); if (L !== 'es') L = 'en';
  var ES = {
    offh: 'Esta página de grupo no está abierta', offp: 'Revisa el link que te mandó quien organiza, o escríbenos por WhatsApp y te ayudamos.',
    kick: 'Página privada del grupo', intro: 'Aquí cada persona reserva y paga lo suyo, así nadie tiene que cobrarle al grupo.', price: 'Precio', perad: 'por adulto', kids: 'Niños',
    pick: 'Recogida', pickb: 'En tu hotel', picks: 'te mandamos el punto y la hora exactos antes del tour', canc: 'Cancelación', cancb: 'Gratis', cancs: 'hasta 24 h antes',
    inc: 'Incluye', book: 'Reservar mi puesto', name: 'Nombre completo', email: 'Correo (ahí te llega el ticket)', wa: 'WhatsApp (con código de país)', hotel: 'Tu hotel', ad: 'Adultos que vas a pagar',
    pay: 'Pagar mi puesto de forma segura', note: 'Pasas a Stripe para pagar con tarjeta, Apple Pay o Google Pay. Tu puesto queda confirmado cuando el pago se completa.',
    q: '¿Dudas sobre el precio, la recogida o qué llevar? Escríbenos por WhatsApp.', legal: 'Pagos procesados de forma segura por Stripe. Precios en dólares.',
    okick: 'Privado · solo para quien organiza', oh: 'Quién ya reservó', ointro: 'Todas las personas de esta lista ya reservaron y pagaron. Actualiza la página para verla al día. No compartas este link.',
    share: 'Link para compartir con tu grupo:', rf: 'Actualizar', tn: 'Nombre', tr: 'Hotel', tp: 'Personas', ch: 'Dudas o cambios:'
  };
  var T = L === 'es' ? {
    choose: 'Elige tu hotel', fill: 'Completa todos los campos (WhatsApp con código de país).', open: 'Abriendo el pago seguro…', err: 'No se pudo abrir el pago. Intenta de nuevo en un minuto o escríbenos por WhatsApp al +1 (829) 962-1705.',
    kid: 'Niños de {a} años', baby: 'Niños de {b} años (gratis)', kf: 'US${p} de {a} años', kb: ', gratis de {b}', adults: 'Solo mayores de 18', total: 'Total de personas', none: 'Todavía no hay pagos. Los nombres salen aquí después de cada pago.', load: 'Cargando…', bad: 'Este link de organizador no es válido.', fail: 'No se pudo cargar. Prueba Actualizar en un minuto.', wa: 'Hola, tengo una pregunta sobre la página de grupo {g}'
  } : {
    choose: 'Choose your resort', fill: 'Please fill in every field (WhatsApp with country code).', open: 'Opening secure payment…', err: 'The payment page did not open. Try again in a minute or message us on WhatsApp +1 (829) 962-1705.',
    kid: 'Kids aged {a}', baby: 'Kids aged {b} (free)', kf: 'US${p} aged {a}', kb: ', free aged {b}', adults: 'Adults 18+ only', total: 'Total people', none: 'Nobody has paid yet. Names appear here after each payment.', load: 'Loading…', bad: 'This organizer link is not valid.', fail: 'Could not load the list. Try Refresh in a minute.', wa: 'Hi, I have a question about group page {g}'
  };
  /* Solo lo que ya dice la página de cada tour. */
  var TOURS = {
    'Isla Saona': { img: 'saona_pool_people-800.jpg', en: ['Saona Island', ['Hotel pickup and drop-off', 'Catamaran and speedboat', 'Natural pool stop', 'Dominican buffet lunch on the island', 'Open bar on board: rum, soft drinks, water', 'Guide']], es: ['Isla Saona', ['Recogida y regreso al hotel', 'Catamarán y lancha rápida', 'Parada en la piscina natural', 'Almuerzo buffet dominicano en la isla', 'Barra libre a bordo: ron, refrescos y agua', 'Guía']] },
    'Party Boat': { img: 'pb_aerial-800.jpg', en: ['Party Boat', ['Hotel pickup and drop-off', 'About 3 hours of party on the catamaran, with music', 'Open bar: beer, rum, Coke and sodas', 'Natural pool stop and optional snorkeling']], es: ['Party Boat', ['Recogida y regreso al hotel', 'Unas 3 horas de fiesta en el catamarán, con música', 'Barra libre: cerveza, ron, Coca-Cola y refrescos', 'Parada en la piscina natural y snorkel opcional']] }
  };
  var fill = function (s, o) { return s.replace(/\{(\w)\}/g, function (m, k) { return o[k] == null ? '' : o[k]; }); };
  var post = function (u, b) { return fetch(u, { method: 'POST', headers: { 'Content-Type': 'application/json' }, credentials: 'omit', body: JSON.stringify(b) }); };
  var money = function (v) { return (Math.round(v * 100) / 100).toFixed(2).replace(/\.00$/, ''); };
  document.documentElement.lang = L;
  if (L === 'es') document.querySelectorAll('[data-t]').forEach(function (n) { if (ES[n.dataset.t]) n.textContent = ES[n.dataset.t]; });

  if ($('#go-t')) return organizer();
  var load = $('#gg-load'); load.textContent = T.load;
  var off = function () { load.hidden = true; $('#gg-off').hidden = false; };
  if (!G) return off();
  post(INFO, { g: G }).then(function (r) { return r.json(); }).then(function (d) {
    if (!d || !d.ok || d.estado !== 'abierto' || !(d.pp > 0) || !/^\d{4}-\d\d-\d\d$/.test(d.fecha)) return off();
    show(d);
  }).catch(off);

  function show(d) {
    var t = TOURS[d.tour], n = t ? t[L][0] : d.tour, band = String(d.edad || '').split('|'), kids = d.pn > 0 && band[0];
    $('#gg-h').textContent = d.titulo || n;
    var p = d.fecha.split('-'); $('#gg-date').textContent = n + ' · ' + new Date(+p[0], p[1] - 1, +p[2]).toLocaleDateString(L === 'es' ? 'es' : 'en-US', { weekday: 'long', year: 'numeric', month: 'long', day: 'numeric' });
    document.title = (d.titulo || n) + ' · Excursions Punta Cana';
    if (t) { $('#gg-img').src = 'img/' + t.img; $('#gg-inc').hidden = false; t[L][1].forEach(function (x) { var li = document.createElement('li'); li.textContent = x; $('#gg-incl').appendChild(li); }); }
    $('#gg-img').alt = n;
    $('#gg-pp').textContent = 'US$' + money(d.pp);
    var o = { p: money(d.pn), a: band[0], b: band[1] };
    $('#gg-kid').textContent = kids ? fill(T.kf, o) + (band[1] ? fill(T.kb, o) : '') : T.adults;
    $('#gg-k').hidden = !kids; if (!kids) $('#gg-k').style.display = 'none';
    $('#gg-kl').textContent = fill(T.kid, o); $('#gg-bl').textContent = fill(T.baby, o); if (!band[1]) $('#gg-bl').parentNode.style.display = 'none';
    var f = $('#gg-f'), h = f.elements.hotel; h.add(new Option(T.choose, ''));
    String(d.hoteles).split('|').forEach(function (x) { h.add(new Option(x, x)); }); if (h.options.length === 2) h.selectedIndex = 1;
    $('#gg-wa').href = 'https://wa.me/18299621705?text=' + encodeURIComponent(fill(T.wa, { g: G }));
    var v = function (k) { return String(f.elements[k].value || '').trim(); }, num = function (k) { return parseInt(v(k), 10) || 0; };
    var tot = function () { $('#gg-tot').textContent = 'Total: US$' + money(num('adults') * d.pp + (kids ? num('children') * d.pn : 0)); };
    f.addEventListener('change', tot); tot();
    var msg = $('#gg-msg'), btn = $('#gg-btn'), lab = btn.textContent;
    var say = function (x) { msg.textContent = x; msg.hidden = false; btn.disabled = false; btn.textContent = lab; };
    f.addEventListener('submit', function (e) {
      e.preventDefault(); if (btn.disabled) return;
      var w = v('whatsapp').replace(/\D/g, '');
      if (v('name').length < 2 || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v('email')) || w.length < 10 || !v('hotel')) return say(T.fill);
      msg.hidden = true; btn.disabled = true; btn.textContent = T.open;
      post(PAY, { g: G, adults: num('adults'), children: kids ? num('children') : 0, infants: kids ? num('infants') : 0, name: v('name'), email: v('email'), whatsapp: w.length === 10 ? '1' + w : w, hotel: v('hotel'), lang: L, website: v('website') })
        .then(function (r) { return r.json(); }).then(function (j) {
          if (!j || !j.ok || !/^https:\/\/checkout\.stripe\.com\//.test(j.url)) return say(T.err);
          try { if (typeof clarity === 'function') clarity('event', 'grupo_pagar'); } catch (x) {}
          location.href = j.url;
        }).catch(function () { say(T.err); });
    });
    window.addEventListener('pageshow', function (e) { if (e.persisted) { btn.disabled = false; btn.textContent = lab; } });
    load.hidden = true; $('#gg').hidden = false;
  }

  function organizer() {
    var s = $('#go-s'), l = $('#go-load'); s.href = 'group.html?g=' + G; s.textContent = 'https://excursionspuntacana.net/group.html?g=' + G;
    var cell = function (tr, x) { var td = document.createElement('td'); td.textContent = x; tr.appendChild(td); };
    var box = function (a, b) { var e = document.createElement('div'), n = document.createElement('b'); e.textContent = a; n.textContent = b; e.appendChild(n); $('#go-sum').appendChild(e); };
    var go = function () {
      l.hidden = false; l.textContent = T.load;
      if (!G || !K) { l.textContent = T.bad; return; }
      post(INFO, { g: G, k: K }).then(function (r) { if (r.status === 404) throw 'bad'; return r.text(); }).then(function (t) {
        if (!/^OK\n/.test(t)) throw 'fail';
        var by = {}, all = 0, rows = t.slice(3).split('\n').map(function (x) { var p = x.split('\t'); return { n: p[0].trim(), h: p[1] || '', a: (+p[2] || 0) + (+p[3] || 0) + (+p[4] || 0) }; }).filter(function (r) { return r.n; });
        $('#go-sum').textContent = ''; $('#go-t tbody').textContent = '';
        rows.sort(function (x, y) { return x.h.localeCompare(y.h) || x.n.localeCompare(y.n); }).forEach(function (r, i) { by[r.h] = (by[r.h] || 0) + r.a; all += r.a; var tr = document.createElement('tr'); [i + 1, r.n, r.h, r.a].forEach(function (x) { cell(tr, x); }); $('#go-t tbody').appendChild(tr); });
        box(T.total, all); Object.keys(by).sort().forEach(function (h) { box(h, by[h]); });
        $('#go-sum').hidden = false; $('#go-t').hidden = !rows.length; l.textContent = rows.length ? '' : T.none; l.hidden = !!rows.length;
        $('#go-u').textContent = new Date().toLocaleTimeString([], { hour: 'numeric', minute: '2-digit' });
      }).catch(function (e) { l.textContent = e === 'bad' ? T.bad : T.fail; });
    };
    $('#go-rf').addEventListener('click', go); go();
  }
})();
