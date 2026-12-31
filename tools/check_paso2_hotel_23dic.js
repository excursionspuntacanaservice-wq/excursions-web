// Anti-regreso 23-dic: en el paso 2 de la reserva el hotel va antes que el correo, la caja verde dice que al escribir el hotel sale la
// hora de recogida, y al escribirlo la hora aparece (el caballo al atardecer no tiene hora fija: sin aviso) (antes: 47 de 57 personas se fueron del paso 2 sin tocar nada).
// Uso: python3 -m http.server 8765 (en la raíz) y node tools/check_paso2_hotel_23dic.js
const { chromium, devices } = require('playwright');
const PAGES = ['', 'es/', 'fr/', 'pt/', 'de/', 'it/', 'pl/'].map(l => l + 'saona-island.html').concat(['party-boat.html', 'es/horseback-riding.html', 'buggy.html', 'catalina-island.html']);
(async () => {
  const b = await chromium.launch(), errs = [];
  await Promise.all([devices['iPhone 13'], { viewport: { width: 1280, height: 900 } }].map(async (dev, k) => {
    const ctx = await b.newContext({ ...dev, locale: 'en-US' }); await ctx.route(u => u.hostname !== 'localhost', r => r.abort());
    for (const u of PAGES) {
      const p = await ctx.newPage(), id = k ? '#bk-side' : '#bk-m', t = (k ? 'pc ' : 'móvil ') + u;
      const r = await p.goto('http://localhost:8765/' + u); if (r.status() !== 200) { errs.push(t + ' ' + r.status()); continue; }
      await p.waitForTimeout(300);
      const s = await p.evaluate(id => {
        const f = document.querySelector(id); if (!f || !f.querySelector('.bk-next')) return null;
        [...f.querySelectorAll('.dp-qb')].find(x => !/-01-01$/.test(x.dataset.d)).click(); /* 31-dic: el Party Boat del 1-ene va sin hora a propósito */ f.querySelector('.bk-next').click();
        const h = f.querySelector('[name=hotel]'), e = f.querySelector('[name=email]'), tip = f.querySelector('.bk-hh');
        const o = { st2: f.classList.contains('st2'), order: !!(h.compareDocumentPosition(e) & 4), tip: tip ? tip.textContent : '' };
        h.value = 'Riu Bambu'; h.dispatchEvent(new Event('input', { bubbles: true })); h.dispatchEvent(new Event('change', { bubbles: true }));
        const pt = f.querySelector('.pk-time'); o.time = pt && !pt.hidden ? pt.textContent : ''; return o;
      }, id);
      if (!s) { errs.push(t + ': sin formulario de dos pasos'); continue; }
      if (!s.st2) errs.push(t + ': no llega al paso 2');
      if (!s.order) errs.push(t + ': el correo va antes que el hotel');
      if (!s.tip && !/horseback/.test(u)) errs.push(t + ': falta "escribe tu hotel y ves tu hora"');
      if (/saona|party/.test(u) && !/\d{1,2}[:h ]*\d{2}/.test(s.time)) errs.push(t + ': no sale la hora de recogida al poner el hotel: "' + s.time + '"');
      if (/^(fr|pt|de|it|pl)\//.test(u) && /Type your hotel/.test(s.tip)) errs.push(t + ': aviso sin traducir');
      await p.close();
    }
  }));
  await b.close(); if (errs.length) { console.error(errs.join('\n')); process.exit(1); }
  console.log('OK paso 2: hotel primero en', PAGES.length, 'páginas, móvil y escritorio');
})();
