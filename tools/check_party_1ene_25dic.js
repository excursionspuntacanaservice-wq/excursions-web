// Anti-regreso 31-dic (Carlos): Party Boat y snorkel cerrados a ventas nuevas para el 1-ene-2027. Ni con la fecha en el enlace se puede reservar ese
// día; la reserva normal (30-dic y 2-ene) sigue igual y con su hora. Uso: python3 -m http.server 8765 (en la raíz) y node tools/check_party_1ene_25dic.js
const { chromium, devices } = require('playwright');
const L = ['', 'es/', 'fr/', 'pt/', 'de/', 'it/', 'pl/'], T = ['party-boat.html', 'snorkeling-punta-cana.html'], NO = '2027-01-01';
const C = [['party-boat-from-bavaro-princess.html', NO, false], ['es/snorkel-desde-bahia-principe.html', NO, false], ...T.flatMap(t => L.map(l => [l + t, NO, false])), ['party-boat.html', '2026-12-30', true], ['es/party-boat.html', '2027-01-02', true], ['snorkeling-punta-cana.html', '2027-01-02', true]];
(async () => {
  const b = await chromium.launch(), errs = [];
  const uno = async ([u, day, abre]) => {
    const ctx = await b.newContext({ ...devices['iPhone 13'], locale: 'en-US' }), now = Date.parse(abre && day < '2026-12-31' ? '2026-12-28T14:00:00Z' : '2026-12-31T14:00:00Z');
    let post = null;
    await ctx.route(x => x.hostname !== 'localhost', r => { if (r.request().method() === 'POST' && /hook\.us2\.make/.test(r.request().url())) { const q = new URLSearchParams(r.request().postData() || ''); if (q.has('adults')) post = post || q; } return r.abort(); });
    await ctx.addInitScript(`{const D=Date,o=${now}-D.now();window.Date=class extends D{constructor(...a){a.length?super(...a):super(D.now()+o)}static now(){return D.now()+o}}}`);
    const p = await ctx.newPage(), id = `${u} ${day}`;
    await p.goto(`http://localhost:8765/${u}?date=${day}#bk-side`); await p.waitForTimeout(500);
    const r = await p.evaluate(async NO => {
      if (!document.querySelector('#bk-m')) return { d: '', q: [], forz: false }; // página de hotel: sin formulario propio
      const w = t => new Promise(z => setTimeout(z, t)), f = document.querySelector('#bk-m'), d = f.querySelector('[name=date]').value;
      const set = (n, v) => { const i = f.querySelector(`[name=${n}]`); if (i) { i.value = v; i.dispatchEvent(new Event('input', { bubbles: true })); i.dispatchEvent(new Event('change', { bubbles: true })); } };
      const q = [...document.querySelectorAll('.dp-qb')].map(x => x.dataset.d); f._dp.pick(NO); const forz = f.querySelector('[name=date]').value === NO;
      const nx = f.querySelector('.bk-next'); if (nx && !nx.hidden) nx.click(); await w(200);
      set('hotel', 'Riu Republica'); set('email', 'test@example.com'); set('name', 'Prueba Prueba'); set('whatsapp', '18095550100'); await w(200);
      f.requestSubmit(); await w(300); return { d, q, forz };
    }, NO);
    await p.waitForTimeout(300);
    if (r.q.includes(NO) || r.forz) errs.push(`${id}: el calendario deja elegir el 1-ene`);
    if (await p.locator(`a[href*="date=${NO}"]`).count()) errs.push(`${id}: un enlace lleva al 1-ene`);
    if (!abre) { const t = await p.evaluate(() => [...document.querySelectorAll('p.tmrw,p.v2-tom')].map(x => x.textContent).join(' ')), i = u.match(/^(\w\w)\//); // y dice la próxima salida, en su idioma
      if (!/\b1\b.*\b2\b/.test(t) || (i && /does not run/.test(t))) errs.push(`${id}: no avisa de la próxima salida: "${t.slice(0, 90)}"`); }
    if (abre) {
      if (r.d !== day) errs.push(`${id}: fecha ${r.d}`);
      if (!post) errs.push(`${id}: no envió la reserva`); else if (post.get('date') !== day || !post.get('pickup_time')) errs.push(`${id}: mandó ${post.get('date')} "${post.get('pickup_time')}"`);
    } else if (r.d === NO || post) errs.push(`${id}: se puede reservar el 1-ene (fecha "${r.d}", envío ${post && post.get('date')})`);
    await ctx.close();
  };
  const q = C.slice(); await Promise.all([1, 2, 3, 4].map(async () => { let c; while ((c = q.shift())) await uno(c).catch(e => errs.push(`${c[0]}: ${String(e).split('\n')[0]}`)); }));
  await b.close();
  console.log(errs.length ? errs.join('\n') : 'OK: 1-ene cerrado en Party Boat y snorkel, 7 idiomas; los demás días se reservan');
  process.exit(errs.length ? 1 : 0);
})();
