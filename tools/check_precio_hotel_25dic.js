// 25-dic-2026: en las páginas por hotel de Party Boat, snorkel y Catalina, el precio escrito es el que cobra la reserva al abrirla
// con ese hotel (2 adultos). Uso: python3 -m http.server 8765 (en la raíz) y node tools/check_precio_hotel_25dic.js
const { chromium } = require('playwright'), fs = require('fs');
const PEND = /royalton-splash/; // su zona de precio está por decidir (25-dic); al decidirse, quitar esta línea
(async () => {
  const pages = fs.readdirSync('.').filter((f) => /^(party-boat|snorkeling|catalina-island)-from-.*\.html$/.test(f) && !/-hotels\.html$/.test(f) && !PEND.test(f)), err = [];
  const b = await chromium.launch(), ctx = await b.newContext({ viewport: { width: 390, height: 844 } });
  await ctx.route(/^https?:\/\/(?!localhost)/, (r) => r.abort());
  const uno = async (p, f) => {
    const s = fs.readFileSync(f, 'utf8'), m = s.match(/href="([a-z-]+\.html\?hotel=([^"#]+)#bk-side)"/);
    // $55 es el precio de grupo de 30 o más del Party Boat, no el de la reserva normal
    const q = [...s.replace(/<[^>]+>/g, '').matchAll(/\$(\d+) per (?:person|adult)/g)].find((x) => x[1] !== '55');
    if (!m || !q) { err.push(`${f}: sin enlace de reserva con hotel o sin precio por persona`); return; }
    const pr = +q[1];
    await p.goto('http://localhost:8765/' + m[1]);
    const fm = p.locator('form.bk[data-mode=pay]').first();
    await fm.locator('[name=adults]').evaluate((el) => { el.value = 2; el.dispatchEvent(new Event('input')); el.dispatchEvent(new Event('change')); });
    const t = await fm.locator('.pay').textContent();
    if (!t.includes('$' + 2 * pr)) err.push(`${f}: la página dice $${pr} y la reserva cobra "${t.trim()}"`);
  };
  const cola = pages.slice();
  await Promise.all([1, 2, 3, 4].map(async () => { const p = await ctx.newPage(); while (cola.length) await uno(p, cola.shift()); }));
  await b.close();
  if (pages.length < 100) err.push(`solo ${pages.length} páginas`);
  if (err.length) { console.error(err.join('\n')); process.exit(1); }
  console.log(`OK precio por hotel: ${pages.length} páginas dicen lo mismo que cobra la reserva`);
})().catch((e) => { console.error(e.message); process.exit(1); });
