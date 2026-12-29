// Anti-regreso 29-dic (Clarity 3 d: buggy.html 24 clics muertos en 2 de 2 sesiones):
// en la tarjeta de oferta (.offer) de buggy/ATV, tocar una fila con precio por vehículo ("Single buggy · $80") o una de las
// fotos de arriba (.v2-strip) tiene que abrir la reserva: hoja en el móvil, formulario #bk-side en pantalla en escritorio.
// Antes no pasaba nada. Comprueba también las fotos de las demás páginas de tour con tarjeta.
// Uso: node tools/check_buggy_precio_29dic.js
const { chromium, devices } = require('playwright');
const fs = require('fs'), path = require('path'), http = require('http');
const ROOT = path.resolve(__dirname, '..');
function pages() {
  const veh = [], strip = [];
  for (const d of ['', ...fs.readdirSync(ROOT).filter(x => /^[a-z]{2}$/.test(x) && fs.statSync(path.join(ROOT, x)).isDirectory())])
    for (const f of fs.readdirSync(path.join(ROOT, d)).filter(f => f.endsWith('.html'))) {
      const s = fs.readFileSync(path.join(ROOT, d, f), 'utf8'), u = (d ? d + '/' : '') + f;
      if (!s.includes('class="offer"') || !s.includes('id="bk-side"')) continue;
      if (/class="v2-safe"><li><b>[^<]*<\/b> · \$/.test(s)) veh.push(u);
      else if (s.includes('class="v2-strip"')) strip.push(u);
    }
  return { veh, strip };
}
function serve() {
  const types = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.css': 'text/css' };
  const srv = http.createServer((q, r) => {
    let p = decodeURIComponent(q.url.split('?')[0].split('#')[0]); if (p.endsWith('/')) p += 'index.html';
    const f = path.join(ROOT, p); if (!f.startsWith(ROOT) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); return r.end(); }
    r.writeHead(200, { 'Content-Type': types[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r);
  });
  return new Promise(ok => srv.listen(0, '127.0.0.1', () => ok(srv)));
}
(async () => {
  const srv = await serve(), base = 'http://127.0.0.1:' + srv.address().port;
  const { veh, strip } = pages(), errs = [];
  if (veh.length < 9) errs.push('solo ' + veh.length + ' páginas de buggy/ATV con precios por vehículo (esperado >= 9)');
  const jobs = [];
  for (const u of veh) { jobs.push([u, '.offer ul.v2-safe li:has-text("$")', 0], [u, '.offer ul.v2-safe li:has-text("$")', 1], [u, '.offer .v2-strip img', 0]); }
  for (const u of strip.slice(0, 12)) jobs.push([u, '.offer .v2-strip img', 1]);
  const b = await chromium.launch();
  for (const [name, opt] of [['móvil', devices['iPhone 13']], ['escritorio', { viewport: { width: 1366, height: 900 } }]]) {
    const ctx = await b.newContext(opt);
    await ctx.route(/clarity\.ms|googletagmanager|facebook|onrender\.com|make\.com|wa\.me|\.(webp|jpe?g|png|mp4|woff2?)(\?|$)/, r => r.abort());
    const queue = jobs.slice();
    const one = async (p, [u, sel, i]) => {
      try {
        await p.goto(base + '/' + u + (u.includes('/') ? '' : '?lang=en'), { waitUntil: 'load' }); await p.waitForTimeout(300);
        const el = p.locator(sel).nth(i);
        if (!(await el.count()) || !(await el.isVisible())) return; // la tarjeta no se ve en esta pantalla (escritorio)
        await el.scrollIntoViewIfNeeded();
        if (name === 'móvil') await el.tap(); else await el.click();
        await p.waitForTimeout(900);
        const st = await p.evaluate(() => {
          const m = document.getElementById('bk-modal'), f = document.getElementById('bk-side');
          const r = f ? f.getBoundingClientRect() : null;
          return { sheet: !!(m && !m.hidden), form: !!(r && r.width > 0 && r.top < innerHeight && r.bottom > 0) };
        });
        if (!st.sheet && !st.form) errs.push(name + ' ' + u + ' ' + sel + ' #' + i + ': tocar no abre la reserva');
      } catch (e) { errs.push(name + ' ' + u + ' ' + sel + ': ' + e.message.split('\n')[0]); }
    };
    await Promise.all([0, 1, 2, 3].map(async () => { const p = await ctx.newPage(); let j; while ((j = queue.shift())) await one(p, j); await p.close(); }));
    await ctx.close();
  }
  await b.close(); srv.close();
  if (errs.length) { console.error(errs.join('\n')); process.exit(1); }
  console.log('OK precios por vehículo y fotos de la tarjeta abren la reserva en ' + veh.length + ' páginas de buggy/ATV y ' + Math.min(strip.length, 12) + ' de otros tours (móvil + escritorio)');
})();
