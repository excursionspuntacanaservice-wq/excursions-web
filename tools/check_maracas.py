#!/usr/bin/env python3
"""10-dic: Hotel Maracas (Av. España, Bávaro) no tenía recogida y frenó a un cliente.
Recogida Saona/Catalina/Sto Dgo = meeting point del Grand Palladium a las 7:40 (1,2 km a pie, Google Maps).
Este check evita que se pierda la fila o el texto del punto en algún idioma."""
import re, sys
s = open('app.js', encoding='utf-8').read()
ok = "['maracas','7:40','G']" in s and "['Hotel Maracas Punta Cana','Bávaro']" in s
spot = s[s.index('var SPOT'):s.index('var SPOT') + 2500]
ok = ok and spot.count("G: '") + spot.count('G: "') >= 7
print('OK' if ok else 'FALLA: falta la recogida de Hotel Maracas → Grand Palladium')
sys.exit(0 if ok else 1)
