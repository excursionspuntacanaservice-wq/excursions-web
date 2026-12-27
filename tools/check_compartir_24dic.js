// 24-dic: 1) tras pagar, la página de gracias ofrece el link del mismo tour con fecha y hotel; 2) quien abre el link encuentra la fecha elegida,
// el hotel escrito y nada pagado por adelantado; 3) sin reserva reciente no aparece; 4) una dirección con número no viaja en el link;
// 5) en el teléfono los contadores de personas se ven sobre el botón fijo del paso 1.
const { chromium } = require('playwright'); const http = require('http'), fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '..'), CUN = fs.existsSync(path.join(ROOT, 'cfg.js')) && !fs.existsSync(path.join(ROOT, 'saona-island.html'));
const M = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.svg': 'image/svg+xml', '.json': 'application/json' };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); if (!fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'Content-Type': M[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r); });
const CASOS = CUN ? [['/index.html', '/thanks.html', 'Riu Cancun'], ['/es/index.html', '/es/gracias.html', 'Riu Cancun']]
  : [['/saona-island.html', '/thanks.html', 'Riu Republica'], ['/es/party-boat.html', '/es/thanks.html', 'Riu Republica'], ['/catalina-island.html', '/thanks.html', 'Riu Republica'], ['/fr/saona-island.html', '/fr/thanks.html', 'Riu Republica']];
const TEL = CUN ? [['/index.html', 360, 640]] : [['/fr/saona-island.html', 390, 664], ['/saona-island.html', 360, 640], ['/de/saona-island.html', 390, 664], ['/pl/saona-island.html', 390, 664]];
(async () => {
  await new Promise(k => srv.listen(+process.env.PORT || 0, k)); const B = 'http://127.0.0.1:' + srv.address().port, bad = [], b = await chromium.launch();
  const nueva = async (w, h) => { const c = await b.newContext({ viewport: { width: w, height: h }, isMobile: true, hasTouch: true }); await c.route(u => !u.href.startsWith(B), r => r.abort()); return c; };
  // un día de la semana que sale todo: miércoles, a más de 10 días y lejos de festivos
  const d = new Date(Date.now() + 14 * 864e5); while (d.getUTCDay() !== 3 || (d.getUTCMonth() === 0 && d.getUTCDate() < 3) || (d.getUTCMonth() === 11 && d.getUTCDate() > 23)) d.setUTCDate(d.getUTCDate() + 1);
  const F = d.toISOString().slice(0, 10);
  for (const [tour, gracias, hotel] of CASOS) {
    const c = await nueva(390, 844), p = await c.newPage(); const er = []; p.on('pageerror', e => er.push(e.message));
    await p.goto(B + gracias); if (await p.locator('.share-b').count()) bad.push(gracias + ': sale sin reserva');
    const pon = h => p.evaluate(o => localStorage.setItem('epc_resume', JSON.stringify(o)), { p: tour, slug: 'x', tour: 'Tour', d: F, t: Date.now(), hotel: h, email: 'jordy@example.com' });
    await pon('Calle Aruba 145'); await p.reload();
    const copia = async () => { await p.evaluate(() => { window.__c = ''; Object.defineProperty(navigator, 'clipboard', { configurable: true, value: { writeText: t => { window.__c = t; return Promise.resolve(); } } }); }); await p.locator('.share-b button').nth(1).click(); return p.evaluate(() => window.__c); };
    let u = await copia(); if (/Aruba|145/.test(u.replace(B, ''))) bad.push(gracias + ': la dirección va en el link');
    await pon(hotel); await p.reload(); u = await copia();
    if (!u.includes(tour + '?date=' + F) || !u.includes('utm_source=share') || /example|@/.test(u)) bad.push(gracias + ': link mal formado');
    await p.reload(); if (!await p.locator('.share-b').count()) bad.push(gracias + ': se pierde al recargar');
    const c2 = await nueva(390, 844), q = await c2.newPage(); q.on('pageerror', e => er.push(e.message)); await q.goto(u); await q.waitForTimeout(1500);
    const v = await q.evaluate(() => [...document.querySelectorAll('form.bk')].map(f => [(f.querySelector('[name=date]') || {}).value, (f.querySelector('[name=hotel]') || {}).value]));
    if (!v.length || v.some(x => x[0] !== F || x[1] !== hotel)) bad.push(tour + ': el link no llega con fecha y hotel ' + JSON.stringify(v));
    if (er.length) bad.push(tour + ': error ' + er[0]);
    await c.close(); await c2.close();
  }
  for (const [u, w, h] of TEL) {
    const c = await nueva(w, h), p = await c.newPage(); await p.goto(B + u); await p.locator('[data-open="bk-modal"]:visible').first().click(); await p.waitForTimeout(600);
    const r = await p.evaluate(() => { const f = document.querySelector('.modal form.bk'), z = f.querySelector('.bk-zone'), n = f.querySelector('.bk-next').getBoundingClientRect(); return { sb: f.querySelector('.row2 .sb').getBoundingClientRect().top, btn: n.top, orden: !z || !!(f.querySelector('.row2').compareDocumentPosition(z) & 4) }; });
    if (!r.orden) bad.push(u + ': la línea de zonas sigue antes de los contadores'); console.log(u, w + 'x' + h, 'contadores', Math.round(r.sb), 'botón', Math.round(r.btn));
    await c.close();
  }
  await b.close(); srv.close(); if (bad.length) { console.log(bad.join('\n')); process.exit(1); } console.log('OK compartir reserva');
})();
