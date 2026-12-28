// Anti-regreso 26-dic (Clarity 3 d: snorkeling-punta-cana EN desde ChatGPT, 16 clics muertos en 2 de 7 sesiones):
// en CADA página de tour con tarjeta de oferta (.offer) y reserva, tocar el precio y una fila "incluye" de la tarjeta
// tiene que abrir el calendario (o la reserva). Antes no pasaba nada. Móvil (iPhone 13) y escritorio.
// Uso: node tools/check_oferta_tap_26dic.js
const { chromium, devices } = require('playwright');
const fs = require('fs'), path = require('path'), http = require('http');
const ROOT = path.resolve(__dirname, '..');
function pages() {
  const out = [];
  for (const d of ['', ...fs.readdirSync(ROOT).filter(x => /^[a-z]{2}$/.test(x) && fs.statSync(path.join(ROOT, x)).isDirectory())])
    for (const f of fs.readdirSync(path.join(ROOT, d)).filter(f => f.endsWith('.html'))) {
      const s = fs.readFileSync(path.join(ROOT, d, f), 'utf8');
      if (s.includes('class="offer"') && s.includes('class="offer-p"') && s.includes('id="bk-side"')) out.push((d ? d + '/' : '') + f);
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
  if (list.length < 60) errs.push('solo ' + list.length + ' páginas con tarjeta de oferta (esperado >= 60)');
  const b = await chromium.launch();
  for (const [name, opt] of [['móvil', devices['iPhone 13']], ['escritorio', { viewport: { width: 1366, height: 900 } }]]) {
    const ctx = await b.newContext(opt);
    await ctx.route(/clarity\.ms|googletagmanager|facebook|onrender\.com|make\.com|wa\.me|\.(webp|jpe?g|png|mp4|woff2?)(\?|$)/, r => r.abort());
    const queue = list.slice();
    const one = async (p, u) => {
      for (const sel of ['.offer .offer-p', '.offer ul.offer-inc li']) {
        try {
          await p.goto(base + '/' + u + (u.includes('/') ? '' : '?lang=en'), { waitUntil: 'load' }); await p.waitForTimeout(300);
          const el = p.locator(sel).first();
          if (!(await el.count()) || !(await el.isVisible())) continue; // la tarjeta no se ve en esta pantalla
          const y0 = await p.evaluate(() => scrollY);
          if (name === 'móvil') await el.tap(); else await el.click();
          await p.waitForTimeout(800);
          const st = await p.evaluate(() => {
            const pop = [...document.querySelectorAll('.dp-pop')].some(x => !x.hidden && x.offsetParent !== null);
            const m = document.getElementById('bk-modal'); return { pop, sheet: !!(m && !m.hidden), y: scrollY, path: location.pathname };
          });
          const pkRow = await el.evaluate(e => /pickup|pick-up|recogida|ramassage|prise en charge|recolha|busca no hotel|abholung|prelievo|odbi/i.test(e.textContent || ''));
          if (pkRow) { if (Math.abs(st.y - y0) < 40) errs.push(name + ' ' + u + ' ' + sel + ': fila de recogida no baja a la tabla'); }
          // 28-dic: en vivo el calendario se abría y se cerraba en el mismo toque; ahora se exige calendario abierto u hoja
          else if (!st.pop && !st.sheet) errs.push(name + ' ' + u + ' ' + sel + ': tocar no abre el calendario ni la reserva');
        } catch (e) { errs.push(name + ' ' + u + ' ' + sel + ': ' + e.message.split('\n')[0]); }
      }
    };
    await Promise.all([0, 1, 2, 3].map(async () => { const p = await ctx.newPage(); let u; while ((u = queue.shift())) await one(p, u); await p.close(); }));
    await ctx.close();
  }
  await b.close(); srv.close();
  if (errs.length) { console.error(errs.join('\n')); process.exit(1); }
  console.log('OK tarjeta de oferta tocable en ' + list.length + ' páginas de tour (móvil + escritorio)');
})();
