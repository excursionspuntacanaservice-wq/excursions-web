#!/usr/bin/env python3
"""21-dic (Carlos, tarjeta 1:56 AM RD: "Solo Party Boat 30+ desde $55"): las 6 páginas de Party Boat para grupos (EN + ES)
dicen la cifra de grupo: 30 o más personas, desde $55 por persona. Antes decían "precio especial de grupo: escríbenos" y
ChatGPT recomendaba a quien sí publica su precio de grupo. Cambia la regla del 9-dic ("el precio de grupo no se publica")
SOLO para Party Boat 30+. El barco privado y los demás tours siguen sin cifra (los cotiza Carlos). Público: $65.
Uso: python3 tools/party_boat_grupo_55_21dic.py [--check]"""
import pathlib, re, sys
R = pathlib.Path(__file__).resolve().parent.parent
EN = ['punta-cana-party-boat-large-groups.html', 'punta-cana-spring-break-party-boat.html', 'punta-cana-wedding-group-party-boat.html']
ES = ['es/party-boat-grupos-grandes-punta-cana.html', 'es/spring-break-party-boat-punta-cana.html', 'es/party-boat-boda-punta-cana.html']
REP = {'en': [
    ('Groups of 30 or more get a special group price, and a big group', 'Groups of 30 or more pay from $55 per person, and a big group'),
    ('Special group price: ask us', 'From $55 per person'),
    ('$65 per person. For 30 or more, send us', '$65 per person. For 30 or more, from $55 per person: send us'),
    ('(30+): group price or private boat', '(30+): from $55 per person or private boat'),
    ('$65 per person, special price for 30+, or the whole boat private', '$65 per person, from $55 per person for 30+, or the whole boat private')],
  'es': [
    ('Los grupos de 30 o más tienen precio especial de grupo, y un grupo grande', 'Los grupos de 30 o más pagan desde $55 por persona, y un grupo grande'),
    ('Precio especial de grupo: escríbenos', 'Desde $55 por persona'),
    ('$65 por persona. Con 30 o más, mándanos', '$65 por persona. Con 30 o más, desde $55 por persona: mándanos'),
    ('(30+): precio de grupo o barco privado', '(30+): desde $55 por persona o barco privado'),
    ('$65 por persona, precio especial para 30+ o barco privado', '$65 por persona, desde $55 por persona para 30+ o barco privado')]}
NEED = {'en': 'From $55 per person', 'es': 'Desde $55 por persona'}
def run(check):
    bad = []
    for lang, files in (('en', EN), ('es', ES)):
        for f in files:
            p = R / f; s = p.read_text(encoding='utf-8')
            if not check:
                for a, b in REP[lang]: s = s.replace(a, b)
                p.write_text(s, encoding='utf-8')
            if NEED[lang] not in s: bad.append(f + ' sin "' + NEED[lang] + '"')
            if '$65' not in s: bad.append(f + ' sin el precio público $65')
            for a, b in REP[lang][:3]:
                if a in s: bad.append(f + ' aún dice: ' + a)
            if re.search(r'\$50(?![\d,.])', s): bad.append(f + ' publica $50 (no aprobado)')
    print('\n'.join(bad) or 'OK Party Boat grupos: 30+ desde $55 por persona en 6 páginas')
    return bad
if __name__ == '__main__': sys.exit(1 if run('--check' in sys.argv) else 0)
