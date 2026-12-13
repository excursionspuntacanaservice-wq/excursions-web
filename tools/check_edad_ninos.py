"""Anti-regreso (12-dic, familia Sunscape Coco): el mensaje prellenado a Sofía/WhatsApp lleva la edad de los niños
del formulario ("1 niño de 5–8 años"); sin eso Sofía pregunta la edad y el visitante de la web se va."""
import re, sys
a = open('app.js', encoding='utf8').read(); s = open('sofia.js', encoding='utf8').read()
ok = 'function KR(' in a and 'window.epcKR = KR' in a and a.count('+ KR(') >= 4
ok = ok and "t.c.replace('{c}', c) + (kr || '')" in s and 'kr: (window.epcKR' in s
print('OK edad niños en mensaje prellenado' if ok else 'FALLA: falta la edad de los niños en el mensaje prellenado')
sys.exit(0 if ok else 1)
