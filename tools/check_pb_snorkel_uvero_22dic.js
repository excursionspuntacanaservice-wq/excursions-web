// Anti-regreso Carlos 22-dic-2026: Party Boat y Snorkel +$10 desde Uvero Alto, Cap Cana y Macao ($75; niño snorkel $37.50).
// Bávaro y RIU Palace Macao siguen $65. Mismo cálculo que Make 7556085 (checkout v7).
// Uso: python3 -m http.server 8765 (en la raíz) y node tools/check_pb_snorkel_uvero_22dic.js
const { chromium } = require('playwright');
const assert = require('assert');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 844 } });
  await p.route(/^https?:\/\/(?!localhost)/, (r) => r.abort());
  const set = (h, v) => h.evaluate((el, v) => { el.value = v; el.dispatchEvent(new Event('input')); el.dispatchEvent(new Event('change')); }, v);
  const num = (f, n, v) => f.locator(`[name=${n}]`).evaluate((el, v) => { el.value = v; el.dispatchEvent(new Event('input')); el.dispatchEvent(new Event('change')); }, v);
  for (const [page, cases] of [
    ['party-boat.html', [['Excellence Punta Cana', 2, 0, '$150'], ['Hard Rock Hotel', 2, 0, '$150'], ['Sanctuary Cap Cana', 2, 0, '$150'], ['Riu Republica', 2, 0, '$130'], ['Riu Palace Macao', 2, 0, '$130']]],
    ['es/party-boat.html', [['Royalton CHIC Punta Cana', 2, 0, '$150'], ['Barcelo Bavaro Palace', 2, 0, '$130']]],
    ['snorkeling-punta-cana.html', [['Dreams Macao Beach', 2, 1, '$187.50'], ['Barcelo Bavaro Palace', 2, 1, '$162.50'], ['Riu Palace Macao', 2, 0, '$130'], ['Zoetry Agua', 2, 0, '$150']]],
  ]) {
    await p.goto('http://localhost:8765/' + page);
    const f = p.locator('form.bk[data-mode=pay]').first();
    for (const [hotel, a, c, want] of cases) {
      await num(f, 'adults', a); if (await f.locator('[name=children]').count()) await num(f, 'children', c);
      await set(f.locator('input[name=hotel]'), hotel);
      const t = await f.locator('.pay').textContent();
      assert.ok(t.includes(want), `${page} ${hotel} ${a}+${c}: esperaba ${want}, salió "${t}"`);
    }
  }
  await b.close(); console.log('OK pb/snorkel +$10 zona lejana');
})().catch((e) => { console.error(e.message); process.exit(1); });
