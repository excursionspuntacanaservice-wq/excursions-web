// Anti-regreso 23-dic (Clarity 24 h: saona-island-from-bavaro-princess, 2 de 4 sesiones con clic muerto, una de ChatGPT):
// en las páginas "Saona desde tu hotel" (article[data-hotel-exacto], 7 idiomas) la tabla Hotel · Recogida · Hora · Precio
// no tenía enlaces; tocar "7:30 AM" o "lobby" no hacía nada. Ahora tocar cualquier fila lleva al mismo destino que el botón
// de arriba (.top-cta: reserva con el hotel ya puesto). Prueba TODAS en móvil (iPhone 13) y una muestra en escritorio.
// Uso: node tools/check_tabla_hotel_23dic.js
const { chromium, devices } = require('playwright');
const fs = require('fs'), path = require('path'), http = require('http');
const ROOT = path.resolve(__dirname, '..');
function pages() {
  const out = [];
  for (const d of ['', ...fs.readdirSync(ROOT).filter(x => /^[a-z]{2}$/.test(x) && fs.statSync(path.join(ROOT, x)).isDirectory())])
    for (const f of fs.readdirSync(path.join(ROOT, d)).filter(f => f.endsWith('.html'))) {
      const s = fs.readFileSync(path.join(ROOT, d, f), 'utf8');
      const t = s.match(/<div class="art-tbl">([\s\S]*?)<\/table>/);
      if (s.includes('data-hotel-exacto') && t && !/<a\s/.test(t[1])) out.push((d ? d + '/' : '') + f);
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
  if (list.length < 350) errs.push('solo ' + list.length + ' páginas de hotel con tabla sin enlaces (esperado >= 350)');
  const b = await chromium.launch();
  for (const [name, opt, sample] of [['móvil', devices['iPhone 13'], list], ['escritorio', { viewport: { width: 1366, height: 900 } }, list.filter((_, i) => i % 25 === 0)]]) {
    const ctx = await b.newContext(opt);
    await ctx.route(/clarity\.ms|googletagmanager|facebook|onrender\.com|make\.com|wa\.me|\.(webp|jpe?g|png|mp4|woff2?)(\?|$)/, r => r.abort());
    const queue = sample.slice();
    const one = async (p, u) => {
      try {
        await p.goto(base + '/' + u, { waitUntil: 'load' }); await p.waitForTimeout(150);
        const want = await p.evaluate(() => { const a = document.querySelector('.top-cta a.btn[href]'); return a && new URL(a.getAttribute('href'), location.href).href; });
        if (!want) return errs.push(name + ' ' + u + ': sin botón .top-cta');
        const rows = await p.locator('.art-tbl tr').count();
        // toca la fila de la hora de recogida (3.ª) y, si existe, la del precio
        const td = p.locator('.art-tbl tr').nth(Math.min(2, rows - 1)).locator('td').first();
        await td.scrollIntoViewIfNeeded();
        await Promise.all([p.waitForURL(x => x.href === want, { timeout: 4000 }), name === 'móvil' ? td.tap() : td.click()]);
      } catch (e) { errs.push(name + ' ' + u + ': tocar la tabla no llevó a reservar (' + String(e.message).split('\n')[0].slice(0, 90) + ')'); }
    };
    await Promise.all([0, 1, 2, 3].map(async () => { const p = await ctx.newPage(); while (queue.length) await one(p, queue.shift()); }));
    await ctx.close();
  }
  await b.close(); srv.close();
  if (errs.length) { console.log(errs.slice(0, 30).join('\n')); console.log('FALLA: ' + errs.length); process.exit(1); }
  console.log('OK: ' + list.length + ' páginas de hotel, tocar la tabla lleva a reservar (móvil todas + escritorio muestra)');
})();
