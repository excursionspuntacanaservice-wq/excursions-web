// Anti-regreso (4-dic): paso 2 con correo mal escrito y hotel vacío → pista bajo cada campo, aviso encima del botón pagar, sin llamar a Make; con datos buenos → 1 llamada. Uso: node tools/check_step2_hints.js . party-boat.html
const { chromium, devices } = require('playwright');
const http = require('http'), fs = require('fs'), path = require('path');
const root = process.argv[2], page_ = process.argv[3] || 'party-boat.html';
const srv = http.createServer((q, r) => {
  let f = path.join(root, decodeURIComponent(q.url.split('?')[0]));
  if (f.endsWith('/')) f += 'index.html';
  fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); r.end(); return; }
    const ext = path.extname(f); r.writeHead(200, { 'Content-Type': { '.html': 'text/html', '.js': 'application/javascript', '.css': 'text/css', '.svg': 'image/svg+xml', '.webp': 'image/webp' }[ext] || 'application/octet-stream' }); r.end(d); });
}).listen(8765);
(async () => {
  const b = await chromium.launch();
  let fails = 0;
  for (const dev of ['desktop', 'iPhone 13']) {
    const ctx = await b.newContext(dev === 'desktop' ? { viewport: { width: 1400, height: 800 }, locale: 'en-US' } : { ...devices[dev], locale: 'en-US' });
    const p = await ctx.newPage();
    let hooks = 0;
    await p.route(/hook\.us2\.make\.com|clarity|google|facebook|onrender/, rt => { if (/make\.com/.test(rt.request().url())) hooks++; rt.abort(); });
    await p.goto('http://localhost:8765/' + page_, { waitUntil: 'domcontentloaded' });
    await p.waitForTimeout(800);
    const fid = dev === 'desktop' ? '#bk-side' : '#bk-m';
    if (dev !== 'desktop') { await p.evaluate(() => { const o = document.querySelector('[data-open="bk-modal"],.hero-cta'); o && o.click(); }); await p.waitForTimeout(500); }
    const res = await p.evaluate(async (fid) => {
      const f = document.querySelector(fid); if (!f) return { err: 'no form ' + fid };
      const d = new Date(Date.now() + 5 * 864e5).toISOString().slice(0, 10);
      f.querySelector('[name=date]').value = d;
      f.querySelector('.bk-next').click();
      await new Promise(r => setTimeout(r, 400));
      const em = f.querySelector('[name=email]'); em.value = 'john@gmail'; // inválido
      const h = f.querySelector('[name=hotel]'); h.value = '';
      f.querySelector('.pay').click();
      await new Promise(r => setTimeout(r, 400));
      const msg = f.querySelector('.msg:not(.fld-msg)'), pay = f.querySelector('.pay');
      const hints = [...f.querySelectorAll('.fld-msg')].filter(x => !x.hidden).map(x => x.textContent);
      const ae = document.activeElement, mr = ae.getBoundingClientRect();
      return { st2: f.classList.contains('st2'), msgHidden: msg.hidden, msgText: msg.textContent, msgBeforePay: msg.nextElementSibling === pay || (msg.nextElementSibling && msg.nextElementSibling.classList.contains('pay-row') && msg.nextElementSibling.contains(pay)), hints,
        fieldInView: mr.top >= 0 && mr.bottom <= innerHeight, active: document.activeElement && document.activeElement.name };
    }, fid);
    // corregir: escribir correo válido y hotel → pistas se ocultan
    const after = await p.evaluate(async (fid) => {
      const f = document.querySelector(fid);
      const em = f.querySelector('[name=email]'); em.value = 'john@example.com'; em.dispatchEvent(new Event('input', { bubbles: true }));
      const h = f.querySelector('[name=hotel]'); h.value = 'Riu Palace Bavaro'; h.dispatchEvent(new Event('input', { bubbles: true }));
      return { hints: [...f.querySelectorAll('.fld-msg')].filter(x => !x.hidden).length, msgHidden: f.querySelector('.msg:not(.fld-msg)').hidden };
    }, fid);
    const hooksBefore = hooks;
    await p.evaluate((fid) => document.querySelector(fid).querySelector('.pay').click(), fid);
    await p.waitForTimeout(800);
    console.log(dev, JSON.stringify(res), JSON.stringify(after), 'hooksBefore', hooksBefore, 'hooksAfterValid', hooks);
    const ok = res.st2 && !res.msgHidden && res.msgBeforePay && res.hints.length === 2 && res.fieldInView && after.hints === 0 && after.msgHidden && hooksBefore === 0 && hooks === 1;
    if (!ok) fails++;
    await ctx.close();
  }
  await b.close(); srv.close();
  console.log(fails ? 'FAIL' : 'PASS'); process.exit(fails ? 1 : 0);
})();
