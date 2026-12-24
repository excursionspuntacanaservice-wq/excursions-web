// Anti-regreso 23-dic (simulación de 1.204 compras): 1) buggy y ATV a 320/360 px: el botón de la fecha tapaba el "−" de Personas;
// 2) Party Boat: 11:30 AM apagada y 2:30 PM marcada si el día no es lun/mié/vie; 3) snorkel con niños: 3:00 PM (solo adultos) apagada;
// 4) la hoja de reserva no se sale de la pantalla a 320 px.
// Uso: python3 -m http.server 8765 (en la raíz) y node tools/check_salidas_y_buggy_23dic.js
const { chromium } = require('playwright');
const fs = require('fs');
const NOW = '2026-12-28T14:00:00Z'; // lunes 28-dic, 10 AM RD: mañana = martes (sin 11:30), pasado mañana = miércoles (con 11:30)
const CLOCK = `{const D=Date,o=${Date.parse(NOW)}-D.now();window.Date=class extends D{constructor(...a){a.length?super(...a):super(D.now()+o)}static now(){return D.now()+o}}}`;

function buggy() {
  const f = document.querySelector('#bk-m'), m = f.querySelector('.sb'), d = f.querySelector('.dp-btn');
  m.scrollIntoView({ block: 'center' });
  const a = m.getBoundingClientRect(), z = d.getBoundingClientRect(), e = document.elementFromPoint(a.left + a.width / 2, a.top + a.height / 2);
  const over = Math.min(a.right, z.right) - Math.max(a.left, z.left) > 1 && Math.min(a.bottom, z.bottom) - Math.max(a.top, z.top) > 1;
  return !over && !!e && (e === m || m.contains(e));
}
function overflow() {
  const M = document.querySelector('#bk-m').closest('.modal-in');
  return M.scrollWidth - M.clientWidth;
}
function boat() {
  const f = document.querySelector('#bk-m'), q = f.querySelectorAll('.dp-qb');
  const g = () => Array.from(f.querySelectorAll('.pk-shift input')).map(x => (x.checked ? 'v' : '-') + (x.disabled ? 'x' : '')).join(' ');
  q[0].click(); const tue = g(); q[1].click();
  return [tue, g()];
}
async function snorkel() {
  const f = document.querySelector('#bk-m'), i = f.querySelectorAll('.pk-shift input'), sb = f.querySelector('[name=children]').parentNode.querySelectorAll('.sb');
  const wait = () => new Promise(z => setTimeout(z, 50));
  i[1].click(); sb[1].click(); await wait();
  const kids = i[0].checked && i[1].disabled;
  sb[0].click(); await wait();
  return kids && !i[1].disabled;
}

(async () => {
  const b = await chromium.launch(), errs = [];
  await Promise.all([320, 360, 390].map(async w => {
    const ctx = await b.newContext({ viewport: { width: w, height: 640 }, isMobile: true, hasTouch: true, locale: 'en-US' });
    await ctx.route(u => u.hostname !== 'localhost', r => r.abort());
    await ctx.addInitScript(CLOCK);
    const p = await ctx.newPage();
    const open = async u => {
      await p.goto('http://localhost:8765/' + u); await p.waitForTimeout(150);
      await p.evaluate(() => { const t = Array.from(document.querySelectorAll('[data-open="bk-modal"]')).find(e => e.offsetParent); if (t) t.click(); });
      await p.waitForTimeout(250);
    };
    for (const l of ['', 'es/', 'fr/', 'pt/', 'de/', 'it/', 'pl/']) {
      for (const t of ['buggy', 'atv']) {
        const u = l + t + '.html'; if (!fs.existsSync(u)) continue;
        await open(u); if (!(await p.evaluate(buggy))) errs.push(w + 'px ' + u + ': la fecha tapa el "−" de Personas');
      }
      if (w === 320) {
        const u = l + 'saona-island.html'; await open(u);
        const d = await p.evaluate(overflow); if (d > 1) errs.push(w + 'px ' + u + ': la hoja se sale ' + d + ' px');
      }
      if (w === 390) {
        const u = l + 'party-boat.html'; await open(u);
        const r = await p.evaluate(boat);
        if (r[0] !== '-x v') errs.push(u + ': el martes debería quedar solo 2:30 PM (' + r[0] + ')');
        if (r[1].includes('x')) errs.push(u + ': el miércoles debería dejar las dos salidas (' + r[1] + ')');
        const k = l + 'snorkeling-punta-cana.html'; await open(k);
        if (!(await p.evaluate(snorkel))) errs.push(k + ': con niños la salida de 3 PM no se apaga, o sin niños no vuelve');
      }
    }
    await ctx.close();
  }));
  await b.close();
  if (errs.length) { console.error(errs.join('\n')); process.exit(1); }
  console.log('OK buggy/ATV a 320–390 px, salidas de Party Boat y snorkel, hoja a 320 px');
})();
