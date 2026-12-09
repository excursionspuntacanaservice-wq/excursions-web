#!/usr/bin/env python3
"""Anti-regreso (9-dic): las páginas de tour que Bing SÍ indexa deben llevar la
respuesta exacta de la rutina de ChatGPT (visible + FAQPage). Las de precio
(es/*-precio) seguían 'Discovered but not crawled' en Bing."""
import re, json, sys, html
REQ = {
 'es/horseback-riding.html': '¿Cuánto cuesta el paseo a caballo al atardecer en Punta Cana?',
 'es/snorkeling-punta-cana.html': '¿Dónde se hace snorkel en Punta Cana y cuánto cuesta con niños?',
 'es/buggy.html': '¿Pueden ir niños de 8 y 11 años en el buggy? ¿Cuánto cuesta?',
 'horseback-riding.html': 'How much is the sunset horseback ride in Punta Cana?',
 'snorkeling-punta-cana.html': 'Where do you snorkel in Punta Cana, and how much is it with kids?',
 'buggy.html': 'Can kids ride the buggy, and how much is it for a family of 4?',
    'es/party-boat.html': '¿Cuánto cuesta el party boat en Punta Cana para un grupo de 6?',
    'es/santo-domingo.html': '¿Cuánto cuesta el tour a Santo Domingo para 2 adultos y 2 niños?',
    'party-boat.html': 'How much is the Punta Cana party boat for a group of 6?',
    'santo-domingo.html': 'How much is the Santo Domingo tour for 2 adults and 2 kids?',
}
bad = []
for f, q in REQ.items():
    t = open(f, encoding='utf-8').read()
    if '<summary>%s</summary>' % html.escape(q, quote=False) not in t:
        bad.append(f + ': falta FAQ visible')
    names = []
    for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', t, re.S):
        d = json.loads(m.group(1))
        for x in d.get('@graph', [d]):
            if x.get('@type') == 'FAQPage':
                names += [e['name'] for e in x['mainEntity']]
    if q not in names:
        bad.append(f + ': falta en FAQPage')
if bad:
    print('\n'.join(bad)); sys.exit(1)
print('respuestas exactas en páginas de tour: OK')
