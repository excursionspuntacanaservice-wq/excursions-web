// Prueba REAL en móvil (7-dic): toques y tecleo como un cliente, no valores puestos por JS.
// La prueba diaria (e2e_checkout.js) prueba en escritorio y rellena por JS: si el móvil falla, no lo ve.
// Casos: Saona EN, Saona ES, página de hotel (hotel prellenado #231), Cancún; y "reserva a medias" (correo escrito + salir).
// El aviso a Make de reserva a medias se intercepta y NO se envía (solo se comprueba que sale). Stripe: se abre, no se paga.
const { chromium, devices } = require('playwright');
const fs = require('fs');
const CASES = [
  { name: 'PC Saona EN', url: 'https://excursionspuntacana.net/saona-island.html?interno=1&e2e=1' },
  { name: 'PC Saona ES', url: 'https://excursionspuntacana.net/es/saona-island.html?interno=1&e2e=1' },
  { name: 'PC hotel Lopesan', url: 'https://excursionspuntacana.net/tours-from-lopesan-costa-bavaro.html?interno=1&e2e=1' },
  { name: 'PC hotel Sunscape ES', url: 'https://excursionspuntacana.net/es/excursiones-desde-sunscape-coco-punta-cana.html?interno=1&e2e=1' },
  { name: 'Cancún', url: 'https://excursionscancun.net/?interno=1&e2e=1' },
];
fs.mkdirSync('shots', { recursive: true });
const log = (...a) => console.log(...a);

async function run(browser, c, half) {
  const ctx = await browser.newContext({ ...devices['iPhone 13'], locale: c.name.includes('ES') ? 'es-ES' : 'en-US' });
  const p = await ctx.newPage();
  const errs = [], hooks = [];
  p.on('pageerror', (e) => errs.push('JS: ' + e.message));
  await p.route(/hook\.us2\.make\.com\/pm9fpulxtr8ptub5lwp91qq6f436ephj|hook\.us2\.make\.com\/.*/, async (r) => {
    const u = r.request().url();
    if (/pm9fpulx/.test(u)) { hooks.push('medias'); return r.abort(); }
    return r.continue();
  });
  const tag = c.name.replace(/\W+/g, '_') + (half ? '_medias' : '');
  const shot = (s) => p.screenshot({ path: `shots/${tag}_${s}.png` }).catch(() => {});
  try {
    const resp = await p.goto(c.url, { waitUntil: 'load', timeout: 45000 });
    if (!resp || resp.status() !== 200) return `página ${resp && resp.status()}`;
    await p.waitForTimeout(1500); await shot('1');
    // 1) botón visible para reservar
    let form = p.locator('form.bk[data-mode="pay"]:visible').first();
    if (!(await form.count())) {
      const cta = p.locator('[data-open="bk-modal"]:visible, a[href="#bk-side"]:visible, .hero-cta:visible').first();
      if (!(await cta.count())) return 'sin botón de reservar visible';
      await cta.tap(); await p.waitForTimeout(800);
      form = p.locator('form.bk[data-mode="pay"]:visible').first();
      if (!(await form.count())) return 'el botón no abrió el formulario';
    }
    await shot('2');
    // 2) fecha con el calendario (toques)
    const dpb = form.locator('.dp-btn');
    if (await dpb.count()) {
      await dpb.tap(); await p.waitForTimeout(400);
      const days = form.locator('.dp-pop .dp-d:not([disabled])');
      const n = await days.count(); if (!n) return 'calendario sin días';
      await days.nth(Math.min(5, n - 1)).tap(); await p.waitForTimeout(400);
    } else {
      const q = form.locator('.dp-qb:visible').first(); if (await q.count()) await q.tap();
    }
    const nx = form.locator('.bk-next:visible');
    if (await nx.count()) { await nx.tap(); await p.waitForTimeout(700); }
    await shot('3');
    // 3) paso 2: tecleo real
    const em = form.locator('[name=email]');
    if (!(await em.isVisible())) return 'paso 2: correo no visible';
    await em.tap(); await p.keyboard.type('prueba.movil@excursionspuntacana.net', { delay: 15 });
    const h = form.locator('[name=hotel]');
    if (await h.isVisible()) { const v = await h.inputValue(); if (!v) { await h.tap(); await p.keyboard.type('PRUEBA MOVIL Riu Palace', { delay: 15 }); } else log(`  ${c.name}: hotel prellenado "${v}"`); }
    await shot('4');
    if (half) {
      // se va sin pagar: tiene que salir el aviso de "reserva a medias"
      await em.blur?.().catch(() => {});
      await p.goto('about:blank'); await p.waitForTimeout(800);
      return hooks.length ? 'ok (aviso reserva a medias enviado)' : 'NO salió el aviso de reserva a medias';
    }
    // 4) botón pagar (el fijo de móvil si está)
    const pay = form.locator('button.pay:visible').first();
    if (!(await pay.count())) return 'sin botón pagar visible';
    await pay.tap();
    try { await p.waitForURL(/checkout\.stripe\.com/, { timeout: 40000 }); await p.waitForTimeout(1500); await shot('5_stripe'); return 'ok (Stripe abrió)'; }
    catch (e) {
      await shot('5_fallo');
      const msg = await p.evaluate(() => [...document.querySelectorAll('form.bk .msg, form.bk [role=status], form.bk .err')].filter(x => !x.hidden && x.textContent.trim()).map(x => x.textContent.trim()).join(' | ')).catch(() => '');
      return 'NO abrió Stripe' + (msg ? ' — aviso: ' + msg.slice(0, 200) : '');
    }
  } catch (e) { await shot('err'); return 'error: ' + String(e.message || e).split('\n')[0].slice(0, 200); }
  finally { if (errs.length) log(`  ${c.name} errores JS: ${errs.slice(0, 3).join(' || ')}`); await ctx.close(); }
}

(async () => {
  const b = await chromium.launch();
  let bad = 0;
  for (const c of CASES) { const r = await run(b, c, false); log(`${c.name}: ${r}`); if (!r.startsWith('ok')) bad++; }
  for (const c of [CASES[0], CASES[1]]) { const r = await run(b, c, true); log(`${c.name} (se va sin pagar): ${r}`); if (!r.startsWith('ok')) bad++; }
  await b.close();
  process.exit(bad ? 1 : 0);
})();
