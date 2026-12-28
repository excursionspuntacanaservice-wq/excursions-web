// Anti-regreso 28-dic: en el móvil, fecha y personas elegidas en la tarjeta de arriba no se pierden al abrir la reserva desde la barra de
// abajo (antes la hoja salía sin fecha y había que elegirla dos veces). También el botón de la tarjeta y la hoja abierta sin elegir nada.
// Prueba cada página con tarjeta rápida y barra. Uso: python3 -m http.server 8765 (en la raíz) y node tools/check_fecha_hoja_28dic.js
const { chromium, devices } = require('playwright'), fs = require('fs');
const BASE = process.env.BASE || 'http://localhost:8765/';
const DIRS = ['', 'es/', 'fr/', 'de/', 'pt/', 'it/', 'pl/'];
let PAGES = [];
for (const d of DIRS) for (const f of fs.readdirSync('./' + d)) {
  if (!f.endsWith('.html')) continue;
  const s = fs.readFileSync(d + f, 'utf8');
  if (/class="qk[ "]/.test(s) && /class="mbar/.test(s) && /data-open="bk-modal"/.test(s)) PAGES.push(d + f);
}
// muchas páginas con la misma plantilla (Cancún): portada y 3 por idioma
if (PAGES.length > 80) PAGES = DIRS.flatMap(d => { const x = PAGES.filter(f => f.startsWith(d) && !f.slice(d.length).includes('/')); return x.filter((f, i) => f === d + 'index.html' || i % Math.ceil(x.length / 3) === 0); });
if (process.argv[2]) PAGES = process.argv.slice(2);
function estado() {
  const v = e => !!e && e.getClientRects().length > 0, m = document.getElementById('bk-modal');
  const f = document.getElementById(document.querySelector('.qk').dataset.target), g = x => f.querySelector('[name=' + x + ']');
  return { open: !!m && !m.hidden, date: g('date').value, label: f.querySelector('.dp-v').textContent, ad: g('adults').value, paso2: v(g('email')) && !v(f.querySelector('.bk-next')) };
}
function elegir() { const c = document.querySelector('.qk .dp-qb'); if (!c) return ''; c.click(); return document.querySelector('.qk [name=date]').value; }
function barra() { const x = document.querySelector('.mbar [data-open="bk-modal"]'); if (x) x.click(); return !!x; }
function sumar() { const a = document.querySelector('.qk [name=adults]'); a.parentNode.querySelector('.sb[data-step="1"]').click(); return a.value; }
(async () => {
  const b = await chromium.launch(), errs = [], cola = PAGES.slice(), local = BASE.includes('localhost');
  await Promise.all([1, 2, 3, 4].map(async () => {
    for (let u = cola.shift(); u; u = cola.shift()) {
      const ctx = await b.newContext({ ...devices['iPhone 13'], locale: 'en-US' });
      const host = new URL(BASE).hostname; await ctx.route(x => x.hostname !== host, r => r.abort());
      const p = await ctx.newPage(); p.on('pageerror', e => errs.push(u + ' ' + e.message));
      const ir = async () => { await p.goto(BASE + u, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(local ? 200 : 1200); };
      await ir();
      const d = await p.evaluate(elegir), ad = await p.evaluate(sumar);
      if (!d) errs.push(u + ': sin atajo de fecha');
      if (!await p.evaluate(barra)) errs.push(u + ': sin botón en la barra');
      await p.waitForTimeout(100);
      let s = await p.evaluate(estado);
      if (!s.open || s.date !== d || s.ad !== ad || !s.paso2) errs.push(`${u}: la barra pierde la tarjeta (${d}, ${ad}): ${JSON.stringify(s)}`);
      await ir(); const e = await p.evaluate(elegir);
      await p.evaluate(() => document.querySelector('.qk .qk-go').click()); await p.waitForTimeout(100); s = await p.evaluate(estado);
      if (!s.open || s.date !== e || !s.paso2) errs.push(`${u}: el botón de la tarjeta falla: ${JSON.stringify(s)}`);
      await ir(); await p.evaluate(barra); await p.waitForTimeout(100); s = await p.evaluate(estado);
      if (!s.open || s.paso2 || s.date) errs.push(`${u}: sin fecha elegida, la hoja no empieza por la fecha: ${JSON.stringify(s)}`);
      await ctx.close();
    }
  }));
  await b.close();
  if (errs.length || !PAGES.length) { console.error('MAL\n' + errs.slice(0, 20).join('\n') + `\n(${errs.length} en ${PAGES.length} páginas)`); process.exit(1); }
  console.log(`OK la hoja hereda fecha y personas en ${PAGES.length} páginas`);
})();
