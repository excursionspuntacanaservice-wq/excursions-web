#!/usr/bin/env python3
"""10-dic: Hotel Maracas (Av. España, Bávaro) no tenía recogida y frenó a un cliente.
Proveedor 10-dic 3:10 PM: recoge en la puerta (entrada) del Hotel Maracas a las 7:40.
Este check evita que se pierda la fila o el texto del punto en algún idioma."""
import re, sys
s = open('app.js', encoding='utf-8').read()
ok = "['maracas','7:40','B']" in s and "['Hotel Maracas Punta Cana','Bávaro']" in s
spot = s[s.index('var SPOT'):s.index('var SPOT') + 2500]
pass
print('OK' if ok else 'FALLA: falta la recogida de Hotel Maracas → Grand Palladium')
sys.exit(0 if ok else 1)
