// Anti-regreso 1-ene-2027: en el móvil, al elegir la fecha en la tarjeta de arriba la barra de abajo pasa a decir el total, el día y cuántos van, con
// "Continuar"; sigue a las personas; y su toque abre el paso 2 con ese mismo total. Sin fecha no cambia nada. Uso: node tools/check_barra_fecha_1ene.js
const { chromium, devices } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '..'), M = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.svg': 'image/svg+xml' };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); if (!fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'Content-Type': M[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r); });
const DIRS = ['', 'es/', 'fr/', 'de/', 'pt/', 'it/', 'pl/'], SIG = { '': 'Continue', 'es/': 'Continuar', 'fr/': 'Continuer', 'de/': 'Weiter', 'pt/': 'Continuar', 'it/': 'Continua', 'pl/': 'Dalej' };
let P = []; for (const d of DIRS) { if (!fs.existsSync(path.join(ROOT, d))) continue; const x = fs.readdirSync(path.join(ROOT, d)).filter(f => { if (!f.endsWith('.html')) return false; const s = fs.readFileSync(path.join(ROOT, d, f), 'utf8'); return /class="qk[ "]/.test(s) && /class="mbar/.test(s) && /data-open="bk-modal"/.test(s); });
  P.push(...(x.length > 12 ? x.filter((f, i) => f === 'index.html' || i % Math.ceil(x.length / 2) === 0) : x).map(f => [d, f])); }
const barra = () => { const m = document.querySelector('.mbar'); return { b: m.querySelector('.mbar-p b').textContent, s: m.querySelector('.mbar-p span:not(.mbar-from)').textContent, bt: m.querySelector('[data-open]').textContent, t: document.querySelector('.qk .qk-t').textContent }; };
(async () => {
  await new Promise(k => srv.listen(0, k)); const B = 'http://localhost:' + srv.address().port + '/', b = await chromium.launch(), bad = [], cola = P.slice();
  await Promise.all([1, 2, 3, 4].map(async () => { for (let u = cola.shift(); u; u = cola.shift()) {
    const [d, f] = u, n = d + f, c = await b.newContext({ ...devices['iPhone SE'], locale: 'en-US' }); await c.route(x => !x.href.startsWith(B), r => r.abort());
    const p = await c.newPage(); await p.addInitScript(() => { const d = Object.getOwnPropertyDescriptor(Node.prototype, 'textContent'); Object.defineProperty(Node.prototype, 'textContent', { ...d, set(v) { if (d.get.call(this) !== String(v)) d.set.call(this, v); } }); }); // navegadores que no avisan si el texto no cambia
    p.on('pageerror', e => bad.push(n + ' ' + e.message)); await p.goto(B + n, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(250);
    const a = await p.evaluate(barra); if (a.bt === SIG[d] || /\d \D+$/.test(a.s)) bad.push(n + ': la barra cambia sin fecha ' + JSON.stringify(a));
    await p.evaluate(() => document.querySelector('.qk .dp-qb').click()); await p.waitForTimeout(80); let e = await p.evaluate(barra);
    if (e.b !== e.t || e.bt !== SIG[d] || !/ · 2 \D+$/.test(e.s)) bad.push(n + ': la barra no dice total y fecha ' + JSON.stringify(e));
    await p.evaluate(() => document.querySelector('.qk [name=adults]').parentNode.querySelector('[data-step="1"]').click()); await p.waitForTimeout(80); const g = await p.evaluate(barra);
    if (g.b !== g.t || g.b === e.b || !/ · 3 \D+$/.test(g.s)) bad.push(n + ': la barra no sigue a las personas ' + JSON.stringify(g));
    const an = await p.evaluate(() => { const m = document.querySelector('.mbar'), r = m.querySelector('[data-open]').getBoundingClientRect(); return { cabe: r.right <= innerWidth && m.scrollWidth <= innerWidth && m.getBoundingClientRect().height < 110, h: m.getBoundingClientRect().height }; }); if (!an.cabe) bad.push(n + ': la barra no cabe a 320 px ' + an.h);
    await p.evaluate(() => document.querySelector('.mbar [data-open="bk-modal"]').click()); await p.waitForTimeout(150);
    const h = await p.evaluate(() => { const f = document.getElementById(document.querySelector('.qk').dataset.target), x = f.querySelector('[name=email]'); return { ok: x.getClientRects().length > 0, t: f.textContent }; }); if (!h.ok || h.t.indexOf(g.b) < 0) bad.push(n + ': el paso 2 no abre con ' + g.b);
    await c.close(); } }));
  await b.close(); srv.close(); if (bad.length || !P.length) { console.log('MAL\n' + bad.join('\n')); process.exit(1); } console.log('OK barra con total y fecha en ' + P.length + ' páginas');
})();
