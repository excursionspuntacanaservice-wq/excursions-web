// Anti-regreso 23-dic: la Saona no sale el 25-dic ni el 1-ene (proveedor 12-dic-2026). Con el reloj en 24-dic y 31-dic, las páginas
// "Saona desde tu hotel" y "mañana" no pueden ofrecer ese día ni decir "¿Vas mañana? Sí". Un día normal no cambia nada.
// Uso: python3 -m http.server 8765 (en la raíz) y node tools/check_festivos_manana_23dic.js
const { chromium, devices } = require('playwright');
const PAGES = ['saona-island-from-riu-republica.html', 'es/isla-saona-desde-riu-republica.html', 'fr/saona-island-from-riu-republica.html', 'pl/saona-island-from-riu-republica.html', 'saona-island.html', 'es/saona-island.html', 'fr/saona-island.html', 'saona-tomorrow.html', 'es/isla-saona-manana.html', 'punta-cana-excursions-tomorrow.html', 'saona-vip.html'];
(async () => {
  const b = await chromium.launch(), errs = [];
  await Promise.all([['2026-12-24T14:00:00Z', '2026-12-25', true], ['2026-12-31T14:00:00Z', '2027-01-01', true], ['2026-12-28T14:00:00Z', '', false]].map(async ([now, off, hol]) => {
    const ctx = await b.newContext({ ...devices['iPhone 13'], locale: 'en-US' });
    await ctx.route(u => u.hostname !== 'localhost', r => r.abort());
    await ctx.addInitScript(`{const D=Date,o=${Date.parse(now)}-D.now();window.Date=class extends D{constructor(...a){a.length?super(...a):super(D.now()+o)}static now(){return D.now()+o}}}`);
    const p = await ctx.newPage();
    for (const u of PAGES) {
      const r = await p.goto('http://localhost:8765/' + u); if (r.status() !== 200) { if (u.includes('vip')) continue; errs.push(u + ' ' + r.status()); continue; }
      await p.waitForTimeout(250);
      const s = await p.evaluate(() => ({ dq: [...document.querySelectorAll('.dq-hotel a.dq-b:not(.dq-o)')].map(a => a.getAttribute('href')), t: [...document.querySelectorAll('p.tmrw,p.v2-tom')].map(x => x.textContent).join(' ') }));
      const said = /25|1 (de enero|janvier|stycznia)|January 1/.test(s.t) && /26|2 (de enero|janvier|stycznia)|January 2/.test(s.t);
      if (off && s.dq.some(h => h.includes(off))) errs.push(`${now} ${u}: ofrece ${off}`);
      if (/-from-riu|-desde-riu/.test(u) && s.dq.length !== 2) errs.push(`${now} ${u}: ${s.dq.length} fechas (esperado 2)`);
      if (hol && !u.includes('vip') && !said) errs.push(`${now} ${u}: no avisa de que mañana no sale: "${s.t.slice(0, 90)}"`);
      if (!hol && /does not run|no sale el|n’a pas lieu|nie odbywa/.test(s.t)) errs.push(`${now} ${u}: aviso de festivo en día normal`);
    }
    await ctx.close();
  }));
  // Calendario de cada tour: caballo 25-dic y 1-ene, y Saona bloqueados; Samaná también; snorkel los dos días y Party Boat el 1-ene (Carlos 31-dic). Y de 12 a 4 AM RD la Saona
  // ofrece el mismo día y el checkout es el que lo acepta (v8, Make 7576430): 20-dic un cliente probó 5 veces y v7 lo rechazó.
  await Promise.all([['horseback-riding.html', '2026-12-24T14:00:00Z', '2026-12-25', false], ['horseback-riding.html', '2026-12-31T14:00:00Z', '2027-01-01', false], ['horseback-riding.html', '2026-12-28T14:00:00Z', '2026-12-29', true],
    ['party-boat.html', '2026-12-31T14:00:00Z', '2027-01-01', false], ['party-boat.html', '2026-12-24T14:00:00Z', '2026-12-25', true], ['snorkeling-punta-cana.html', '2026-12-24T14:00:00Z', '2026-12-25', false], ['es/snorkeling-punta-cana.html', '2026-12-31T14:00:00Z', '2027-01-01', false], ['de/snorkeling-punta-cana.html', '2026-12-24T14:00:00Z', '2026-12-25', false], ['snorkeling-punta-cana.html', '2026-12-28T14:00:00Z', '2026-12-29', true],
    ['samana.html', '2026-12-24T14:00:00Z', '2026-12-25', false], ['es/samana.html', '2026-12-31T14:00:00Z', '2027-01-01', false], ['samana.html', '2026-12-28T14:00:00Z', '2026-12-29', true],
    ['buggy.html', '2026-12-24T14:00:00Z', '2026-12-25', false], ['es/buggy.html', '2026-12-31T14:00:00Z', '2027-01-01', false], ['buggy.html', '2026-12-28T14:00:00Z', '2026-12-29', true], ['atv.html', '2026-12-24T14:00:00Z', '2026-12-25', false], ['de/atv.html', '2026-12-31T14:00:00Z', '2027-01-01', false],
    ['catalina-island.html', '2026-12-24T14:00:00Z', '2026-12-25', false], ['es/catalina-island.html', '2026-12-31T14:00:00Z', '2027-01-01', false], ['santo-domingo.html', '2026-12-24T14:00:00Z', '2026-12-25', false], ['santo-domingo.html', '2026-12-28T14:00:00Z', '2026-12-29', true], ['saona-vip.html', '2026-12-24T14:00:00Z', '2026-12-25', false], ['es/saona-vip.html', '2026-12-31T14:00:00Z', '2027-01-01', false], ['saona-vip.html', '2026-12-28T14:00:00Z', '2026-12-29', true],
    ['saona-island.html', '2026-12-24T14:00:00Z', '2026-12-25', false], ['saona-island.html', '2026-12-28T05:00:00Z', '2026-12-28', true], ['saona-island.html', '2026-12-28T09:00:00Z', '2026-12-28', false], ['es/saona-island.html', '2026-12-28T05:00:00Z', '2026-12-28', true]].map(async ([u, now, day, ok]) => {
    const ctx = await b.newContext({ ...devices['iPhone 13'], locale: 'en-US' });
    await ctx.route(x => x.hostname !== 'localhost', r => r.abort());
    await ctx.addInitScript(`{const D=Date,o=${Date.parse(now)}-D.now();window.Date=class extends D{constructor(...a){a.length?super(...a):super(D.now()+o)}static now(){return D.now()+o}}}`);
    const p = await ctx.newPage(), r = await p.goto('http://localhost:8765/' + u); if (r.status() !== 200) errs.push(u + ' ' + r.status());
    await p.waitForTimeout(400);
    const q = await p.evaluate(() => [...document.querySelectorAll('.dp-qb')].map(x => x.dataset.d));
    // 24-dic: ninguna otra fila de fechas de la página (dq) puede enlazar un día en que el tour no sale
    if (!ok && await p.locator(`a[href*="date=${day}"]:not(.alt-tm a)`).count()) errs.push(`${now} ${u}: un botón de fecha lleva a ${day}`);
    if (!q.length) errs.push(`${u}: sin atajos de fecha`);
    if (q.includes(day) !== ok) errs.push(`${now} ${u}: ${day} ${ok ? 'no se ofrece' : 'se ofrece'} (${q.join(', ')})`);
    await ctx.close();
  }));
  if (!require('fs').readFileSync('app.js', 'utf8').includes("var HOOK = 'https://hook.us2.make.com/vltk2rjofnamalnoqjqu73projgi94nb'")) errs.push('app.js no usa el checkout v15 (Make 7686949 = v14 7684352 = v13 7637758: Saona mismo día 12–4 AM, caballos cerrados 31-dic y 1-ene)');
  await b.close(); if (errs.length) { console.error(errs.join('\n')); process.exit(1); }
  console.log('OK Saona 25-dic y 1-ene: fechas y "mañana" correctos');
})();
