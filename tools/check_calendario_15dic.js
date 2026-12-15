// Anti-regreso 15-dic (corrección de Carlos, clics muertos en el calendario de Isla Catalina en Clarity):
// en CADA página de tour con reserva (todas las lenguas), en móvil y en escritorio, el calendario tiene que:
// 1) abrirse al tocar "Fecha"; 2) responder al tocar un día NO disponible (aviso .dp-xn, nunca un toque muerto);
// 3) aceptar el primer día disponible (fecha puesta y calendario cerrado).
// Uso: node tools/check_calendario_15dic.js [http://localhost:8765]  (sirve la carpeta del repo si no se da URL)
const { chromium, devices } = require('playwright');
const fs = require('fs'), path = require('path'), http = require('http');
const ROOT = path.resolve(__dirname, '..');
function pages() {
  const out = [];
  for (const d of ['', ...fs.readdirSync(ROOT).filter(x => /^[a-z]{2}$/.test(x) && fs.statSync(path.join(ROOT, x)).isDirectory())])
    for (const f of fs.readdirSync(path.join(ROOT, d)).filter(f => f.endsWith('.html'))) {
      const s = fs.readFileSync(path.join(ROOT, d, f), 'utf8');
      if (s.includes('id="bk-side"') && s.includes('class="dp-btn"')) out.push((d ? d + '/' : '') + f);
    }
  return out;
}
function serve() {
  const types = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.css': 'text/css', '.webp': 'image/webp', '.jpg': 'image/jpeg', '.png': 'image/png', '.svg': 'image/svg+xml', '.woff2': 'font/woff2', '.json': 'application/json' };
  const srv = http.createServer((q, r) => {
    let p = decodeURIComponent(q.url.split('?')[0].split('#')[0]); if (p.endsWith('/')) p += 'index.html';
    const f = path.join(ROOT, p); if (!f.startsWith(ROOT) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); return r.end(); }
    r.writeHead(200, { 'Content-Type': types[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r);
  });
  return new Promise(ok => srv.listen(0, '127.0.0.1', () => ok(srv)));
}
(async () => {
  let base = process.argv[2], srv = null;
  if (!base) { srv = await serve(); base = 'http://127.0.0.1:' + srv.address().port; }
  const list = pages(), errs = [];
  if (list.length < 70) errs.push('solo ' + list.length + ' páginas de tour con calendario (esperado >= 70)');
  const b = await chromium.launch();
  for (const [name, opt] of [['móvil', devices['iPhone 13']], ['escritorio', { viewport: { width: 1366, height: 900 } }]]) {
    const ctx = await b.newContext(opt);
    await ctx.route(/clarity\.ms|googletagmanager|facebook|onrender\.com|make\.com|wa\.me|\.(webp|jpe?g|png|mp4|woff2?)(\?|$)/, r => r.abort());
    const queue = list.slice();
    const worker = async () => { const p = await ctx.newPage(); let u; while ((u = queue.shift())) await one(p, u); await p.close(); };
    const one = async (p, u) => {
      const tag = name + ' ' + u;
      try {
        await p.goto(base + '/' + u + '?interno=1#bk-side', { waitUntil: 'load' });
        const btn0 = p.locator('.fld.dp .dp-btn:visible').first();
        try { await btn0.waitFor({ timeout: 8000 }); } catch (e) { errs.push(tag + ': ningún calendario visible'); return; }
        await p.waitForTimeout(900); // la página puede abrir el calendario o la hoja de reserva sola (#bk-side, ?date=)
        const modal = p.locator('#bk-m .fld.dp .dp-btn:visible').first();
        const btn = (await modal.count()) ? modal : btn0; // con la hoja del móvil abierta, el cliente toca la de la hoja
        await btn.evaluate(b => { document.querySelectorAll('[data-cal-test]').forEach(x => x.removeAttribute('data-cal-test')); b.closest('.fld.dp').setAttribute('data-cal-test', '1'); });
        const root = p.locator('.fld.dp[data-cal-test]');
        const pop = root.locator('.dp-pop');
        if (!(await pop.isVisible())) { await btn.evaluate(b => b.scrollIntoView({ block: 'center' })); await p.waitForTimeout(300); await btn.click({ force: true }); }
        if (!(await pop.isVisible())) { errs.push(tag + ': el calendario no abre'); return; }
        const off = pop.locator('.dp-d.dp-x');
        if (await pop.locator('.dp-d[disabled]').count()) errs.push(tag + ': días con disabled (toque muerto)');
        if (await off.count()) {
          await off.first().click({ force: true });
          const n = pop.locator('.dp-xn');
          if (!(await n.isVisible()) || !(await n.innerText()).trim()) errs.push(tag + ': tocar un día no disponible no muestra aviso');
        }
        let on = pop.locator('.dp-d:not(.dp-x)');
        if (!(await on.count())) { await pop.locator('.dp-nav').last().click({ force: true }); on = pop.locator('.dp-d:not(.dp-x)'); }
        if (!(await on.count())) { errs.push(tag + ': ningún día disponible en 2 meses'); return; }
        await on.first().click({ force: true });
        const v = await root.locator('input[name=date]').inputValue();
        if (!/^\d{4}-\d{2}-\d{2}$/.test(v)) errs.push(tag + ': el día disponible no queda elegido');
        if (await pop.isVisible()) errs.push(tag + ': el calendario no se cierra al elegir');
      } catch (e) { errs.push(tag + ': ' + String(e.message).split('\n')[0]); }
    };
    await Promise.all(Array.from({ length: 6 }, worker));
    await ctx.close();
  }
  await b.close(); if (srv) srv.close();
  if (errs.length) { console.log(errs.join('\n')); process.exit(1); }
  console.log('calendario OK: ' + list.length + ' páginas de tour × móvil y escritorio');
})();
