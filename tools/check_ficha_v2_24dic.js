// 24-dic: snorkel, caballo y ATV con ficha de precio en móvil (tools/ficha_v2_24dic.py).
// En los 7 idiomas: precio y fecha o botón en la 1ª pantalla, sin desborde; en snorkel la fecha, las personas y el total
// llegan iguales a la reserva; en caballo y ATV la fecha tocada llega a la hoja. No envía ningún formulario.
const { chromium, devices } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const root = path.join(__dirname, '..');
const srv = http.createServer((q, r) => { const f = path.join(root, decodeURIComponent(q.url.split('?')[0])); if (!f.startsWith(root) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); return r.end(); }
  const t = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.webp': 'image/webp', '.jpg': 'image/jpeg', '.svg': 'image/svg+xml' }[path.extname(f)] || 'application/octet-stream'; r.writeHead(200, { 'content-type': t }); fs.createReadStream(f).pipe(r); });
(async () => {
  await new Promise(ok => srv.listen(0, ok)); const base = 'http://localhost:' + srv.address().port + '/', bad = [];
  const b = await chromium.launch();
  for (const l of ['', 'es/', 'fr/', 'pt/', 'de/', 'it/', 'pl/']) {
    const c = await b.newContext({ ...devices['iPhone 13'], locale: (l || 'en/').slice(0, 2) });
    await c.route('**/*', r => r.request().url().startsWith(base) && r.request().method() === 'GET' ? r.continue() : r.abort());
    for (const f of ['snorkeling-punta-cana', 'horseback-riding', 'atv', 'dolphin-explorer']) {
      const p = await c.newPage(), w = l + f; p.on('pageerror', e => bad.push(w + ' error JS ' + e.message));
      await p.goto(base + l + f + '.html'); const dlf = f[0] === 'd'; await p.waitForSelector(dlf ? '.offer .hero-cta' : '.offer .dp-qb, .offer .dq-b', { timeout: 8000 }).catch(() => bad.push(w + ' sin fechas'));
      const m = await p.evaluate(() => { const y = s => { const e = document.querySelector(s); return e ? e.getBoundingClientRect().top : 9999; };
        return { precio: y('.offer-p b'), fecha: Math.min(y('.offer .dp-qb'), y('.offer .dq-b'), y('.offer button.hero-cta[data-open]')), ancho: document.documentElement.scrollWidth - innerWidth }; });
      if (m.precio > 560) bad.push(w + ' precio fuera de la 1ª pantalla ' + m.precio);
      if (m.fecha > 640) bad.push(w + ' fecha fuera de la 1ª pantalla ' + m.fecha);
      if (m.ancho > 0) bad.push(w + ' desborda ' + m.ancho);
      const q = f[0] === 's';
      if (q) { await p.locator('.qk .step').nth(0).locator('.sb').nth(1).click(); await p.locator('.qk .step').nth(1).locator('.sb').nth(1).click();
        const t = await p.locator('.qk-t').textContent(); if (!/227[.,]50/.test(t)) bad.push(w + ' total 3 adultos + 1 niño = ' + t); }
      if (dlf) { await p.locator('.offer .hero-cta').click(); await p.waitForTimeout(300); if (await p.locator('#bk-modal').isHidden()) bad.push(w + ' el botón no abre la reserva'); if ((!l || l === 'es/') && /tomorrow|mañana/i.test(await p.locator('.offer').textContent())) bad.push(w + ' ofrece mañana'); await p.close(); continue; }
      const d = await p.locator(q ? '.qk .dp-qb' : '.offer .dq-b[data-d]').last(), dia = await d.getAttribute('data-d'); await d.click();
      if (q) await p.locator('.qk-go').click();
      await p.waitForTimeout(400);
      const r = await p.evaluate(() => { const g = n => { const e = document.querySelector('#bk-m [name=' + n + ']'); return e ? e.value : ''; }; const m = document.getElementById('bk-modal'); return { abierta: !!m && !m.hidden, date: g('date'), a: g('adults'), c: g('children') }; });
      if (!r.abierta) bad.push(w + ' la reserva no se abre');
      if (!r.date || (dia && r.date !== dia)) bad.push(w + ' fecha ' + dia + ' llega como ' + r.date);
      if (q && (r.a !== '3' || r.c !== '1')) bad.push(w + ' personas ' + r.a + '/' + r.c);
      await p.close();
    }
    await c.close();
  }
  await b.close(); srv.close();
  if (bad.length) { console.log('FALLA ficha v2\n' + bad.join('\n')); process.exit(1); }
  console.log('OK ficha v2 en móvil: 28 páginas, precio y fecha en la 1ª pantalla, fecha y personas llegan a la reserva');
})();
