// Anti-regreso 28-dic: en las 3 páginas de cruceros (EN/ES/DE) tocar la fila de un barco abre WhatsApp con barco y
// fecha escritos; las escalas pasadas no se ven. iPhone 13 y escritorio. Sirve el repo en local.
const { chromium, devices } = require('playwright');
const http = require('http'), fs = require('fs'), path = require('path');
const ROOT = path.join(__dirname, '..');
const PAGES = ['saona-from-la-romana-cruise-port.html', 'es/isla-saona-desde-puerto-cruceros-la-romana.html', 'de/saona-ab-kreuzfahrthafen-la-romana.html'];
const MIME = { '.html': 'text/html', '.js': 'application/javascript', '.css': 'text/css' };
const srv = http.createServer((req, res) => {
  const p = path.join(ROOT, decodeURIComponent(req.url.split('?')[0]));
  fs.readFile(p, (e, b) => { if (e) { res.statusCode = 404; return res.end(); } res.setHeader('Content-Type', MIME[path.extname(p)] || 'application/octet-stream'); res.end(b); });
});
(async () => {
  await new Promise(r => srv.listen(8791, r));
  const br = await chromium.launch(); const fail = [];
  for (const dev of [devices['iPhone 13'], { viewport: { width: 1280, height: 800 } }]) {
    const ctx = await br.newContext(dev);
    await ctx.route(/wa\.me/, r => r.fulfill({ status: 200, contentType: 'text/html', body: 'ok' }));
    for (const pg of PAGES) {
      const page = await ctx.newPage();
      await page.route(/clarity|googletag|facebook/, r => r.abort());
      await page.goto('http://localhost:8791/' + pg, { waitUntil: 'load' });
      const info = await page.evaluate(() => {
        const hoy = new Date(Date.now() - 4 * 3600e3).toISOString().slice(0, 10);
        const rows = [...document.querySelectorAll('.cr-tbl tr[data-cd]')];
        return { total: rows.length, pastVisible: rows.filter(r => r.dataset.cd < hoy && !r.hidden).length,
          go: rows.filter(r => r.classList.contains('cr-go')).length, futuro: rows.filter(r => r.dataset.cd >= hoy).length };
      });
      if (info.total < 50) fail.push(pg + ': filas ' + info.total);
      if (info.pastVisible) fail.push(pg + ': escalas pasadas visibles ' + info.pastVisible);
      if (info.go !== info.futuro || !info.go) fail.push(pg + ': filas tocables ' + info.go + '/' + info.futuro);
      if (info.go) {
        const row = page.locator('.cr-tbl tr.cr-go').first();
        const barco = (await row.locator('td').nth(1).textContent()).trim();
        const [pop] = await Promise.all([page.waitForEvent('popup', { timeout: 5000 }).catch(() => null), row.locator('td').nth(1).click()]);
        if (!pop) fail.push(pg + ': tocar fila no abre WhatsApp');
        else {
          const u = decodeURIComponent(pop.url());
          if (!/wa\.me|whatsapp/.test(u) || !u.includes(barco)) fail.push(pg + ': link sin barco ' + u.slice(0, 120));
          await pop.close();
        }
      }
      await page.close();
    }
    await ctx.close();
  }
  await br.close(); srv.close();
  if (fail.length) { console.log(fail.join('\n')); process.exit(1); }
  console.log('OK cruceros: filas tocables y escalas pasadas ocultas en', PAGES.length, 'páginas (móvil y escritorio)');
})();
