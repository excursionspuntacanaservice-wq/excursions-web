#!/usr/bin/env python3
"""28-dic (Clarity 3 d: clics muertos en saona-from-la-romana-cruise-port, 3 de 18 sesiones + 2 de 7 de ChatGPT):
la gente toca la fila de su barco en la tabla de escalas y no pasa nada.
Añade data-cd="AAAA-MM-DD" a cada fila de la tabla y una línea "toca tu barco". app.js hace la fila tocable
(WhatsApp con barco y fecha ya escritos) y oculta las escalas que ya pasaron. Idempotente."""
import os, re, sys
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
PAGES = {
    'saona-from-la-romana-cruise-port.html': ('en', 'Tap your ship to check it with us on WhatsApp (ship and date already filled in).'),
    'es/isla-saona-desde-puerto-cruceros-la-romana.html': ('es', 'Toca tu barco para consultarlo por WhatsApp (barco y fecha ya escritos).'),
    'de/saona-ab-kreuzfahrthafen-la-romana.html': ('de', 'Tippe auf dein Schiff, um es per WhatsApp zu prüfen (Schiff und Datum schon eingetragen).'),
}
MES = {
    'en': {m: i + 1 for i, m in enumerate('jan feb mar apr may jun jul aug sep oct nov dec'.split())},
    'es': {m: i + 1 for i, m in enumerate('ene feb mar abr may jun jul ago sep oct nov dic'.split())},
    'de': {m: i + 1 for i, m in enumerate('jan feb mär apr mai jun jul aug sep okt nov dez'.split())},
}
def fecha(lang, txt):
    t = txt.lower().replace('.', ' ').replace(',', ' ')
    w = t.split()
    if lang == 'en':  # Tue Dec 1 2026
        mo, d, y = w[1][:3], w[2], w[3]
    else:            # mar 1 dic 2026 / Di 1 Dez 2026
        d, mo, y = w[1], w[2][:3], w[3]
    return '%s-%02d-%02d' % (y, MES[lang][mo], int(d))
fail = []
for rel, (lang, hint) in PAGES.items():
    p = os.path.join(ROOT, rel); h = open(p, encoding='utf-8').read()
    def rep(m):
        cls, td = m.group(1) or '', m.group(2)
        return '<tr%s data-cd="%s"><td>%s</td>' % (cls, fecha(lang, td), td)
    h2 = re.sub(r'<tr( class="sh")?><td>([^<]+)</td>', rep, h)
    if 'class="cr-hint"' not in h2:
        h2 = h2.replace('<div class="tbl"><table>', '<p class="cr-hint">%s</p><div class="tbl cr-tbl"><table>' % hint, 1)
    n = h2.count(' data-cd="')
    if n < 50 or 'cr-tbl' not in h2:
        fail.append('%s: %d filas' % (rel, n))
    open(p, 'w', encoding='utf-8').write(h2)
    print(rel, n)
sys.exit(1 if fail else 0)
