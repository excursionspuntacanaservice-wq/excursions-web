// Anti-regreso (Carlos 11-dic-2026, "hotel antes del precio"): en Saona/Catalina/Sto Dgo no se cobra $75 sin saber la zona.
// Uso: python3 -m http.server 8765 (en la raíz) y node tools/check_hotel_antes_precio.js
const { chromium } = require('playwright');
const assert = require('assert');
const fs = require('fs'), path = require('path');
// Ninguna página vuelve a decir "mínimo 4" para la zona $85 (Carlos 12-dic-2026).
(function noMin4(dir) { for (const n of fs.readdirSync(dir)) { const q = path.join(dir, n); if (n === '.git' || n === 'node_modules') continue;
  if (fs.statSync(q).isDirectory()) noMin4(q); else if (/\.(html|js)$/.test(n) && !/tools/.test(q)) { const t = fs.readFileSync(q, 'utf8');
    const m = t.match(/(m[ií]n(imum|imo|\.)? (de |di |of )?4(?![\d:])|mind\. 4|mindestens 4|minimum 4 osoby|(desde|from|ab|od) 4 (personas|people|Personen|osób)|Macao: (price|precio) (on|por) WhatsApp)/);
    assert.ok(!m, q + ': ' + (m && m[0])); } } })(path.join(__dirname, '..'));
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 844 } });
  await p.route(/^https?:\/\/(?!localhost)/, (r) => r.abort());
  const set = (h, v) => h.evaluate((el, v) => { el.value = v; el.dispatchEvent(new Event('input')); el.dispatchEvent(new Event('change')); }, v);
  await p.goto('http://localhost:8765/saona-island.html');
  const f = p.locator('form.bk[data-mode=pay]').first(), h = f.locator('input[name=hotel]'), pay = f.locator('.pay');
  assert.equal(await f.locator('input[name=hotel_later]').count(), 0, 'Saona sin "aún no sé mi hotel"');
  await set(h, 'Riu Republica'); assert.match(await pay.textContent(), /\$150/);
  // Carlos 12-dic-2026: Macao, Cap Cana y Uvero Alto = $85 / $42.50 desde 2 personas (ya no mínimo 4 ni WhatsApp para Macao).
  await set(h, 'Dreams Macao'); assert.match(await pay.textContent(), /\$170/);
  await set(h, 'Hard Rock Hotel'); assert.match(await pay.textContent(), /\$170/);
  await set(h, 'Royalton Splash'); assert.match(await pay.textContent(), /\$170/);
  await set(h, 'Sanctuary Cap Cana'); assert.match(await pay.textContent(), /\$170/);
  await set(h, 'Drink Honest'); assert.match(await pay.textContent(), /WhatsApp/);
  await p.goto('http://localhost:8765/party-boat.html');
  assert.equal(await p.locator('form.bk[data-mode=pay]').first().locator('input[name=hotel_later]').count(), 1, 'Party Boat conserva "aún no sé mi hotel"');
  await b.close(); console.log('OK hotel antes del precio');
})().catch((e) => { console.error(e); process.exit(1); });
