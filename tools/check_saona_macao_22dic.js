// Anti-regreso Carlos 22-dic-2026: Saona clásica desde Macao (Dreams Macao, Hard Rock) con 1–3 personas = $75 adulto / $37.50 niño
// (niño = SUPUESTO) + $60 de transporte por reserva. 4+ = $85 / $42.50. RIU Palace Macao $75 sin transporte. Uvero, Cap Cana, VIP y
// Catalina sin cambio. Mismo cálculo que Make 7556085 (checkout v7, variable mc) y Sofía (pricing.js esMacao).
// Uso: python3 -m http.server 8765 (en la raíz) y node tools/check_saona_macao_22dic.js
const { chromium } = require('playwright');
const assert = require('assert');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 844 } });
  await p.route(/^https?:\/\/(?!localhost)/, (r) => r.abort());
  const set = (h, v) => h.evaluate((el, v) => { el.value = v; el.dispatchEvent(new Event('input')); el.dispatchEvent(new Event('change')); }, v);
  const num = (f, n, v) => f.locator(`[name=${n}]`).evaluate((el, v) => { el.value = v; el.dispatchEvent(new Event('input')); el.dispatchEvent(new Event('change')); }, v);
  for (const [page, cases] of [
    ['saona-island.html', [['Dreams Macao Beach Punta Cana', 2, 0, '$210'], ['Hard Rock Hotel Punta Cana', 1, 0, '$135'], ['Dreams Macao Beach Punta Cana', 2, 1, '$247.50'],
      ['Hard Rock Hotel Punta Cana', 3, 0, '$285'], ['Dreams Macao Beach Punta Cana', 4, 0, '$340'], ['Hard Rock Hotel Punta Cana', 3, 1, '$297.50'],
      ['Riu Palace Macao', 2, 0, '$150'], ['Excellence Punta Cana', 2, 0, '$180'], ['Barcelo Bavaro Palace', 2, 0, '$150']]],
    ['es/saona-island.html', [['Dreams Macao Beach', 2, 0, '$210'], ['Hard Rock Hotel', 4, 0, '$340']]],
    ['catalina-island.html', [['Dreams Macao Beach', 2, 0, '$170']]],
  ]) {
    await p.goto('http://localhost:8765/' + page);
    const f = p.locator('form.bk[data-mode=pay]').first();
    for (const [hotel, a, c, want] of cases) {
      await num(f, 'adults', a); if (await f.locator('[name=children]').count()) await num(f, 'children', c);
      await set(f.locator('input[name=hotel]'), hotel);
      const t = await f.locator('.pay').textContent();
      assert.ok(t.includes(want), `${page} ${hotel} ${a}+${c}: esperaba ${want}, salió "${t}"`);
      if (/saona/.test(page) && /Dreams Macao|Hard Rock/.test(hotel)) { const z = await f.locator('.bk-zone-msg').textContent(); assert.ok(/\$60/.test(z), `${page} sin aviso de transporte: "${z}"`); }
    }
  }
  await b.close(); console.log('OK Saona Macao $75 + $60 transporte (<4)');
})().catch((e) => { console.error(e.message); process.exit(1); });
