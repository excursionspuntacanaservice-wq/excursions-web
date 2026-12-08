# Anti-regreso (8-dic, día con 0 ventas): quien llegó al paso 2 y se fue debe ver "Retoma tu reserva" al volver.
# app.js guarda tour+fecha+personas en localStorage (epc_resume) al pasar al paso 2 y lo restaura (?resume=1 o botón).
import sys
app = open('app.js', encoding='utf-8').read(); css = open('style.css', encoding='utf-8').read()
need = ["var RSK = 'epc_resume'", 'saveRs(fm, { d: dIn.value', 'fm._resume = function', "form._dp = dp", "ev('rs_shown')", "ev('rs_click')", "ev('rs_restored')", "qs.get('resume') === '1'", "paid > o.t"]
bad = [n for n in need if n not in app]
if '.rsm{' not in css: bad.append('style.css sin .rsm')
if bad: print('Falta en "Retoma tu reserva":', bad); sys.exit(1)
print('Retoma tu reserva OK')
