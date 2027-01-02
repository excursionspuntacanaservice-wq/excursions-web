// Vigía cada 15 min (4-dic, Carlos: "no quiero más errores"): comprueba en la API de Make que los escenarios
// que cobran y confirman pagos están ACTIVOS. Si uno está apagado: intenta reactivarlo y avisa a Carlos por WhatsApp
// (Make 7312321, plantilla alerta_operador). Leer la API de Make no gasta operaciones.
// Secretos de GitHub: MAKE_TOKEN (token de Make, permisos scenarios:read y scenarios:write), ALERT_HOOK, ALERT_KEY.
const API = 'https://us2.make.com/api/v2';
const WATCH = [
  // 22-dic: los que cobran HOY (app.js HOOK y sofia-bot config.js); los viejos siguen activos para volver atrás.
  [7686949, 'PC · web → pago Stripe v15 (en vivo)'],
  [7684352, 'PC · web → pago Stripe v14 (respaldo)'],
  [7637758, 'PC · web → pago Stripe v13 (respaldo)'],
  [7608600, 'PC · web → pago Stripe v12 (respaldo)'],
  [7603112, 'PC · web → pago Stripe v11 (respaldo)'],
  [7576430, 'PC · web → pago Stripe v8 (cachés y vuelta atrás)'],
  [7556085, 'PC · web → pago Stripe v7 (cachés y vuelta atrás)'],
  [7586742, 'PC · Sofía guarda reserva v6 (en vivo)'],
  [7556340, 'PC · Sofía guarda reserva v4 (respaldo)'],
  [6697046, 'PC · web → pago Stripe'],
  [5147014, 'PC · Sofía guarda reserva'],
  [6564286, 'PC · pago confirmado → ticket'],
  [7630343, 'Cancún · web → pago Stripe v2 (en vivo)'],
  [7220314, 'Cancún · web → pago Stripe (respaldo)'],
  [7220470, 'Cancún · pago confirmado → ticket'],
];
const T = process.env.MAKE_TOKEN || '';
const H = { Authorization: 'Token ' + T, 'Content-Type': 'application/json' };

async function get(id) {
  const r = await fetch(`${API}/scenarios/${id}`, { headers: H });
  if (!r.ok) throw new Error('API ' + r.status);
  return (await r.json()).scenario;
}

(async () => {
  if (!T) { console.log('Sin MAKE_TOKEN: vigía en espera.'); return; }
  const problems = [];
  for (const [id, name] of WATCH) {
    let s;
    try { s = await get(id); } catch (e) { problems.push(`${name} (${id}): no se pudo leer (${e.message})`); continue; }
    if (s.isActive && !s.isPaused && !s.isinvalid) { console.log(`OK ${id} ${name}`); continue; }
    let fixed = false;
    try {
      const r = await fetch(`${API}/scenarios/${id}/start`, { method: 'POST', headers: H });
      await new Promise(r => setTimeout(r, 4000));
      const s2 = await get(id); fixed = r.ok && s2.isActive && !s2.isinvalid;
    } catch (e) { /* sigue apagado */ }
    const line = `${name} (${id}) estaba APAGADO${s.isinvalid ? ' y con error' : ''}: ${fixed ? 'reactivado solo' : 'NO se pudo reactivar, entrar ya a us2.make.com/2219497/scenarios/' + id + '/edit → Historial de versiones'}`;
    console.log(line); problems.push(line);
  }
  if (!problems.length) return;
  if (process.env.ALERT_HOOK) {
    await fetch(process.env.ALERT_HOOK, { method: 'POST', headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ k: process.env.ALERT_KEY || '', que: 'VIGIA MAKE: ESCENARIO DE PAGO APAGADO', detalle: problems.join(' · ') }) }).catch(() => {});
  }
  process.exit(1);
})();
