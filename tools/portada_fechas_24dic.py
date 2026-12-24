#!/usr/bin/env python3
"""24-dic: la portada (EN, ES) enlaza la página de Navidad y Año Nuevo y las fechas escritas de cada tour.
Va al final de "Top tours". Uso: python3 tools/portada_fechas_24dic.py [--check]"""
import pathlib, re, sys
R = pathlib.Path(__file__).resolve().parent.parent
A, B = '<!--pf24-->', '<!--/pf24-->'
P = {
    'index.html': ('See every date: ', [
        ('saona-island-christmas-new-year.html', 'Saona at Christmas and New Year'), ('saona-island-dates.html', 'Saona Island'), ('party-boat-dates.html', 'Party Boat'),
        ('snorkeling-punta-cana-dates.html', 'Snorkeling'), ('catalina-island-dates.html', 'Catalina Island'), ('buggy-atv-punta-cana-dates.html', 'Buggy and ATV'),
        ('horseback-riding-punta-cana-dates.html', 'Horseback riding'), ('santo-domingo-tour-dates.html', 'Santo Domingo'), ('samana-tour-dates.html', 'Samaná')]),
    'es/index.html': ('Mira todas las fechas: ', []),
}
NES = ['Saona en Navidad y Año Nuevo', 'Isla Saona', 'Party Boat', 'Snorkel', 'Isla Catalina', 'Buggy y ATV', 'Paseo a caballo', 'Santo Domingo', 'Samaná']


def es_links():
    """La versión en español de cada página sale de su hreflang, así no se inventa ninguna URL."""
    out = []
    for (f, _), n in zip(P['index.html'][1], NES):
        m = re.search(r'hreflang="es" href="https://excursionspuntacana\.net/es/([^"]+)"', (R / f).read_text())
        assert m, f'{f} sin versión en español'
        out.append((m.group(1), n))
    return out


bad = []
for f, (lead, links) in P.items():
    links = links or es_links()
    base = R / f
    for h, _ in links:
        if not (base.parent / h).exists(): bad.append(f'{f}: no existe {h}')
    s = base.read_text()
    n = re.sub(re.escape(A) + '.*?' + re.escape(B), '', s, flags=re.S)
    i = n.index('id="top-tours"'); j = n.index('</div></section>', i)
    n = n[:j] + A + '<p class="tt-n" style="margin-top:14px;line-height:2">' + lead + ' · '.join(f'<a href="{h}">{t}</a>' for h, t in links) + '</p>' + B + n[j:]
    if n != s:
        if '--check' in sys.argv: bad.append(f'{f}: falta la línea de fechas (correr tools/portada_fechas_24dic.py)')
        else: base.write_text(n)
if bad: sys.exit('MAL: ' + '; '.join(bad))
print('OK portada: enlaza Año Nuevo y las fechas de cada tour (EN, ES)')
