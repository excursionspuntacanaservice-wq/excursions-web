// Anti-regreso 31-dic: si el tour de la página no sale mañana, la primera pantalla dice cuáles sí salen, con la fecha puesta. 7 idiomas.
// Uso: python3 -m http.server 8765 (en la raíz) y node tools/check_manana_si_salen_31dic.js
const { chromium, devices } = require('playwright');
const L = ['', 'es/', 'fr/', 'pt/', 'de/', 'it/', 'pl/'];
const F = [], S = ['saona-island', 'party-boat', 'snorkeling-punta-cana', 'catalina-island'];
// 31-dic, Carlos: el 1-ene no se vende ninguno de los que se enlazaban (F vacío)
// [ahora UTC, día siguiente, [página, enlaces esperados]]
const C = [
  ['2026-12-31T16:00:00Z', '2027-01-01', [...L.map(l => [l + 'horseback-riding.html', F]), ['es/saona-island.html', F], ['buggy.html', F], ['es/samana.html', F], ['party-boat.html', []], ['es/snorkeling-punta-cana.html', []], ['dolphin-explorer.html', []], ['saona-island-from-riu-republica.html', F], ['es/buggy-atv-desde-riu-republica.html', F]]],
  ['2026-12-24T16:00:00Z', '2026-12-25', [['horseback-riding.html', []], ['es/saona-island.html', []]]],
  ['2027-01-01T03:00:00Z', '2027-01-01', [['es/horseback-riding.html', []]]], // después de las 10 PM ya no se reserva para mañana
  ['2027-01-09T16:00:00Z', '2027-01-10', [['es/samana.html', S], ['horseback-riding.html', []]]], // mañana domingo: Samaná no sale
  ['2027-01-12T16:00:00Z', '2027-01-13', [['es/samana.html', []], ['es/horseback-riding.html', []], ['saona-island.html', []]]]];
(async () => {
  const b = await chromium.launch(), errs = [];
  for (const m of [devices['iPhone 13'], { viewport: { width: 1366, height: 800 } }]) await Promise.all(C.map(async ([now, tm, P]) => {
    const ctx = await b.newContext({ ...m, locale: 'en-US' }); await ctx.route(u => u.hostname !== 'localhost', r => r.abort());
    await ctx.addInitScript(`{const D=Date,o=${Date.parse(now)}-D.now();window.Date=class extends D{constructor(...a){a.length?super(...a):super(D.now()+o)}static now(){return D.now()+o}}}`);
    const p = await ctx.newPage(), bad = (u, x) => errs.push(`${now} ${m.viewport.width} ${u}: ${x}`);
    for (const [u, w] of P) {
      if ((await p.goto('http://localhost:8765/' + u)).status() !== 200) { bad(u, 'no abre'); continue; } await p.waitForTimeout(250);
      const s = await p.evaluate(() => { const e = document.querySelectorAll('.alt-tm'); return { n: e.length, v: !!(e[0] && e[0].offsetParent), t: e[0] ? e[0].textContent : '', y: e[0] ? e[0].getBoundingClientRect().top + scrollY : 0, a: e[0] ? [...e[0].querySelectorAll('a')].map(x => x.getAttribute('href')) : [] }; });
      const want = w.map(k => `${k}.html?date=${tm}#bk-side`);
      if (s.a.join() !== want.join()) bad(u, `enlaces [${s.a}], esperados [${want}]`);
      if (w.length && (s.n !== 1 || !s.v)) bad(u, 'aviso repetido o invisible');
      if (w.length && m.isMobile && s.y > 1400) bad(u, 'aviso muy abajo: ' + s.y);
      if (/^(fr|pt|de|it|pl|es)\//.test(u) && /does not run/.test(s.t)) bad(u, 'aviso en inglés');
    }
    if (P[0][1].length) { // tocar un enlace abre ese tour con la fecha ya elegida
      await p.goto('http://localhost:8765/' + P[0][0]); await p.waitForTimeout(300); await p.click('.alt-tm a:last-child', { timeout: 4000 }).catch(() => bad(P[0][0], 'no hay enlace que tocar')); await p.waitForTimeout(1500);
      if (!(await p.evaluate(() => [...document.querySelectorAll('[name=date]')].map(x => x.value))).includes(tm)) bad(P[0][0], 'el enlace no deja la fecha puesta en ' + p.url());
    }
    await ctx.close();
  }));
  await b.close(); if (errs.length) { console.error(errs.join('\n')); process.exit(1); }
  console.log('OK mañana sí salen: avisos y enlaces con fecha, 7 idiomas');
})();
