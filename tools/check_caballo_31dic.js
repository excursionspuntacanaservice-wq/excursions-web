// Anti-regreso 29-dic-2026 (dueño): los caballos no salen el 31-dic-2026 (ni el 1-ene). Calendario, atajos, enlaces de fecha y textos, en 7 idiomas.
// Uso: python3 -m http.server 8765 (en la raíz) y node tools/check_caballo_31dic.js
const { chromium, devices } = require('playwright');
const L = ['', 'es/', 'fr/', 'pt/', 'de/', 'it/', 'pl/'], P = L.map(l => l + 'horseback-riding.html').concat(['horseback-riding-from-riu-republica.html', 'es/paseo-a-caballo-desde-riu-republica.html', 'horseback-riding-punta-cana-dates.html', 'es/paseo-a-caballo-punta-cana-fechas.html', 'horseback-riding-punta-cana-price.html']);
const DIAS = [['2026-12-29T16:00:00Z', '2026-12-30', ''], ['2026-12-30T16:00:00Z', '2027-01-02', '31'], ['2026-12-30T03:00:00Z', '2027-01-02', ''], ['2026-12-31T16:00:00Z', '2027-01-02', '1']];
(async () => {
  const b = await chromium.launch(), errs = [];
  await Promise.all(DIAS.map(async ([now, first, aviso]) => {
    const ctx = await b.newContext({ ...devices['iPhone 13'], locale: 'en-US' });
    await ctx.route(u => u.hostname !== 'localhost', r => r.abort());
    await ctx.addInitScript(`{const D=Date,o=${Date.parse(now)}-D.now();window.Date=class extends D{constructor(...a){a.length?super(...a):super(D.now()+o)}static now(){return D.now()+o}}}`);
    const p = await ctx.newPage(), bad = (u, m) => errs.push(`${now} ${u}: ${m}`);
    for (const u of P) {
      const r = await p.goto('http://localhost:8765/' + u); if (r.status() !== 200) { bad(u, r.status()); continue; }
      await p.waitForTimeout(250);
      const s = await p.evaluate(() => ({ q: [...document.querySelectorAll('.dp-qb')].map(x => x.dataset.d), a: [...document.querySelectorAll('a[href*="date="]:not(.alt-tm a)')].map(x => x.getAttribute('href')), t: [...document.querySelectorAll('p.tmrw,p.v2-tom')].map(x => x.textContent).join(' ') }));
      for (const x of s.q.concat(s.a)) if (/2026-12-31|2027-01-01/.test(x) && !/party|saona|snork/.test(x)) bad(u, 'ofrece ' + x);
      if (/horseback-riding\.html$/.test(u)) { if (!s.q.length) bad(u, 'sin atajos de fecha'); else if (s.q[0] !== first) bad(u, `primera fecha ${s.q[0]}, esperada ${first}`); }
      if (!!aviso !== (/\b(31|1|1er)\b/.test(s.t) && /\b2\b/.test(s.t))) bad(u, `aviso mal: "${s.t.slice(0, 120)}"`);
      if (aviso && /^(fr|pt|de|it|pl)\//.test(u) && /does not run/.test(s.t)) bad(u, 'aviso en inglés');
    }
    // Llegada con la fecha cerrada en el enlace: no puede quedar elegida
    await p.goto('http://localhost:8765/horseback-riding.html?date=2026-12-31#bk-side'); await p.waitForTimeout(400);
    if ((await p.evaluate(() => [...document.querySelectorAll('[name=date]')].map(x => x.value))).includes('2026-12-31')) bad('?date=2026-12-31', 'fecha elegida');
    // Portada: la tarjeta de caballos no lleva a un día cerrado; los demás tours sí salen el 31
    for (const u of ['index.html', 'es/index.html']) { await p.goto('http://localhost:8765/' + u); await p.waitForTimeout(250); const h = await p.evaluate(() => [...document.querySelectorAll('a[href*="date="]')].map(x => x.getAttribute('href'))); for (const x of h) if (/horse|caballo/.test(x) && /2026-12-31|2027-01-01/.test(x)) bad(u, x); }
    if (aviso === '31') { await p.goto('http://localhost:8765/catalina-island.html'); await p.waitForTimeout(300); if (!(await p.evaluate(() => [...document.querySelectorAll('.dp-qb')].map(x => x.dataset.d))).includes('2026-12-31')) bad('catalina-island.html', 'el 31-dic sí sale'); }
    await ctx.close();
  }));
  const fs = require('fs');
  for (const f of fs.readdirSync('.').concat(fs.readdirSync('es').map(x => 'es/' + x))) if (/(horseback-riding|paseo-a-caballo).*\.html$/.test(f) && /December 25, 2026 (or|and) January 1|25 de diciembre de 2026 (ni|y) el 1 de enero/.test(fs.readFileSync(f, 'utf8'))) errs.push(f + ': le falta el 31-dic');
  await b.close(); if (errs.length) { console.error(errs.slice(0, 25).join('\n')); process.exit(1); }
  console.log('OK caballos cerrados el 31-dic y el 1-ene, 7 idiomas');
})();
