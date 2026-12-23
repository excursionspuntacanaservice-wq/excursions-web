// Carlos 22-dic: al llegar a cero la cuenta regresiva del grupo de Sarah nadie que quiera pagar debe quedar fuera.
// El pago sigue abierto (Make 7374200 no tiene corte por fecha) y el texto lo dice tal cual.
const fs = require('fs'), path = require('path');
const r = (f) => fs.readFileSync(path.join(__dirname, '..', f), 'utf8');
const fail = (m) => { console.error('FAIL:', m); process.exit(1); };
const pb = r('group-pb.js'), org = r('group-org.js');
if (/deadline has passed\. Message us on WhatsApp/.test(pb)) fail('group-pb.js manda a WhatsApp al llegar a cero');
if (!/late bookings are still open/.test(pb)) fail('group-pb.js no dice que se puede seguir reservando');
if (!/late bookings are still open/.test(org)) fail('group-org.js no dice que se puede seguir reservando');
if (/if \(ms <= 0\)[^}]*f\.hidden/.test(pb)) fail('el formulario se oculta al llegar a cero');
if (!r('group-party-boat-feb.html').includes('group-pb.js?v=gp4')) fail('falta subir versión de group-pb.js');
if (!r('group-organizers-feb.html').includes('group-org.js?v=go4')) fail('falta subir versión de group-org.js');
console.log('ok: al llegar a cero el grupo sigue abierto');
