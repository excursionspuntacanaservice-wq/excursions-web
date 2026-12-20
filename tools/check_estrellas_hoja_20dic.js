// Anti-regreso 20-dic (Clarity 1 d: saona-island.html#bk-side, clics muertos en 2 de 2 sesiones): en el celular,
// tocar las estrellas "★★★★★ 5.0 en Google" (.bk-rate) dentro de la hoja Reservar (#bk-m) no hacía nada visible
// (el scroll iba a la página de atrás). Debe cerrar la hoja y dejar las reseñas (#reviews) en pantalla.
// En escritorio debe bajar a las reseñas. Uso: node tools/check_estrellas_hoja_20dic.js
const { chromium, devices } = require('playwright');
const fs = require('fs'), path = require('path'), http = require('http');
const ROOT = path.resolve(__dirname, '..');
function pages() {
  const out = [];
  for (const d of ['', ...fs.readdirSync(ROOT).filter(x => /^[a-z]{2}$/.test(x) && fs.statSync(path.join(ROOT, x)).isDirectory())])
    for (const f of fs.readdirSync(path.join(ROOT, d)).filter(f => f.endsWith('.html'))) {
      const s = fs.readFileSync(path.join(ROOT, d, f), 'utf8');
      if (s.includes('class="bk-rate"') && s.includes('id="reviews"') && s.includes('id="bk-side"')) out.push((d ? d + '/' : '') + f);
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
  if (list.length < 7) errs.push('solo ' + list.length + ' páginas con estrellas en el formulario (esperado >= 7: Saona 7 idiomas)');
  const b = await chromium.launch();
  for (const [name, opt] of [['móvil', devices['iPhone 13']], ['escritorio', { viewport: { width: 1366, height: 900 } }]]) {
    const ctx = await b.newContext(opt);
    await ctx.route(/clarity\.ms|googletagmanager|facebook|onrender\.com|make\.com|wa\.me|\.(webp|jpe?g|png|mp4|woff2?)(\?|$)/, r => r.abort());
    const p = await ctx.newPage();
    for (const u of list) {
      try {
        await p.goto(base + '/' + u + (u.includes('/') ? '' : '?lang=en') + '#bk-side', { waitUntil: 'load' }); await p.waitForTimeout(500);
        if (name === 'móvil') {
          if (!(await p.evaluate(() => { const m = document.getElementById('bk-modal'); return !!(m && !m.hidden); }))) { errs.push(name + ' ' + u + ': la hoja Reservar no se abrió con #bk-side'); continue; }
          await p.locator('#bk-m .bk-rate').tap();
        } else await p.locator('#bk-side .bk-rate').click();
        await p.waitForTimeout(1200);
        const st = await p.evaluate(() => { const m = document.getElementById('bk-modal'), r = document.getElementById('reviews').getBoundingClientRect();
          return { open: !!(m && !m.hidden), lock: document.body.classList.contains('lock'), top: r.top, bottom: r.bottom, h: innerHeight }; });
        if (name === 'móvil' && (st.open || st.lock)) errs.push(name + ' ' + u + ': la hoja sigue abierta tras tocar las estrellas (clic muerto)');
        if (!(st.top < st.h && st.bottom > 0)) errs.push(name + ' ' + u + ': las reseñas no quedaron en pantalla (top ' + Math.round(st.top) + ')');
      } catch (e) { errs.push(name + ' ' + u + ': ' + e.message.split('\n')[0]); }
    }
    await ctx.close();
  }
  await b.close(); srv.close();
  if (errs.length) { console.error('FALLO estrellas en la hoja (' + errs.length + '):\n' + errs.join('\n')); process.exit(1); }
  console.log('OK estrellas en la hoja: ' + list.length + ' páginas, móvil y escritorio');
})();
