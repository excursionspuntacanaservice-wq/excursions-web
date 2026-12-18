// Anti-regreso 16-dic (Clarity 3 d: clics muertos en la portada de tours desde ChatGPT; party-boat EN 6 en una sesión):
// en el celular, tocar la foto/título de arriba (.th-tour) de CADA página de tour con reserva tiene que llevar a reservar
// (baja a la tarjeta rápida .qk o abre la hoja "Reservar"). Antes hacía scroll a #bk-side, que en móvil mide 0×0 = nada.
// En escritorio sigue bajando al formulario lateral. Uso: node tools/check_hero_tap_16dic.js
const { chromium, devices } = require('playwright');
const fs = require('fs'), path = require('path'), http = require('http');
const ROOT = path.resolve(__dirname, '..');
function pages() {
  const out = [];
  for (const d of ['', ...fs.readdirSync(ROOT).filter(x => /^[a-z]{2}$/.test(x) && fs.statSync(path.join(ROOT, x)).isDirectory())])
    for (const f of fs.readdirSync(path.join(ROOT, d)).filter(f => f.endsWith('.html'))) {
      const s = fs.readFileSync(path.join(ROOT, d, f), 'utf8');
      if (/<main id="main"><section class="th[ "]/.test(s) && s.includes('id="bk-side"')) out.push((d ? d + '/' : '') + f);
    }
  return out;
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
  const list = pages(), errs = [];
  if (list.length < 77) errs.push('solo ' + list.length + ' páginas de tour con portada (esperado >= 77: 18-dic se suman ATV, delfines, caballos, barco privado y snorkel)');
  const b = await chromium.launch();
  for (const [name, opt] of [['móvil', devices['iPhone 13']], ['escritorio', { viewport: { width: 1366, height: 900 } }]]) {
    const ctx = await b.newContext(opt);
    await ctx.route(/clarity\.ms|googletagmanager|facebook|onrender\.com|make\.com|wa\.me|\.(webp|jpe?g|png|mp4|woff2?)(\?|$)/, r => r.abort());
    const queue = list.slice();
    const one = async (p, u) => {
      try {
        await p.goto(base + '/' + u + (u.includes('/') ? '' : '?lang=en'), { waitUntil: 'load' }); await p.waitForTimeout(300);
        const h = await p.evaluate(() => { const r = document.querySelector('main > section.th h1').getBoundingClientRect(); return [r.x + 12, r.y + 12]; });
        if (name === 'móvil') await p.touchscreen.tap(h[0], h[1]); else await p.mouse.click(h[0], h[1]);
        await p.waitForTimeout(900);
        const st = await p.evaluate(() => { const m = document.getElementById('bk-modal'); return { y: scrollY, sheet: !!(m && !m.hidden), path: location.pathname }; });
        if (!/\.html$|\/$/.test(st.path) || (st.y < 60 && !st.sheet)) errs.push(name + ' ' + u + ': tocar el título de arriba no lleva a reservar (scroll ' + st.y + ', hoja ' + st.sheet + ')');
      } catch (e) { errs.push(name + ' ' + u + ': ' + e.message.split('\n')[0]); }
    };
    await Promise.all([0, 1, 2, 3].map(async () => { const p = await ctx.newPage(); let u; while ((u = queue.shift())) await one(p, u); await p.close(); }));
    await ctx.close();
  }
  await b.close(); srv.close();
  if (errs.length) { console.error(errs.join('\n')); process.exit(1); }
  console.log('OK portada tocable en ' + list.length + ' páginas de tour (móvil + escritorio)');
})();
