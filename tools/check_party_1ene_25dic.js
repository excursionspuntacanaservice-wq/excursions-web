// Anti-regreso 25-dic (Carlos): el Party Boat del 1-ene-2027 se vende, pero barco, hora y recogida se confirman por WhatsApp:
// la web no enseña ni manda a Make ninguna hora ese día (Make guarda POR CONFIRMAR). Otro día sí la manda.
// Uso: python3 -m http.server 8765 (en la raíz) y node tools/check_party_1ene_25dic.js
const { chromium, devices } = require('playwright');
const CLOCK = `{const D=Date,o=${Date.parse('2026-12-28T14:00:00Z')}-D.now();window.Date=class extends D{constructor(...a){a.length?super(...a):super(D.now()+o)}static now(){return D.now()+o}}}`;
(async () => {
  const b = await chromium.launch(), errs = [];
  await Promise.all([['party-boat.html', '2027-01-01', false], ['es/party-boat.html', '2027-01-01', false], ['de/party-boat.html', '2027-01-01', false], ['party-boat.html', '2026-12-30', true]].map(async ([u, day, hora]) => {
    const ctx = await b.newContext({ ...devices['iPhone 13'], locale: 'en-US' });
    let post = null;
    await ctx.route(x => x.hostname !== 'localhost', r => { if (r.request().method() === 'POST' && /hook\.us2\.make/.test(r.request().url())) post = post || new URLSearchParams(r.request().postData() || ''); return r.abort(); });
    await ctx.addInitScript(CLOCK);
    const p = await ctx.newPage(), id = `${u} ${day}`;
    await p.goto(`http://localhost:8765/${u}?date=${day}#bk-side`); await p.waitForTimeout(500);
    const r = await p.evaluate(async () => {
      const w = t => new Promise(z => setTimeout(z, t)), f = document.querySelector('#bk-m'), d = f.querySelector('[name=date]').value;
      const set = (n, v) => { const i = f.querySelector(`[name=${n}]`); if (i) { i.value = v; i.dispatchEvent(new Event('input', { bubbles: true })); i.dispatchEvent(new Event('change', { bubbles: true })); } };
      const nx = f.querySelector('.bk-next'); if (nx && !nx.hidden) nx.click(); await w(200);
      set('hotel', 'Riu Republica'); set('email', 'test@example.com'); set('name', 'Prueba Prueba'); set('whatsapp', '18095550100'); await w(200);
      const t = f.querySelector('.pk-time'), s = f.querySelector('.pk-shift');
      const out = { d, t: t && !t.hidden ? t.textContent : '', shift: !!s && !s.hidden };
      f.requestSubmit(); await w(300); return out;
    });
    await p.waitForTimeout(300);
    if (r.d !== day) errs.push(`${id}: fecha ${r.d}`);
    if (!post) errs.push(`${id}: no envió la reserva`); else {
      if (post.get('date') !== day) errs.push(`${id}: mandó ${post.get('date')}`);
      if (!!post.get('pickup_time') !== hora) errs.push(`${id}: pickup_time "${post.get('pickup_time')}"`);
    }
    if (/\d:\d\d/.test(r.t) !== hora || !r.t) errs.push(`${id}: aviso "${r.t}"`);
    if (r.shift !== hora) errs.push(`${id}: elección de barco ${r.shift ? 'visible' : 'oculta'}`);
    await ctx.close();
  }));
  await b.close();
  console.log(errs.length ? errs.join('\n') : 'OK: Party Boat del 1-ene sin hora; otro día con hora');
  process.exit(errs.length ? 1 : 0);
})();
