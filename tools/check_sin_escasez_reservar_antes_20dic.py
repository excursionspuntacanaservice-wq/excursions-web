# Anti-regreso 20-dic: ninguna página dice que los buses "se llenan" ni empuja a reservar 2-3 días antes
# (escasez prohibida por Carlos y frena al 62 % que compra para 0-3 días). Portada y Saona dicen hasta cuándo se reserva.
import glob, re, sys
PAT = re.compile(r"hotel route and fill up|fill up on weekends|se llenan los fines de semana|se remplissent le week-end|an Wochenenden und Feiertagen voll|si riempiono nei fine settimana|lotam nos fins de semana|szybko się zapełniają|two or three days ahead keeps your date|dos o tres días de anticipación asegura", re.I)
bad = [f for f in glob.glob('**/*.html', recursive=True) if PAT.search(open(f, encoding='utf-8', errors='ignore').read())]
if bad:
    print('FALLA: escasez "se llenan / reserva antes":', bad); sys.exit(1)
must = {'saona-island.html': 'until 4:00 AM Punta Cana time on the day of the tour', 'index.html': 'until 10:00 PM Punta Cana time', 'es/saona-island.html': 'hasta las 4:00 AM (hora de Punta Cana) del mismo día', 'es/index.html': 'hasta las 10:00 PM (hora de Punta Cana'}
for f, s in must.items():
    if open(f, encoding='utf-8').read().count(s) < 2:
        print('FALLA: falta respuesta de hasta cuándo reservar en', f); sys.exit(1)
print('OK: sin escasez de buses; portada y Saona dicen hasta cuándo se reserva')
