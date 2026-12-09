"""Anti-regreso 9-dic (fuente de visitas): la redirección de idioma debe guardar el referer original
(epc_ref) antes de location.replace, y el contador de cfg.js debe reutilizar la fuente de la sesión (epc_src).
Sin esto, Google/Bing con navegador en otro idioma y quien cambia de página en <3 s cuentan como "directo"."""
import glob, sys
bad = []
for f in glob.glob('**/*.html', recursive=True):
    t = open(f, encoding='utf-8').read()
    if 'location.replace("/"' in t:
        bad.append(f + ' (redirección de idioma sin guardar epc_ref)')
cfg = open('cfg.js', encoding='utf-8').read()
for need in ("SS('epc_src')", "SS('epc_ref')", "clarity('set','fuente',s)"):
    if need not in cfg:
        bad.append('cfg.js sin ' + need)
if bad:
    print('FALLA check_fuente:', *bad[:20], sep='\n  ')
    sys.exit(1)
print('check_fuente OK')
