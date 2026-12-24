// 24-dic: en el teléfono, al abrir la hoja de reserva, el botón del paso 1 se ve y se puede tocar sin bajar. Uso: node tools/check_boton_paso1_24dic.js
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const R = path.resolve(__dirname, '..'), H = 'https://' + fs.readFileSync(path.join(R, 'CNAME'), 'utf8').trim();
const PAGES = ['index.html', 'saona-island.html', 'horseback-riding.html', 'party-boat.html', 'catalina-island.html', 'fr/saona-island.html', 'fr/index.html', 'es/index.html'].filter(f => fs.existsSync(path.join(R, f)));
(async () => {
  const b = await chromium.launch(), jobs = [], bad = []; let n = 0;
  for (const pg of PAGES) for (const [w, h] of [[390, 664], [375, 553], [320, 568]]) jobs.push({ pg, w, h });
  await Promise.all([1, 2, 3, 4].map(async () => {
    let j; while ((j = jobs.shift())) {
      const c = await b.newContext({ viewport: { width: j.w, height: j.h }, hasTouch: true, isMobile: true, locale: 'en-US' });
      await c.route('**/*', rt => { const u = new URL(rt.request().url()); if (u.origin !== H) return rt.abort();
        const f = path.join(R, u.pathname.endsWith('/') ? u.pathname + 'index.html' : u.pathname); return fs.existsSync(f) ? rt.fulfill({ path: f }) : rt.fulfill({ status: 404, body: '' }); });
      const p = await c.newPage(); p.setDefaultTimeout(8000); const id = `${j.pg} ${j.w}x${j.h}`;
      try {
        await p.goto(H + '/' + j.pg); await p.waitForTimeout(400);
        const op = p.locator('[data-open="bk-modal"]').filter({ visible: true }); if (!await op.count()) { await c.close(); continue; }
        await op.first().click(); await p.waitForTimeout(500);
        const r = await p.evaluate(() => { const x = document.querySelector('#bk-modal .bk-next'); if (!x || x.hidden) return null; const q = x.getBoundingClientRect(), e = document.elementFromPoint(q.x + q.width / 2, q.y + q.height / 2); return { b: Math.round(q.bottom), vh: innerHeight, ok: !!e && x.contains(e) }; });
        if (r) { n++; if (r.b > r.vh || !r.ok) bad.push(`${id}: el botón acaba en ${r.b} de ${r.vh}`); }
      } catch (e) { bad.push(`${id}: ${String(e).split('\n')[0]}`); }
      await c.close();
    }
  }));
  await b.close();
  if (bad.length || n < 3) { console.log(bad.join('\n') + `\nFALLA (${n} pruebas)`); process.exit(1); }
  console.log(`OK el botón del paso 1 se ve sin bajar (${n} pruebas)`);
})();
