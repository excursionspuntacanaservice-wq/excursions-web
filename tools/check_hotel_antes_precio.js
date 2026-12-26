// Anti-regreso precio por zona (Carlos 11-dic y 14-dic) + 15-dic "vendemos y luego averiguamos": hotel desconocido se paga aquí.
// Uso: python3 -m http.server 8765 (en la raíz) y node tools/check_hotel_antes_precio.js
const { chromium } = require('playwright');
const assert = require('assert');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 844 } });
  await p.route(/^https?:\/\/(?!localhost)/, (r) => r.abort());
  const set = (h, v) => h.evaluate((el, v) => { el.value = v; el.dispatchEvent(new Event('input')); el.dispatchEvent(new Event('change')); }, v);
  await p.goto('http://localhost:8765/saona-island.html');
  const f = p.locator('form.bk[data-mode=pay]').first(), h = f.locator('input[name=hotel]'), pay = f.locator('.pay');
  assert.equal(await f.locator('input[name=hotel_later]').count(), 0, 'Saona sin "aún no sé mi hotel"');
  await set(h, 'Riu Republica'); assert.match(await pay.textContent(), /\$150/);
  // Carlos 14-dic: Uvero Alto (y Macao) $85 desde 2 personas; Cap Cana $85 minimo 4
  // Carlos 22-dic: Saona desde Macao con 1–3 personas = $75 + $60 de transporte por reserva (2 = $210); 4+ $85
  await set(h, 'Dreams Macao'); assert.match(await pay.textContent(), /\$210/);
  await set(h, 'Hard Rock Hotel'); assert.match(await pay.textContent(), /\$150/);  // Carlos 26-dic: Hard Rock dentro de la zona
  // Carlos 16-dic 9:22 PM: Saona desde Uvero Alto +$15/persona: clásica $90 (2 = $180), VIP $135. Macao y Cap Cana siguen $85.
  await set(h, 'Excellence Punta Cana'); assert.match(await pay.textContent(), /\$180/);
  // Carlos 25-dic: Royalton Splash (Playa Arena Gorda) = precio de Bávaro
  await set(h, 'Royalton Splash Punta Cana'); assert.match(await pay.textContent(), /\$150/);
  await set(h, 'Hyatt Ziva Cap Cana'); assert.match(await pay.textContent(), /4.*WhatsApp/);
  await f.locator('[name=adults]').evaluate((el) => { el.value = 1; el.dispatchEvent(new Event('input')); el.dispatchEvent(new Event('change')); });
  await set(h, 'Excellence Punta Cana'); assert.match(await pay.textContent(), /2.*WhatsApp/);
  await f.locator('[name=adults]').evaluate((el) => { el.value = 2; el.dispatchEvent(new Event('input')); el.dispatchEvent(new Event('change')); });
  // 15-dic Carlos "vendemos y luego averiguamos": hotel que la ruta no ubica = precio Punta Cana/Bávaro, se paga aquí
  await set(h, 'Drink Honest'); assert.match(await pay.textContent(), /\$150/); assert.doesNotMatch(await pay.textContent(), /WhatsApp/);
  await p.goto('http://localhost:8765/saona-vip.html');
  const fv = p.locator('form.bk[data-mode=pay]').first(), hv = fv.locator('input[name=hotel]'), payv = fv.locator('.pay');
  await set(hv, 'Sivory Punta Cana'); assert.match(await payv.textContent(), /\$270/);
  // Carlos 16-dic 10:22 PM: 4 o más desde Uvero = clásica $85; VIP $135 (Carlos 24-dic, antes $120)
  const ad4 = (fx) => fx.locator('[name=adults]').evaluate((el) => { el.value = 4; el.dispatchEvent(new Event('input')); el.dispatchEvent(new Event('change')); });
  await ad4(fv); await set(hv, 'Sivory Punta Cana'); assert.match(await payv.textContent(), /\$540/);
  await p.goto('http://localhost:8765/saona-island.html');
  const f4 = p.locator('form.bk[data-mode=pay]').first(); await ad4(f4);
  await set(f4.locator('input[name=hotel]'), 'Excellence Punta Cana'); assert.match(await f4.locator('.pay').textContent(), /\$340/);
  await p.goto('http://localhost:8765/saona-vip.html');
  await set(p.locator('form.bk[data-mode=pay]').first().locator('input[name=hotel]'), 'Barcelo Bavaro Palace');
  await set(hv, 'Barcelo Bavaro Palace'); assert.match(await payv.textContent(), /\$240/);
  await set(hv, 'Hyatt Ziva Cap Cana'); assert.match(await payv.textContent(), /WhatsApp/);
  await p.goto('http://localhost:8765/catalina-island.html');
  const fc = p.locator('form.bk[data-mode=pay]').first();
  await set(fc.locator('input[name=hotel]'), 'Excellence Punta Cana'); assert.match(await fc.locator('.pay').textContent(), /\$170/);
  await p.goto('http://localhost:8765/party-boat.html');
  assert.equal(await p.locator('form.bk[data-mode=pay]').first().locator('input[name=hotel_later]').count(), 1, 'Party Boat conserva "aún no sé mi hotel"');
  await b.close(); console.log('OK hotel antes del precio');
})().catch((e) => { console.error(e); process.exit(1); });
