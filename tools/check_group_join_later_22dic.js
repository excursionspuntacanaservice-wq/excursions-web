// Carlos 22-dic: la página del grupo de Sarah no puede decir que se pueden sumar "hasta el último día".
// El plazo real es el 23-dic (lo fijó Sarah para organizar las recogidas); después no está garantizado.
const fs = require('fs');
const html = fs.readFileSync(require('path').join(__dirname, '..', 'group-party-boat-feb.html'), 'utf8');
const fail = (m) => { console.error('FAIL:', m); process.exit(1); };
if (/until the day before/i.test(html)) fail('dice "until the day before"');
if (!/Can more people join later\?<\/summary><p>Please book by Wednesday, Dec 23, 2026/.test(html)) fail('falta el plazo del 23-dic en "Can more people join later?"');
if (!/not guaranteed/i.test(html)) fail('falta "not guaranteed"');
console.log('ok: join later con plazo 23-dic');
