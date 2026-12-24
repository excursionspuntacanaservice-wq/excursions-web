// Anti-regreso 23-dic (regla CRO: primera pantalla con precio + recogida + botón). En las páginas de hotel ("Saona desde tu hotel",
// Airbnb, un tour por zona; las tours-from-* no: ahí manda la tabla con Reservar, check_hotel_top_13dic.py) las fechas "Mañana / Pasado mañana / Otra fecha" quedaban a 820–1.030 px en un móvil de 664 px visibles.
// Revisa en iPhone 13 una muestra de cada familia e idioma: fechas dentro de la primera pantalla, UNA sola vez, con el enlace a reservar,
// y el botón de siempre (.top-cta) en su sitio. Uso: node tools/check_fechas_primera_pantalla_23dic.js
const { chromium, devices } = require('playwright');
const fs = require('fs'), path = require('path'), http = require('http');
const ROOT = path.resolve(__dirname, '..');
const RX = /class="top-cta"><a class="btn btn-sea[^>]*href="[^"]*#bk-side"/, SKIP = /class="top-cta"><a[^>]*href="[^"]*(samana|dolphin|delfin|private-boat|barco-privado)/;
function sample() {
  const fam = {};
  for (const d of ['', 'es', 'fr', 'de', 'pt', 'it', 'pl'].filter(x => fs.existsSync(path.join(ROOT, x))))
    for (const f of fs.readdirSync(path.join(ROOT, d)).filter(f => f.endsWith('.html')).sort()) {
      const s = fs.readFileSync(path.join(ROOT, d, f), 'utf8'); if (!RX.test(s) || SKIP.test(s) || !s.includes('<main id="main"><article class="art"') || /^(tours-from|excursiones-desde)-/.test(f)) continue;
      const k = d + '/' + f.split('-').slice(0, 2).join('-'); (fam[k] = fam[k] || []).push((d ? d + '/' : '') + f);
    }
  return Object.values(fam).flatMap(l => l.filter((_, i) => i % 12 === 0));
}
const types = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.css': 'text/css' };
const srv = http.createServer((q, r) => {
  const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0]));
  if (!f.startsWith(ROOT) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { 'Content-Type': types[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r);
});
srv.listen(0, '127.0.0.1', async () => {
  const base = 'http://127.0.0.1:' + srv.address().port, list = sample(), queue = list.slice(), errs = [];
  if (list.length < 40) errs.push('solo ' + list.length + ' páginas en la muestra (esperado >= 40)');
  const b = await chromium.launch(), ctx = await b.newContext({ ...devices['iPhone 13'], locale: 'en-US' });
  await ctx.route(u => u.hostname !== '127.0.0.1' || /\.(webp|jpe?g|png|mp4)$/.test(u.pathname), r => r.abort());
  await Promise.all([0, 1, 2, 3].map(async () => {
    const p = await ctx.newPage(); let u;
    while ((u = queue.shift())) try {
      await p.goto(base + '/' + u, { waitUntil: 'load' }); await p.waitForTimeout(150);
      const s = await p.evaluate(() => { const w = document.querySelectorAll('main .dq-hotel'), a = w[0] && w[0].querySelector('a.dq-b'), c = document.querySelector('.top-cta a.btn-sea');
        return { n: w.length, y: w[0] ? Math.round(w[0].getBoundingClientRect().bottom) : 0, h: innerHeight, href: a ? a.getAttribute('href') : '', cta: !!(c && c.offsetParent) }; });
      if (s.n !== 1) errs.push(u + ': ' + s.n + ' tiras de fechas (esperado 1)');
      else if (s.y > s.h) errs.push(u + ': fechas fuera de la primera pantalla (' + s.y + ' > ' + s.h + ')');
      if (!/date=\d{4}-\d{2}-\d{2}#bk-side$/.test(s.href)) errs.push(u + ': la fecha no lleva a reservar (' + s.href + ')');
      if (!s.cta) errs.push(u + ': falta el botón principal');
    } catch (e) { errs.push(u + ': ' + e.message.split('\n')[0]); }
    await p.close();
  }));
  await b.close(); srv.close();
  if (errs.length) { console.error(errs.join('\n')); process.exit(1); }
  console.log('OK fechas en la primera pantalla: ' + list.length + ' páginas de hotel en móvil');
});
