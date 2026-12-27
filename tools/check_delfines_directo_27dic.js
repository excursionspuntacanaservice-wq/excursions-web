// Anti-regreso 27-dic (Carlos): los delfines se pagan en la web desde mañana, en los 7 idiomas, sin consultar antes.
// La hora de la tabla se enseña como aproximada y no se manda (Make guarda POR CONFIRMAR). Tras las 10 PM RD, mañana ya no se puede.
// Uso: python3 -m http.server 8765 (en la raíz) y node tools/check_delfines_directo_27dic.js
const { chromium, devices } = require('playwright');
const reloj = t => `{const D=Date,o=${Date.parse(t)}-D.now();window.Date=class extends D{constructor(...a){a.length?super(...a):super(D.now()+o)}static now(){return D.now()+o}}}`;
const DIA = '2026-12-28T14:00:00Z', NOCHE = '2026-12-29T02:30:00Z'; // 10 AM y 10:30 PM RD del 28-dic
(async () => {
  const b = await chromium.launch(), errs = [];
  const casos = ['', 'es/', 'fr/', 'pt/', 'de/', 'it/', 'pl/'].map(l => [l, DIA, true]).concat([['', NOCHE, false]]);
  await Promise.all(casos.map(async ([l, t, puede]) => {
    const ctx = await b.newContext({ ...devices['iPhone 13'], locale: (l || 'en/').slice(0, 2) }), id = (l || 'en/') + (puede ? '' : ' tras las 10 PM');
    let post = null;
    await ctx.route(x => x.hostname !== 'localhost', r => { if (r.request().method() === 'POST' && /hook\.us2\.make/.test(r.request().url())) post = post || new URLSearchParams(r.request().postData() || ''); return r.abort(); });
    await ctx.addInitScript(reloj(t));
    const p = await ctx.newPage(); p.on('pageerror', e => errs.push(id + ' error JS ' + e.message));
    await p.goto(`http://localhost:8765/${l}dolphin-explorer.html?date=2026-12-29#bk-side`); await p.waitForTimeout(500);
    const r = await p.evaluate(async () => {
      const w = t => new Promise(z => setTimeout(z, t)), f = document.querySelector('#bk-m'), d = f.querySelector('[name=date]').value;
      const set = (n, v) => { const i = f.querySelector(`[name=${n}]`); if (i) { i.value = v; i.dispatchEvent(new Event('input', { bubbles: true })); i.dispatchEvent(new Event('change', { bubbles: true })); } };
      const nx = f.querySelector('.bk-next'), nt = nx ? nx.textContent : ''; if (nx && !nx.hidden) nx.click(); await w(200);
      set('hotel', 'Riu Republica'); set('email', 'test@example.com'); set('name', 'Prueba Prueba'); set('whatsapp', '18095550100'); await w(200);
      const t = f.querySelector('.pk-time'), out = { d, t: t && !t.hidden ? t.textContent : '', pay: f.querySelector('.pay').textContent, dis: nt + ' ' + f.textContent };
      f.requestSubmit(); await w(300); return out;
    });
    await p.waitForTimeout(300);
    if (!puede) { if (r.d === '2026-12-29' || (post && post.get('date') === '2026-12-29')) errs.push(id + ': deja reservar mañana'); return ctx.close(); }
    if (r.d !== '2026-12-29') errs.push(`${id}: fecha "${r.d}"`);
    if (!/240/.test(r.pay)) errs.push(`${id}: botón "${r.pay}"`);
    if (!/7:50 AM.*\. .+/.test(r.t) || /✓/.test(r.t) || (l !== '' && /We confirm/.test(r.t))) errs.push(`${id}: aviso "${r.t}"`);
    if (/Available on|Check availability|Disponible el|Ver disponibilidad|Dispon[ií]vel em|Disponible le|Verfügbar am|Disponibile il|Dostępne/i.test(r.dis)) errs.push(id + ': dice que hay lugar antes de confirmarlo');
    if (!post) errs.push(id + ': no envió la reserva');
    else if (post.get('tour') !== 'Dolphin Explorer' || post.get('date') !== '2026-12-29' || post.get('adults') !== '2' || post.get('pickup_time')) errs.push(`${id}: mandó ${post}`);
    await ctx.close();
  }));
  await b.close();
  console.log(errs.length ? errs.join('\n') : 'OK: delfines se pagan desde mañana en 7 idiomas, sin hora confirmada');
  process.exit(errs.length ? 1 : 0);
})();
