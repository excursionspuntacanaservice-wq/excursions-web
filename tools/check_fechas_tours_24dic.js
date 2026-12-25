// Anti-regreso 24-dic-2026: las páginas de fechas no pueden decir "sale" un día que el calendario bloquea (noSale de app.js), ni al revés.
// Uso: node tools/check_fechas_tours_24dic.js
const fs = require('fs'), path = require('path'), R = path.join(__dirname, '..'), app = fs.readFileSync(path.join(R, 'app.js'), 'utf8');
const fn = n => { const m = app.match(new RegExp('^  function ' + n + '\\(.*$', 'm')); if (!m) throw new Error('falta ' + n + ' en app.js'); return m[0]; };
const noSale = new Function(['isSaona', 'saonaOff', 'noSale'].map(fn).join('\n') + '; return noSale;')();
const F = {
  'saona-island': ['saona-island-dates', 'es/isla-saona-fechas'], 'catalina-island': ['catalina-island-dates', 'es/isla-catalina-fechas'],
  'santo-domingo': ['santo-domingo-tour-dates', 'es/tour-santo-domingo-fechas'], 'party-boat': ['party-boat-dates', 'es/party-boat-fechas'],
  'snorkeling-punta-cana': ['snorkeling-punta-cana-dates', 'es/snorkel-punta-cana-fechas'], 'horseback-riding': ['horseback-riding-punta-cana-dates', 'es/paseo-a-caballo-punta-cana-fechas'],
  buggy: ['buggy-atv-punta-cana-dates', 'es/buggy-atv-punta-cana-fechas'], samana: ['samana-tour-dates', 'es/tour-samana-fechas']
};
const err = [];
let n = 0;
for (const [slug, files] of Object.entries(F)) for (const f of files) {
  const h = fs.readFileSync(path.join(R, f + '.html'), 'utf8');
  const rows = [...h.matchAll(/<tr data-d="(\d+)-(\d+)-(\d+)" data-s="(\d)">(.*?)<\/tr>/g)];
  if (rows.length < 28) err.push(`${f}: solo ${rows.length} fechas`);
  for (const [, y, m, d, s, x] of rows) {
    const dt = new Date(+y, m - 1, +d), iso = `${y}-${m}-${d}`, off = noSale(slug, dt) || (slug === 'samana' && dt.getDay() === 0);
    n++;
    if (off !== (s === '0')) err.push(`${f} ${iso}: la página y el calendario no dicen lo mismo`);
    const w = dt.toLocaleDateString(f.startsWith('es/') ? 'es-ES' : 'en-US', { weekday: 'long' });
    if (!x.includes(w)) err.push(`${f} ${iso}: día de la semana mal (${w})`);
    if (s === '1' && slug !== 'samana' && !x.includes(`${slug}.html?date=${iso}#bk-side`)) err.push(`${f} ${iso}: sin enlace a reservar`);
    if (slug === 'party-boat' && iso === '2027-01-01') { if (/\d:\d\d/.test(x.replace(/<[^>]+>/g, ''))) err.push(`${f}: el 1-ene no puede llevar hora`); }
    else if (slug === 'party-boat' && s === '1' && x.includes('11:30') !== [1, 3, 5].includes(dt.getDay())) err.push(`${f} ${iso}: barco de las 11:30 mal`);
  }
}
console.log(err.length ? err.slice(0, 20).join('\n') : `OK: ${n} fechas iguales al calendario`);
process.exit(err.length ? 1 : 0);
