// Anti-regreso 31-dic: si el hotel ya viene puesto y está en la tabla de recogidas, el paso 2 lo resume en una línea con su hora y "Cambiar",
// y correo + botón de pagar caben en la pantalla del móvil. Sin hotel, o con uno desconocido, el campo sigue abierto. "Cambiar" lo reabre.
// Uso: node tools/check_hotel_resumido_31dic.js (levanta su propio servidor)
const { chromium, devices } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '..'), PAGES = ['saona-island.html', 'es/saona-island.html', 'fr/saona-island.html', 'de/saona-island.html', 'dolphin-explorer.html', 'party-boat.html', 'es/buggy.html', 'catalina-island.html'], HOTEL = 'Riu Republica';
const types = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.css': 'text/css' };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); if (!f.startsWith(ROOT) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'Content-Type': types[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r); });
srv.listen(0, '127.0.0.1', async () => {
  const base = 'http://127.0.0.1:' + srv.address().port + '/', b = await chromium.launch(), errs = [];
  await Promise.all([devices['iPhone 13'], { viewport: { width: 1280, height: 900 } }].map(async (dev, k) => {
    for (const u of PAGES) for (const [caso, h] of [['tabla', HOTEL], ['vacío', ''], ['desconocido', 'Casa de mi prima']]) {
      if (caso !== 'tabla' && u !== PAGES[0]) continue;
      const ctx = await b.newContext({ ...dev, locale: 'en-US' }); await ctx.route(x => x.hostname !== '127.0.0.1' || /\.(webp|jpe?g|png|mp4)$/.test(x.pathname), r => r.abort());
      const p = await ctx.newPage(), id = k ? '#bk-side' : '#bk-m', t = `${k ? 'pc' : 'móvil'} ${u} ${caso}: `;
      p.on('pageerror', e => errs.push(t + e.message)); await p.goto(base + u + (h ? '?hotel=' + encodeURIComponent(h) : '')); await p.waitForTimeout(300);
      if (!k) await p.evaluate(() => document.querySelector('[data-open="bk-modal"]').click());
      const s = await p.evaluate(id => { const f = document.querySelector(id), v = e => !!(e && e.getClientRects().length); [...f.querySelectorAll('.dp-qb')].find(x => !/-01-01$/.test(x.dataset.d)).click(); f.querySelector('.bk-next').click();
        const q = x => f.querySelector(x), st = () => ({ campo: v(q('[name=hotel]')), fila: v(q('.pk-hs')), txt: q('.pk-hs') ? q('.pk-hs').textContent : '', hora: v(q('.pk-time')) ? q('.pk-time').textContent : '', wa: v(q('.bk-wa3')) });
        const a = st(); a.mail = q('[name=email]').getBoundingClientRect().bottom; a.pay = q('.pay').getBoundingClientRect().top; a.val = q('[name=hotel]').value; const c = q('.pk-hs .bk-edit'); if (c) c.click(); return { a, d: st() }; }, id);
      if (caso === 'tabla') {
        if (s.a.campo || !s.a.fila || !s.a.txt.includes(h) || s.a.val !== h) errs.push(t + 'el hotel no sale resumido ' + JSON.stringify(s.a));
        if (!/\d{1,2}[:h ]*\d{2}/.test(s.a.hora)) errs.push(t + 'sin hora de recogida'); if (!s.a.wa) errs.push(t + 'sin botón de WhatsApp junto a pagar');
        if (!k && s.a.mail > s.a.pay) errs.push(t + 'el botón de pagar tapa el correo');
        if (!s.d.campo || s.d.fila) errs.push(t + '"Cambiar" no abre el campo');
      } else if (!s.a.campo || s.a.fila) errs.push(t + 'el campo del hotel debe seguir abierto');
      await ctx.close();
    }
  }));
  await b.close(); srv.close(); if (errs.length) { console.error(errs.join('\n')); process.exit(1); }
  console.log('OK hotel resumido en el paso 2: ' + PAGES.length + ' páginas, móvil y escritorio');
});
