#!/usr/bin/env python3
"""24-dic: tabla "hotel por nombre, hora de recogida, enlace a su página" en "Saona mañana" y "tour desk o directo" (EN, ES).
Perplexity cita esas páginas y elegía a otro operador porque nombraba el hotel. Hora y precio se leen de la página exacta de cada hotel.
En saona-island.html va desde el 28-dic (medición en curso). Uso: python3 tools/tabla_hoteles_24dic.py [--check]"""
import pathlib, re, sys
R = pathlib.Path(__file__).resolve().parent.parent
H = ('barcelo-bavaro-palace barcelo-bavaro-beach riu-republica riu-palace-bavaro riu-palace-punta-cana riu-bambu riu-naiboa '
     'majestic-colonial majestic-elegance majestic-mirage royalton-bavaro royalton-punta-cana iberostar-selection-bavaro iberostar-dominicana '
     'iberostar-punta-cana lopesan-costa-bavaro melia-caribe-beach occidental-punta-cana occidental-caribe-bavaro ocean-blue-and-sand '
     'bavaro-princess caribe-deluxe-princess vista-sol-punta-cana whala-bavaro impressive-punta-cana serenade-punta-cana '
     'radisson-blu-punta-cana club-med-punta-cana hard-rock-punta-cana live-aqua-punta-cana excellence-punta-cana').split()
PG = [('saona-tomorrow.html', 'en'), ('saona-island-hotel-tour-desk-or-direct.html', 'en'),
      ('es/isla-saona-manana.html', 'es'), ('es/isla-saona-tour-desk-hotel-o-directo.html', 'es')]
T = {'en': ('saona-island-from-', 'Pickup time at your hotel', 'Hotel', 'Pickup', 'Adult', 'Times are approximate; we confirm the exact one on WhatsApp the day before. Saona Island does not run on December 25, 2026 or January 1, 2027. <a href="saona-island-pickup-by-hotel.html">Every hotel</a>.', 'around '),
     'es': ('isla-saona-desde-', 'Hora de recogida en tu hotel', 'Hotel', 'Recogida', 'Adulto', 'Las horas son aproximadas; la exacta te la confirmamos por WhatsApp el día antes. La Isla Saona no sale el 25 de diciembre de 2026 ni el 1 de enero de 2027. <a href="isla-saona-recogida-por-hotel.html">Todos los hoteles</a>.', 'hacia las ')}


def tabla(lang):
    pre, h2, a, b, c, nota, hacia = T[lang]
    rows = []
    for sl in H:
        p = (R if lang == 'en' else R / 'es') / f'{pre}{sl}.html'
        if not p.exists(): continue
        s = p.read_text(encoding='utf-8')
        cell = lambda *k: re.search(r'<th scope="row">(?:' + '|'.join(k) + r')</th><td>([^<]*)', s)
        n, h, pr = cell('Hotel'), cell('Approx. pickup', 'Recogida aproximada'), cell('Price per adult', 'Precio por adulto')
        if not (n and h and pr): continue
        rows.append(f'<tr><th scope="row"><a href="{p.name}">{n.group(1)}</a></th><td>{hacia}{h.group(1)}</td><td>{pr.group(1)}</td></tr>')
    return len(rows), (f'<!--hoteles30--><h2>{h2}</h2><div class="art-tbl"><table><thead><tr><th scope="col">{a}</th><th scope="col">{b}</th><th scope="col">{c}</th></tr></thead>'
                       f'<tbody>{"".join(rows)}</tbody></table></div><p>{nota}</p><!--/hoteles30-->')


if __name__ == '__main__':
    chk, bad = '--check' in sys.argv, []
    for f, lang in PG:
        p = R / f; s = p.read_text(encoding='utf-8'); n, t = tabla(lang)
        if n < 28: bad.append(f'{f}: solo {n} hoteles con hora')
        x = re.sub(r'<!--hoteles30-->.*?<!--/hoteles30-->', '', s, flags=re.S)
        m = re.search(r'<h2 class="lp-h2">(?:Pickup at your hotel|Recogida en tu hotel)', x)
        # "Saona mañana": al final de su sección de recogida; "tour desk": antes de las preguntas
        k = x.index('</div></section>', m.end()) if m else x.rindex('<h2>', 0, x.index('<div class="faq">'))
        x = x[:k] + (t.replace('<h2>', '<h3>').replace('</h2>', '</h3>') if m else t) + x[k:]
        if x != s:
            if chk: bad.append(f + ': tabla de hoteles ausente o desactualizada')
            else: p.write_text(x, encoding='utf-8')
    if bad: sys.exit('\n'.join(bad))
    print('OK tabla de hoteles en 4 páginas')
