#!/usr/bin/env python3
"""21-dic: lo que ChatGPT decía mal de nosotros (pruebas sin sesión 20-dic 11:55 PM RD) y su arreglo.

1) Iberostar: "the advertised 10 PM booking cutoff has passed". Las páginas tours-from-* / excursiones-desde-*
   decían "Book here or on WhatsApp until 10:00 PM ... for Saona Island". Regla Carlos 10-dic: Saona se reserva
   en línea hasta las 4:00 AM del mismo día (app.js SAONA_H=4 ya lo cumple por tour). El párrafo .tmrw habla de
   Saona: va con 4:00 AM. Los demás tours siguen con 10 PM en su propio texto.
2) Hard Rock: cotizaba "$75" cuando desde Macao (Hard Rock, Dreams Macao) son $85. La tabla por zona de
   saona-island (7 idiomas) daba la hora de Macao sin el precio al lado; EN/ES: "Other areas" y los Offer
   del schema nombraban solo Cap Cana y Uvero Alto.
3) Airbnb: "Don't pay until they confirm". El FAQ decía "we confirm the exact spot and time before you pay".
   Ahora: mandas el nombre del complejo o un pin y te decimos el punto y la hora en minutos.
4) Delfines: 246 impresiones en posición 6,2 y 0 clics (GSC 28 d): título con la búsqueda real + precio + recogida.

Uso: python3 tools/chatgpt_dice_mal_21dic.py [--lang en|es|all]   aplica (idempotente)
     python3 tools/chatgpt_dice_mal_21dic.py --check               anti-regreso (CI)
"""
import glob, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = lambda p: os.path.join(ROOT, p)
rd = lambda f: open(f, encoding='utf-8').read()
def wr(f, t): open(f, 'w', encoding='utf-8').write(t)

TM = {
 'en': ('tours-from-*.html', 'until 10:00 PM (Punta Cana time) and we pick you up',
        'until 4:00 AM (Punta Cana time) on the day of the tour and we pick you up', 'for Saona Island'),
 'es': ('es/excursiones-desde-*.html', 'hasta las 10:00 PM (hora de Punta Cana) y te recogemos',
        'hasta las 4:00 AM (hora de Punta Cana) del mismo día del tour y te recogemos', 'para Isla Saona'),
}
LANGS = ['', 'es/', 'fr/', 'de/', 'pt/', 'it/', 'pl/']
ROW_OLD = '<td>Hard Rock, Dreams Macao</td>'
ROW_NEW = '<td>Hard Rock · $75; Dreams Macao · $85</td>'  # Hard Rock: precio normal (Carlos 26-dic)
SA = {
 '': [('Cap Cana and Uvero Alto: $85 (Uvero Alto: $90) adult', 'Cap Cana, Macao (Dreams Macao) and Uvero Alto: $85 (Uvero Alto: $90) adult'),
      ('pickup in Cap Cana or Uvero Alto (', 'pickup in Cap Cana, Macao (Dreams Macao) or Uvero Alto ('),
      ('with the name of the complex or the address and we confirm the exact spot and time before you pay.',
       'with the name of the complex or a map pin and we tell you your pickup point and time within minutes.')],
 'es/': [('Cap Cana y Uvero Alto: $85 (Uvero Alto: $90) por adulto', 'Cap Cana, Macao (Dreams Macao) y Uvero Alto: $85 (Uvero Alto: $90) por adulto')],
}
DF = {
 'dolphin-explorer.html': ('Dolphin Explorer Punta Cana: Funtastic $120 now includes the Explorer program',
                           'Swim with Dolphins in Punta Cana: Dolphin Explorer $120, Hotel Pickup'),
 'swim-with-dolphins-punta-cana-price.html': ('Swim with dolphins in Punta Cana: price (Funtastic $120 includes Explorer)',
                           'Swim with Dolphins in Punta Cana: Price $120 per Person, Hotel Pickup'),
 'es/dolphin-explorer.html': ('Dolphin Explorer Punta Cana: el Funtastic de $120 ahora incluye el programa Explorer',
                           'Nadar con delfines en Punta Cana: Dolphin Explorer $120, con recogida'),
}

def tmrw_files(lang):
    g, old, new, mark = TM[lang]
    out = []
    for f in sorted(glob.glob(R(g))):
        m = re.search(r'<p class="tmrw">(.*?)</p>', rd(f))
        if m and mark in m.group(1): out.append(f)
    return out

def apply(which):
    n = 0
    for lang in TM:
        if which not in ('all', lang): continue
        g, old, new, mark = TM[lang]
        for f in tmrw_files(lang):
            t = rd(f)
            if old in t: wr(f, t.replace(old, new)); n += 1
    if which in ('all', 'en'):
        for d in LANGS:
            f = R(d + 'saona-island.html'); t = rd(f); t0 = t
            t = t.replace(ROW_OLD, ROW_NEW)
            for a, b in SA.get(d, []): t = t.replace(a, b)
            if t != t0: wr(f, t); n += 1
        for p, (a, b) in DF.items():
            f = R(p); t = rd(f)
            if a in t: wr(f, t.replace(a, b)); n += 1
    print('cambiadas', n)

def check(solo=None):
    bad = []
    for lang in TM:
        if solo and lang != solo: continue
        g, old, new, mark = TM[lang]
        fs = tmrw_files(lang)
        if len(fs) < 70: bad.append('%s: solo %d páginas de hotel con "¿Vas mañana?" de Saona' % (lang, len(fs)))
        for f in fs:
            p = re.search(r'<p class="tmrw">(.*?)</p>', rd(f)).group(1)
            if '4:00 AM' not in p or '10:00 PM' in p or '10 PM' in p:
                bad.append(os.path.relpath(f, ROOT) + ': "¿Vas mañana?" de Saona debe decir 4:00 AM (no 10 PM)')
    for d in LANGS:
        t = rd(R(d + 'saona-island.html'))
        if ROW_OLD in t or t.count(ROW_NEW[:-5]) < 1: bad.append(d + 'saona-island.html: fila Macao de la tabla sin $85')
    t = rd(R('saona-island.html'))
    if 'before you pay.</p></details><details><summary>What should I bring' in t: bad.append('saona-island.html: FAQ Airbnb vuelve a decir "before you pay"')
    if 'Macao (Dreams Macao) or Uvero Alto' not in t: bad.append('saona-island.html: Offer $85 sin Macao')
    for p, (a, b) in DF.items():
        m = re.search(r'<title>(.*?)</title>', rd(R(p))).group(1)
        if '$120' not in m or not re.search(r'[Dd]olphins|delfines', m) or not re.search(r'[Pp]ickup|recogida', m):
            bad.append(p + ': título sin búsqueda real + $120 + recogida')
    if bad: print('\n'.join(bad)); sys.exit(1)
    print('OK lo que ChatGPT decía mal: Saona 4:00 AM en páginas de hotel, Macao $85 en tabla, Airbnb, delfines')

if __name__ == '__main__':
    if '--check' in sys.argv: check(sys.argv[sys.argv.index('--solo') + 1] if '--solo' in sys.argv else None)
    else:
        w = sys.argv[sys.argv.index('--lang') + 1] if '--lang' in sys.argv else 'all'
        apply(w)
