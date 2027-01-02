"""Carlos 18-dic-2026: el "VIP familiar $135/$180" era un error. $135 (3) / $180 (4) = buggy familiar regular.
Buggy VIP = individual $125, doble $135, 3 personas $170, 4 personas $190. El selector de vehículos manda los 8 en este orden
al checkout v5 (Make 7511650): 1 individual, 2 doble, 3 familiar 3, 4 familiar 4, 5 VIP 1, 6 VIP 2, 7 VIP 3, 8 VIP 4."""
import html, json, re, sys, glob
bad = []
want = [(1, 80), (2, 90), (3, 135), (4, 180), (1, 125), (2, 135), (3, 170), (4, 190)]
for f in ['buggy.html'] + [l + '/buggy.html' for l in ('es', 'fr', 'pt', 'de', 'it', 'pl')]:
    s = open(f, encoding='utf-8').read()
    vs = re.findall(r'data-veh="([^"]*)"', s)
    if not vs: bad.append(f + ': sin data-veh')
    for v in vs:
        got = [(o['s'], o['p']) for o in json.loads(html.unescape(v))[0]['v']]
        if got != want: bad.append(f'{f}: vehículos {got}')
    if '170' not in s or '190' not in s: bad.append(f + ': falta precio VIP en el texto')
for f in glob.glob('*.html') + glob.glob('*/*.html') + ['llms.txt']:
    s = open(f, encoding='utf-8').read()
    for m in re.finditer(r'(?i)(?:famil\w*|rodzinn\w*)[ -](?:buggy )?VIP\b|\bVIP[ -](?:buggy )?(?:famil|rodzin)', s):
        bad.append(f'{f}: el familiar ($135/$180) vuelve a llamarse VIP: {s[max(0, m.start() - 40):m.end() + 40]}')
if 'vltk2rjofnamalnoqjqu73projgi94nb' not in open('app.js', encoding='utf-8').read(): bad.append('app.js no apunta al checkout v15 (Make 7686949 = v14 7684352 = v13 7637758 = v12 7608600 + delfines desde mañana = v10 7588539 + Hard Rock Bávaro = v9 7586724 + Royalton Splash Bávaro = v8 7576430 = v7 7556085, incluye v5/v6)')
print('\n'.join(bad[:30]) or 'OK buggy VIP 18-dic')
sys.exit(1 if bad else 0)
