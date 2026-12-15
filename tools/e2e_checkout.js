// Prueba diaria de punta a punta (4-dic, Carlos: "no quiero más errores"):
// web en vivo → paso 1 (fecha) → paso 2 (correo + hotel) → botón pagar → tiene que abrir checkout.stripe.com.
// NO paga: solo comprueba que Stripe abre. Deja una fila "PRUEBA AUTOMATICA" en el Sheet (ignorar).
// Si falla en PC o Cancún, avisa a Carlos por WhatsApp (Make 7312321, plantilla alerta_operador). URL y clave del aviso: secretos ALERT_HOOK y ALERT_KEY.
// Uso: node tools/e2e_checkout.js   (ALERT=0 para no avisar)
const { chromium, devices } = require('playwright');
const ALERT_HOOK = process.env.ALERT_HOOK || ''; // secreto de GitHub (Settings → Secrets → Actions)
const SITES = [
  { name: 'Punta Cana', url: 'https://excursionspuntacana.net/saona-island.html?interno=1&e2e=1' },
  { name: 'Cancún', url: 'https://excursionscancun.net/?interno=1&e2e=1' },
];

async function one(browser, site, mobile) {
  const ctx = await browser.newContext(mobile ? { ...devices['iPhone 13'], locale: 'en-US' } : { viewport: { width: 1400, height: 900 }, locale: 'en-US' });
  const p = await ctx.newPage();
  try {
    const resp = await p.goto(site.url, { waitUntil: 'domcontentloaded', timeout: 45000 });
    if (!resp || resp.status() !== 200) return 'la página respondió ' + (resp ? resp.status() : 'nada');
    await p.waitForTimeout(1500);
    const fid = mobile ? '#bk-m' : '#bk-side';
    const ok = await p.evaluate(async (fid) => {
      const f = document.querySelector(fid) || document.querySelector('form.bk[data-mode="pay"]');
      if (!f) return 'sin formulario de reserva';
      const d = new Date(Date.now() + 10 * 864e5).toISOString().slice(0, 10);
      const di = f.querySelector('[name=date]'); if (!di) return 'sin campo fecha';
      di.value = d;
      const nx = f.querySelector('.bk-next'); if (nx && !nx.hidden) nx.click();
      await new Promise(r => setTimeout(r, 500));
      const em = f.querySelector('[name=email]'), h = f.querySelector('[name=hotel]');
      if (!em || !h) return 'sin correo u hotel en el paso 2';
      em.value = 'info@excursionspuntacana.net'; em.dispatchEvent(new Event('input', { bubbles: true }));
      h.value = 'PRUEBA AUTOMATICA'; h.dispatchEvent(new Event('input', { bubbles: true }));
      f.querySelector('.pay').click();
      // Carlos 15-dic: "PRUEBA AUTOMATICA" no esta en la ruta de recogida, asi que la web pregunta la zona.
      // Elegimos Punta Cana/Bavaro y volvemos a pulsar: el pago tiene que abrir Stripe igual que para un cliente real.
      await new Promise(r => setTimeout(r, 400));
      const z = f.querySelector('.bk-zone-pick .bk-z[data-z="75"]');
      if (z) { z.click(); await new Promise(r => setTimeout(r, 300)); f.querySelector('.pay').click(); }
      return 'ok';
    }, fid);
    if (ok !== 'ok') return ok;
    try {
      await p.waitForURL(/checkout\.stripe\.com/, { timeout: 40000 });
      return 'ok';
    } catch (e) {
      const msg = await p.evaluate(() => [...document.querySelectorAll('form.bk .msg')].filter(x => !x.hidden).map(x => x.textContent).join(' | ')).catch(() => '');
      return 'no abrió Stripe en 40 s' + (msg ? ' (aviso: ' + msg.slice(0, 160) + ')' : '');
    }
  } catch (e) {
    return 'error: ' + String(e.message || e).slice(0, 160);
  } finally { await ctx.close(); }
}

(async () => {
  const browser = await chromium.launch();
  const fails = [];
  for (const s of SITES) {
    // escritorio; si falla, se reintenta una vez en móvil antes de avisar (evita falsas alarmas)
    let r = await one(browser, s, false);
    if (r !== 'ok') { const r2 = await one(browser, s, true); if (r2 === 'ok') r = 'ok'; else r = r + ' / móvil: ' + r2; }
    console.log(s.name + ': ' + r);
    if (r !== 'ok') fails.push(s.name + ': ' + r);
  }
  await browser.close();
  if (fails.length) {
    if (ALERT_HOOK && process.env.ALERT !== '0') {
      await fetch(ALERT_HOOK, { method: 'POST', headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ k: process.env.ALERT_KEY || '', que: 'PAGO WEB NO ABRE STRIPE', detalle: fails.join(' · ') + '. Revisar Make 6697046 (PC) / 7220314 (Cancún) en us2.make.com y su Historial de versiones.' }) }).catch(() => {});
    }
    process.exit(1);
  }
})();
