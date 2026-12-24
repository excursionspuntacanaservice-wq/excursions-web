// Anti-regreso 24-dic-2026: la hora de buggy/ATV que calcula app.js (y que va al ticket) es la de la tabla vigente.
// Uso: node tools/check_recogidas_buggy_24dic.js
const fs = require('fs'), src = fs.readFileSync(require('path').join(__dirname, '..', 'app.js'), 'utf8');
const i = src.search(/\n  var PK ?= ?\{/), code = src.slice(i, src.indexOf('  // ---------- calendar'));
const pick = new Function('var lg = l => l || "en", document = { documentElement: { lang: "en" } };' + code + '; return pickupTime;')();
const T = [
  ['Dreams Royal Beach', '7:30 AM', '10:30 AM', '1:30 PM'], ['Grand Palladium Bávaro Suites', '8:00 AM', '11:00 AM', '2:00 PM'],
  ['Grand Palladium', '7:50 AM', '10:50 AM', '1:50 PM'], ['Barceló Bávaro Palace', '8:20 AM', '11:20 AM', '2:20 PM'],
  ['Dreams Macao', '9:00 AM', '12:00 PM', '3:00 PM'], ['Hyatt Ziva Cap Cana', '7:35 AM', '10:35 AM', '1:35 PM'],
  ['Dreams Flora', '7:20 AM', '10:20 AM', '1:20 PM'], ['Bahia Principe Grand Aquamarine', '8:15 AM', '11:15 AM', '2:15 PM'],
  ['Radisson Blu Punta Cana', '', '', ''], ['Margaritaville Island Reserve Cap Cana', '', '', ''], ['Iberostar Hacienda Dominicus', '', '', ''], ['Bahia Principe La Romana', '', '', '']
];
const err = [];
for (const [h, ...want] of T) for (const slug of ['buggy', 'atv']) want.forEach((w, s) => { const g = pick(slug, h, s); if (g !== w) err.push(`${slug} ${h} turno ${s + 1}: ${g || '(vacío)'} en vez de ${w || '(vacío)'}`); });
console.log(err.length ? err.join('\n') : 'OK: recogidas de buggy y ATV al día');
process.exit(err.length ? 1 : 0);
