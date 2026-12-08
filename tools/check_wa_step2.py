# Anti-regreso (7-dic, Clarity): en el paso 2 del formulario de pago debe existir el atajo "¿Dudas? Reserva por WhatsApp"
# con fecha, personas y hotel (app.js, clase bk-wa2) y su estilo en style.css; y todas las páginas deben cargar la misma versión de app.js.
import re, glob, sys
app = open('app.js', encoding='utf-8').read(); css = open('style.css', encoding='utf-8').read()
bad = []
if "w2.className = 'bk-wa2'" not in app or "ev('wa_step2')" not in app or 'T.wa_on' not in app: bad.append('app.js sin atajo bk-wa2 en paso 2')
if '.bk-wa2' not in css: bad.append('style.css sin .bk-wa2')
vers = {}
for f in glob.glob('**/*.html', recursive=True):
    for v in re.findall(r'app\.js\?v=([a-z0-9]+)', open(f, encoding='utf-8', errors='ignore').read()): vers.setdefault(v, []).append(f)
if len(vers) > 1: bad.append('versiones distintas de app.js: ' + ', '.join('%s (%d)' % (k, len(v)) for k, v in vers.items()))
if bad: print('\n'.join(bad)); sys.exit(1)
print('atajo WhatsApp paso 2 OK; app.js v=%s en %d páginas' % (list(vers)[0], len(list(vers.values())[0])))
