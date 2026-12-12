"""Anti-regreso: la Saona no sale el 25/12 ni el 1/1 (proveedor 12-dic-2026); el calendario debe bloquearlos."""
import re, sys
s = open('app.js', encoding='utf-8').read()
ok = all(x in s for x in ['function saonaOff(d)', '(sao && saonaOff(dt))', 'if (sao && saonaOff(new Date(', 'if (sao && saonaOff(d)) return;'])
ok = ok and re.search(r"getMonth\(\) === 11 && d\.getDate\(\) === 25", s) and re.search(r"getMonth\(\) === 0 && d\.getDate\(\) === 1", s)
print('OK saona festivos' if ok else 'FALTA bloqueo Saona 25/12 y 1/1'); sys.exit(0 if ok else 1)
