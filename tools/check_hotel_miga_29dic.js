// 29-dic: el hotel que la página pasa a la reserva es un nombre de hotel limpio: sin preposición (Ab, Depuis, Z, Da, Saindo de), nunca un país,
// y Secrets / Hyatt Cap Cana con su zona (si no, el formulario daba el precio de Bávaro). Lee la función real de app.js y la miga de cada página.
const fs = require('fs'), path = require('path'), R = path.resolve(__dirname, '..');
const app = fs.readFileSync(R + '/app.js', 'utf8'), m = app.match(/function hotelMiga\(p, t\) \{[\s\S]*?\n  \}/);
if (!m || !/hotelMiga\(p, cr\[cr\.length - 1\]/.test(app)) { console.log('app.js no usa hotelMiga'); process.exit(1); }
const f = new Function(m[0] + 'return hotelMiga;')(), bad = [], visto = {}; let n = 0;
for (const d of ['', 'es', 'fr', 'pt', 'de', 'it', 'pl']) for (const x of fs.readdirSync(path.join(R, d))) {
  const p = '/' + (d ? d + '/' : '') + x;
  if (!/\.html$/.test(x) || !/(tours-from-|excursiones-desde-|-from-|-desde-)/.test(p) || /(hotel|airbnb|cruise|crucero)/i.test(p)) continue;
  const nav = (fs.readFileSync(path.join(R, d, x), 'utf8').match(/<nav class="art-crumb"[\s\S]*?<\/nav>/) || [''])[0];
  const sp = [...nav.matchAll(/<span(?![^>]*aria-hidden)[^>]*>([^<]*)<\/span>/g)]; if (!sp.length) continue;
  const h = f(p, sp[sp.length - 1][1].trim()); n++; visto[p] = h;
  if (/^(from|desde|depuis|ab|da|z|saindo)\s/i.test(h)) bad.push(p + ': ' + h);
  if (/^(argentina|chile|colombia|ecuador|españa|méxico|paraguay|perú|uruguay)$/i.test(h) || /excursiones|day trips|catamar/i.test(h)) bad.push(p + ': no es un hotel: ' + h);
}
for (const [p, h] of [['/de/saona-island-from-hard-rock.html', 'Hard Rock'], ['/fr/saona-island-from-dreams-onyx.html', 'Dreams Onyx'], ['/pl/saona-island-from-barcelo.html', 'Barceló'], ['/saona-island-from-secrets-cap-cana.html', 'Secrets Cap Cana'], ['/es/isla-saona-desde-argentina.html', '']])
  if (visto[p] !== h) bad.push(p + ' = ' + visto[p] + ', debía ser ' + (h || 'vacío'));
if (bad.length || n < 900) { console.log(n + ' páginas\n' + bad.slice(0, 30).join('\n')); process.exit(1); }
console.log('OK hotel limpio en la reserva: ' + n + ' páginas');
