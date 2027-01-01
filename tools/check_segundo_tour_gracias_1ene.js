// Anti-regreso 1-ene-2027: la página de gracias propone UN segundo tour con día, total, hotel, personas y correo puestos, y abre en el paso 2.
// Precio = el de la página del tour (y el de zona lejana). No ofrece lo ya pagado, ni total con niños, ni nada desde Bayahibe o sin reserva reciente.
const { chromium, devices } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '..'), M = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.svg': 'image/svg+xml' };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); if (!fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'Content-Type': M[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r); });
const REF = 'EPC-261231190643-872';
(async () => {
  await new Promise(k => srv.listen(0, k)); const B = 'http://localhost:' + srv.address().port + '/', b = await chromium.launch(), bad = [];
  const d = new Date(Date.now() + 12 * 864e5); while ((d.getUTCMonth() === 11 && d.getUTCDate() > 20) || (d.getUTCMonth() === 0 && d.getUTCDate() < 3)) d.setUTCDate(d.getUTCDate() + 1);
  const F = d.toISOString().slice(0, 10), F2 = new Date(+d + 864e5).toISOString().slice(0, 10);
  const abre = async (dir, o) => { const c = await b.newContext({ ...devices['iPhone 13'], locale: 'en-US' }); await c.route(x => !x.href.startsWith(B), r => r.abort()); const p = await c.newPage(); p.on('pageerror', e => bad.push(dir + ' ' + e.message));
    await p.goto(B + dir + 'thanks.html?ref=' + REF); if (await p.locator('.st2-b').count()) bad.push(dir + ': sale sin reserva');
    await p.evaluate(x => localStorage.setItem('epc_resume', JSON.stringify(x)), { p: '/' + dir + 'saona-island.html', slug: 'saona-island', tour: 'Saona', d: F, a: '2', c: '0', i: '0', hotel: 'Riu Republica', email: 'jordy@example.com', t: Date.now(), ...o }); await p.reload(); await p.waitForTimeout(150); return p; };
  const v = p => p.evaluate(() => { const s = document.querySelector('.st2-b'); return s ? { t: s.textContent, h: s.querySelector('.btn-sea').getAttribute('href'), n: s.querySelectorAll('a').length } : null; });
  for (const dir of ['', 'es/', 'fr/', 'pt/', 'de/', 'it/', 'pl/']) {
    const p = await abre(dir, {}); let s = await v(p);
    if (!s || !/\$130/.test(s.t) || !/Riu Republica/.test(s.t) || !/snorkeling-punta-cana\.html\?resume=1&utm_source=2tour-gracias$/.test(s.h) || /undefined|\{/.test(s.t)) { bad.push(dir + ': tarjeta mal ' + JSON.stringify(s)); continue; }
    const wa = await p.evaluate(() => [...document.querySelectorAll('a[href*="wa.me/"]')].map(a => decodeURIComponent(a.href))); if (!wa.length || wa.some(x => x.indexOf(REF) < 0)) bad.push(dir + ': WhatsApp sin la referencia');
    await p.reload(); await p.waitForTimeout(150); if (!await v(p)) bad.push(dir + ': se pierde al recargar');
    await p.locator('.st2-b .btn-sea').click(); await p.waitForTimeout(1100);
    const r = await p.evaluate(() => { const f = [...document.querySelectorAll('form.bk')].find(x => { const e = x.querySelector('[name=email]'); return e && e.getClientRects().length; }); const g = n => f.querySelector('[name=' + n + ']').value; return f ? { d: g('date'), a: g('adults'), h: g('hotel'), e: g('email'), t: f.textContent.indexOf('$130') >= 0 } : null; });
    if (!r || r.d !== F2 || r.a !== '2' || r.h !== 'Riu Republica' || r.e !== 'jordy@example.com' || !r.t) bad.push(dir + ': el paso 2 no llega puesto ' + JSON.stringify(r));
    await p.context().close();
  }
  const casos = [['zona lejana $75', { hotel: 'Hyatt Ziva Cap Cana' }, s => s && /\$150/.test(s.t)], ['con niños sin total', { c: '2' }, s => s && !/\$/.test(s.t) && s.n === 1 && !/resume/.test(s.h)], ['snorkel pagado, party boat', { slug: 'snorkeling-punta-cana' }, s => s && /party-boat/.test(s.h) && /18/.test(s.t)],
    ['snorkel pagado con niños, nada', { slug: 'snorkeling-punta-cana', c: '1' }, s => !s], ['Bayahibe, nada', { hotel: 'Dreams Dominicus' }, s => !s], ['grupo, nada', { a: '12' }, s => !s]];
  for (const [n, o, ok] of casos) { const p = await abre('', o), s = await v(p); if (!ok(s)) bad.push(n + ': ' + JSON.stringify(s)); await p.context().close(); }
  for (const [f, a] of [['snorkeling-punta-cana.html', '65'], ['party-boat.html', '65']]) if (!fs.readFileSync(path.join(ROOT, f), 'utf8').includes('data-adult="' + a + '"')) bad.push(f + ': cambió el precio; cambiarlo también en la tarjeta de gracias (app.js)');
  await b.close(); srv.close(); if (bad.length) { console.log('MAL\n' + bad.join('\n')); process.exit(1); } console.log('OK segundo tour en gracias');
})();
