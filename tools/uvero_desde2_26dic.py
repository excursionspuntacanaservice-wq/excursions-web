#!/usr/bin/env python3
"""26-dic: desde Uvero Alto las islas y Santo Domingo salen desde 2 personas; el mínimo de 4 es solo de Cap Cana (PRECIOS-Y-REGLAS.md; el cobro ya es así).

La tabla de cada página decía "desde 2", pero otras frases de la misma página pedían 4 (7 idiomas) y podían frenar a parejas.
saona-island-price queda fuera hasta el 28-dic (medición en curso). Uso: python3 tools/uvero_desde2_26dic.py [--check]"""
import pathlib, re, sys
R = pathlib.Path(__file__).resolve().parent.parent
FUERA = {'saona-island-price.html', 'isla-saona-precio.html'}
UVERO = re.compile(r'uvero-alto|excellence|dreams-onyx|dreams-punta-cana|nickelodeon|breathless|finest|live-aqua|ocean-el-faro|royalton-chic|secrets-tides|sirenis|sivory|zoetry|alltra')
# páginas de Catalina y Santo Domingo: la respuesta habla de Cap Cana Y Uvero Alto
MIXTA = re.compile(r'^(catalina-island|santo-domingo)(-price|-tour-price)?\.html$')
CAMBIO_MIXTA = [(', with a minimum of 4 people', ', minimum 4 people in Cap Cana and from 2 in Uvero Alto'), (', przy minimum 4 osobach', ', minimum 4 osoby w Cap Cana i od 2 w Uvero Alto'),
    (', mindestens 4 Personen.', ', mindestens 4 Personen in Cap Cana und ab 2 in Uvero Alto.'), (', avec un minimum de 4 personnes', ', minimum 4 personnes à Cap Cana et dès 2 à Uvero Alto'),
    (', con un minimo di 4 persone', ', minimo 4 persone a Cap Cana e da 2 a Uvero Alto'), (', com mínimo de 4 pessoas', ', mínimo de 4 pessoas em Cap Cana e a partir de 2 em Uvero Alto')]
CAMBIO_UVERO = [('From this area the minimum is 4 people.', 'From this area it runs from 2 people.'), ('Desde esta zona el mínimo es 4 personas.', 'Desde esta zona sale desde 2 personas.'),
    ('die Tour findet ab 4 Personen statt. Sind Sie weniger als 4, schreiben', 'die Tour findet ab 2 Personen statt. Wenn Sie allein reisen, schreiben'), ('parte da 4 persone. Se siete meno di 4, scrivici', 'parte da 2 persone. Se viaggi da solo, scrivici'),
    ('con un <b>minimo di 4 persone</b>', '<b>da 2 persone</b>'), ('con un <strong>minimo di 4 persone</strong>', '<strong>da 2 persone</strong>'),
    ('Why $90 and a 4-guest minimum on the island tours', 'Why $85–$90 on the island tours'), ('Por qué $90 y mínimo 4 personas en las islas', 'Por qué $85–$90 en las islas')]
MAL_UVERO = re.compile(r'minimum is 4|mínimo es 4|ab 4 Personen statt|parte da 4|minimo di 4|4-guest|mínimo 4 personas|minimum of 4|mindestens 4 P|od 4 os|dès 4 p|a partir de 4 p')
CAP = '$85 (Uvero Alto: $90) · mínimo 4 personas'  # fila de Cap Cana de las páginas de Airbnb: el $90 no es de esa fila

def main(check):
    bad, n = [], 0
    for p in sorted(R.glob('*.html')) + sorted(R.glob('??/*.html')):
        if p.name in FUERA: continue
        u, m = bool(UVERO.search(p.name)), bool(MIXTA.match(p.name)); s = w = p.read_text(encoding='utf-8')
        for a, b in (CAMBIO_UVERO if u else []) + (CAMBIO_MIXTA if m else []): w = w.replace(a, b)
        w = w.replace(CAP, '$85 · mínimo 4 personas')
        if w != s:
            n += 1
            if check: bad.append(f'{p.relative_to(R)}: pide 4 personas desde Uvero Alto')
            else: p.write_text(w, encoding='utf-8')
        if u and MAL_UVERO.search(w): bad.append(f'{p.relative_to(R)}: {MAL_UVERO.search(w).group(0)}')
    if bad: print('\n'.join(bad)); sys.exit(1)
    print('OK Uvero Alto desde 2 personas' + ('' if check else f', cambiadas {n}'))
main('--check' in sys.argv)
