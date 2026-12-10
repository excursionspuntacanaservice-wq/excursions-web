# Anti-regreso (10-dic, Clarity 3-9 dic: 19 paso 2 -> 1 pago web; enlace bk-wa2 con 0 toques; WhatsApp 7 -> 3 pagos):
# en el paso 2 el boton WhatsApp (bk-wa3) va al lado de "Pagar" dentro de .pay-row, fijo abajo en el movil.
# Todo lo que antes se insertaba junto al boton pagar se inserta junto a la fila (payAnc), si no se rompe la barra.
import re, sys
app = open('app.js', encoding='utf-8').read(); css = open('style.css', encoding='utf-8').read()
bad = []
for need in ["wb.className = 'bk-wa3'", "ev('wa_step2b')", "prow.className = 'pay-row'", "fm._wb.hidden = step === 1", 'function payAnc(']:
    if need not in app: bad.append('app.js sin: ' + need)
for need in ['.pay-row{', '.bk-wa3{', '.modal form.bk.st2 .pay-row']:
    if need not in css: bad.append('style.css sin: ' + need)
# nadie debe meter elementos dentro de la fila usando el boton pagar como ancla directa
for m in re.finditer(r"(pay|payB|btn)\.parentNode\.insertBefore\((\w+), (pay|payB|btn)\)", app):
    if m.group(2) not in ('nxt', 'asP', 'prow', 'qd'): bad.append('insercion junto a pagar sin payAnc: ' + m.group(0))
if bad: print('\n'.join(bad)); sys.exit(1)
print('boton WhatsApp junto a Pagar en paso 2 OK')
