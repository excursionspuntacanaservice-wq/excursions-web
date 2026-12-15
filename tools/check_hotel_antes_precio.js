// Anti-regreso (Carlos 11-dic-2026, "hotel antes del precio"): en Saona/Catalina/Sto Dgo no se cobra $75 sin saber la zona.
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
  await set(h, 'Dreams Macao'); assert.match(await pay.textContent(), /\$170/);
  await set(h, 'Hard Rock Hotel'); assert.match(await pay.textContent(), /\$170/);
  await set(h, 'Excellence Punta Cana'); assert.match(await pay.textContent(), /\$170/);
  await set(h, 'Royalton Splash Punta Cana'); assert.match(await pay.textContent(), /\$170/);
  await set(h, 'Hyatt Ziva Cap Cana'); assert.match(await pay.textContent(), /4.*WhatsApp/);
  await f.locator('[name=adults]').evaluate((el) => { el.value = 1; el.dispatchEvent(new Event('input')); el.dispatchEvent(new Event('change')); });
  await set(h, 'Excellence Punta Cana'); assert.match(await pay.textContent(), /2.*WhatsApp/);
  await f.locator('[name=adults]').evaluate((el) => { el.value = 2; el.dispatchEvent(new Event('input')); el.dispatchEvent(new Event('change')); });
  // Carlos 15-dic: hotel fuera de la ruta -> ya NO se bloquea el pago: se pregunta la zona y se paga aqui.
  // (el 15-dic la prueba diaria del pago fallo porque el boton mandaba a WhatsApp y Stripe nunca abria)
  await set(h, 'Drink Honest');
  assert.match(await pay.textContent(), /zona|area/i, 'hotel desconocido: el boton pide la zona');
  assert.equal(await f.locator('.bk-zone-pick .bk-z').count(), 3, 'tres zonas: Punta Cana, Uvero Alto, Cap Cana');
  const zona = (z) => f.locator('.bk-z[data-z="' + z + '"]').evaluate((el) => el.click());
  await zona('75'); assert.match(await pay.textContent(), /\$150/, 'zona Punta Cana: $150 por 2 adultos');
  await zona('85'); assert.match(await pay.textContent(), /\$170/, 'zona Uvero Alto: $170 por 2 adultos');
  await zona('85cap'); assert.match(await pay.textContent(), /4.*WhatsApp/, 'Cap Cana con 2 personas: sigue el minimo de 4');
  await p.goto('http://localhost:8765/party-boat.html');
  assert.equal(await p.locator('form.bk[data-mode=pay]').first().locator('input[name=hotel_later]').count(), 1, 'Party Boat conserva "aún no sé mi hotel"');
  await b.close(); console.log('OK hotel antes del precio');
})().catch((e) => { console.error(e); process.exit(1); });
