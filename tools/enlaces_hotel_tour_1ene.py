#!/usr/bin/env python3
"""1-ene-2027: cada página de tour enlaza en HTML sus páginas por hotel (delfines, party boat, caballo, Catalina, snorkel, buggy, ATV y Saona).
Dato: 12 de las 14 páginas de tour (EN y ES) no enlazaban NINGUNA de sus páginas por hotel; las 130 de delfines y 225 de Saona en FR/DE/PT/IT/PL
recibían solo 2 enlaces internos, y Bing marca las páginas poco enlazadas como "descubierta, sin rastrear".
Solo AÑADE una lista plegada en la sección de recogida: no toca títulos, precios, horas ni la reserva.
Medir: 9-ene páginas de hotel en Bing (base 231 de 389); 21-ene clics de hotel en Google 28 d (base 39).
Uso: python3 tools/enlaces_hotel_tour_1ene.py [--check]"""
import html, pathlib, re, sys
R = pathlib.Path(__file__).resolve().parent.parent
A, Z = '<!--hp1-->', '<!--/hp1-->'
# página de tour: (prefijo EN, prefijo ES)
T = {'dolphin-explorer.html': ('swim-with-dolphins-from-', 'nado-con-delfines-desde-'), 'party-boat.html': ('party-boat-from-', 'party-boat-desde-'),
     'horseback-riding.html': ('horseback-riding-from-', 'paseo-a-caballo-desde-'), 'catalina-island.html': ('catalina-island-from-', 'isla-catalina-desde-'),
     'snorkeling-punta-cana.html': ('snorkeling-from-', 'snorkel-desde-'), 'buggy.html': ('dune-buggy-atv-from-', 'buggy-atv-desde-'),
     'atv.html': ('dune-buggy-atv-from-', 'buggy-atv-desde-'), 'saona-island.html': ('saona-island-from-', 'isla-saona-desde-')}
TXT = {'en': 'Price and pickup details for your hotel', 'es': 'Precio y recogida en tu hotel', 'fr': 'Prix et prise en charge à votre hôtel', 'de': 'Preis und Abholung an Ihrem Hotel',
       'pt': 'Preço e busca no seu hotel', 'it': 'Prezzo e ritiro nel tuo hotel', 'pl': 'Cena i odbiór z Twojego hotelu'}
IDI = {'fr': 'Île Saona depuis', 'de': 'Insel Saona ab', 'pt': 'Ilha Saona saindo de', 'it': 'Isola Saona da', 'pl': 'Wyspa Saona z'}  # enlace en la página del hotel
MIN = {'dolphin-explorer.html': 60, 'party-boat.html': 40, 'horseback-riding.html': 40, 'catalina-island.html': 25, 'snorkeling-punta-cana.html': 25, 'buggy.html': 25, 'atv.html': 25, 'saona-island.html': 45}

def nombre(p):
    s = p.read_text(encoding='utf-8')
    if re.search(r'name="robots"[^>]*noindex', s): return None
    c = re.search(r'art-crumb.*?</nav>', s, re.S)
    n = re.findall(r'<span>([^<]+)</span>', c.group(0)) if c else []
    return re.sub(r'^(From|Desde|Depuis|Ab|Saindo de|De|Da|Dal|Z)\s+', '', html.unescape(n[-1]).strip()) if n else None

def hoteles(l, pre):
    d = R / ('' if l == 'en' else l); r = {}
    for p in sorted(d.glob(pre + '*.html')):
        g = p.name[len(pre):-5]
        if not (R / f'tours-from-{g}.html').exists() or g.endswith('-hotels') or '-hotels-' in g: continue  # solo hoteles exactos (ni zonas, ni cadenas, ni países)
        n = nombre(R / f'tours-from-{g}.html') or nombre(p)
        if n: r[p.name] = n
    return sorted(r.items(), key=lambda x: x[1].lower())

def main(check):
    bad, tot = [], 0
    for t, pre in T.items():
        for l in (TXT if t == 'saona-island.html' else ('en', 'es')):
            f = R / ('' if l == 'en' else l) / t; s = f.read_text(encoding='utf-8'); hs = hoteles(l, pre[l == 'es'])
            if len(hs) < MIN[t]: bad.append(f'{l}/{t}: solo {len(hs)} hoteles')
            q = re.sub(re.escape(A) + '.*?' + re.escape(Z), '', s, flags=re.S)
            i = q.index('</section>', q.index('id="pickup"'))
            if t == 'saona-island.html': i = q.index('<!--sa28--><details', q.index('id="pickup"'))  # antes del bloque de saona_pagina_28dic.py, que se regenera solo
            elif q[:i].endswith('</div>'): i -= 6
            b = (f'{A}<details class="pkt" style="margin-top:14px"><summary>{TXT[l]}</summary><ul style="list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:0 18px;line-height:2.6">'
                 + ''.join(f'<li style="margin:0;padding:0"><a href="{h}">{html.escape(n)}</a></li>' for h, n in hs) + f'</ul></details>{Z}')
            q = q[:i] + b + q[i:]; tot += len(hs)
            if q != s:
                if check: bad.append(f'{l}/{t}: lista de hoteles vieja o ausente')
                else: f.write_text(q, encoding='utf-8')
    for l, tx in IDI.items():  # la página del hotel en FR/DE/PT/IT/PL enlaza su página de Saona (antes no lo hacía)
        for h, n in hoteles(l, 'saona-island-from-'):
            f = R / l / h.replace('saona-island-from-', 'tours-from-')
            if not f.exists(): continue
            s = f.read_text(encoding='utf-8'); q = re.sub(re.escape(A) + '.*?' + re.escape(Z), '', s, flags=re.S)
            if f'href="{h}"' in q: continue
            i = q.index('</article>'); j = q.rindex('</div>', 0, i); tot += 1
            q = q[:j] + f'{A}<p><a href="{h}">{tx} {html.escape(n)}</a></p>{Z}' + q[j:]
            if q != s:
                if check: bad.append(f'{l}/{f.name}: sin enlace a su página de Saona')
                else: f.write_text(q, encoding='utf-8')
    if bad: print('MAL:', bad); sys.exit(1)
    print('OK', tot, 'enlaces de página de tour a página de hotel')
if __name__ == '__main__': main('--check' in sys.argv)
