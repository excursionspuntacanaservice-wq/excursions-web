// Anti-regreso Carlos 24-dic-2026: Saona VIP desde Uvero Alto = $135 adulto / $75 niño también con 4 o más personas (antes $120 / $60).
// La Saona clásica no cambia: Uvero 2–3 = $90 / $52.50, 4+ = $85 / $42.50. Bávaro VIP $120 / $60.
// Mismo cálculo que Make 7588539 (checkout v10). Uso: python3 -m http.server 8765 (en la raíz) y node tools/check_vip_uvero_24dic.js
const { chromium } = require('playwright');
const assert = require('assert');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 844 } });
  await p.route(/^https?:\/\/(?!localhost)/, (r) => r.abort());
  const put = (h, v) => h.evaluate((el, v) => { el.value = v; el.dispatchEvent(new Event('input')); el.dispatchEvent(new Event('change')); }, v);
  for (const [page, cases] of [
    ['saona-vip.html', [['Excellence Punta Cana', 4, 0, '$540'], ['Excellence Punta Cana', 4, 2, '$690'], ['Zoetry Agua Punta Cana', 2, 0, '$270'],
      ['Riu Republica', 4, 0, '$480'], ['Riu Republica', 4, 1, '$540']]],
    ['es/saona-vip.html', [['Excellence Punta Cana', 5, 0, '$675'], ['Riu Republica', 2, 0, '$240']]],
    ['saona-island.html', [['Excellence Punta Cana', 4, 0, '$340'], ['Excellence Punta Cana', 2, 0, '$180']]],
  ]) {
    await p.goto('http://localhost:8765/' + page);
    const f = p.locator('form.bk[data-mode=pay]').first();
    for (const [hotel, a, c, want] of cases) {
      await put(f.locator('[name=adults]'), a); await put(f.locator('[name=children]'), c);
      await put(f.locator('input[name=hotel]'), hotel);
      const t = await f.locator('.pay').textContent();
      assert.ok(t.includes(want), `${page} ${hotel} ${a}+${c}: esperaba ${want}, salió "${t}"`);
      if (/vip/.test(page) && /Excellence/.test(hotel)) { const z = await f.locator('.bk-zone-msg').textContent(); assert.ok(/135/.test(z) && !/120/.test(z), `${page} mensaje de zona: "${z}"`); }
    }
    console.log('ok', page);
  }
  await b.close(); console.log('OK Saona VIP Uvero $135 / $75 con cualquier grupo');
})().catch((e) => { console.error(e.message); process.exit(1); });
