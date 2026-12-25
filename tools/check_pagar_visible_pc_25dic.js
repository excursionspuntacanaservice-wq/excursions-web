// Anti-regreso 25-dic: en computadora, al llegar al paso 2 de la reserva el botón de pagar se ve sin bajar dentro de la columna
// (antes quedaba ~400 px debajo del correo, fuera de la pantalla en 1366×650, 1440×780 y 1920×950), y tocar el aviso
// "escribe tu hotel y ves tu hora" lleva al campo del hotel (Clarity 24-dic: clic sin respuesta ahí).
// Uso: python3 -m http.server 8766 (en la raíz) y node tools/check_pagar_visible_pc_25dic.js
const { chromium } = require('playwright');
const PAGES = ['saona-island.html', 'es/saona-island.html', 'saona-vip.html', 'catalina-island.html', 'party-boat.html', 'horseback-riding.html', 'fr/saona-island.html', 'snorkeling-punta-cana.html', 'santo-domingo.html'];
(async () => {
  const b = await chromium.launch(), errs = [];
  for (const [w, h] of [[1366, 650], [1440, 780], [1920, 950]]) {
    const ctx = await b.newContext({ viewport: { width: w, height: h }, locale: 'en-US' }); await ctx.route(u => u.hostname !== 'localhost', r => r.abort());
    for (const u of PAGES) {
      const p = await ctx.newPage(), t = w + '×' + h + ' ' + u;
      const r = await p.goto('http://localhost:8766/' + u, { waitUntil: 'domcontentloaded' }); if (r.status() !== 200) { errs.push(t + ' ' + r.status()); continue; }
      await p.waitForTimeout(300);
      const f = p.locator('form.bk#bk-side');
      if (!(await f.locator('.bk-next').count())) { errs.push(t + ': sin formulario de dos pasos'); continue; }
      await f.locator('.dp-btn').click(); await f.locator('.dp-d:not(.dp-x)').first().click(); await f.locator('.bk-next').click(); await p.waitForTimeout(400);
      const s = await p.evaluate(() => { const f = document.querySelector('#bk-side'), pay = f.querySelector('button.pay').getBoundingClientRect(), tip = f.querySelector('.bk-hh'); if (tip) tip.click();
        return { st2: f.classList.contains('st2'), top: Math.round(pay.top), bot: Math.round(pay.bottom), vh: innerHeight, tip: !!tip, foc: document.activeElement && document.activeElement.name }; });
      if (!s.st2) errs.push(t + ': no llega al paso 2');
      if (!(s.top >= 0 && s.bot <= s.vh)) errs.push(t + ': el botón de pagar no se ve en el paso 2 (' + s.top + '–' + s.bot + ' de ' + s.vh + ')');
      if (s.tip && s.foc !== 'hotel') errs.push(t + ': tocar "escribe tu hotel" no lleva al campo del hotel');
      await p.close();
    }
    await ctx.close();
  }
  await b.close(); if (errs.length) { console.error(errs.join('\n')); process.exit(1); }
  console.log('OK: botón de pagar a la vista en el paso 2 en computadora,', PAGES.length, 'páginas × 3 pantallas');
})();
