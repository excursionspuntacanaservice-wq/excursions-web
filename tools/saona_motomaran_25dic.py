#!/usr/bin/env python3
"""25-dic: la Isla Saona CLÁSICA va en catamarán y vuelve en motomarán (catamarán con motor). La lancha rápida es solo de la Saona VIP
(y de otros tours). La web lo decía al revés en 7 idiomas. Este script cambia las frases conocidas y, con --check (CI), falla si
alguna página vuelve a decir que la clásica regresa en lancha.
Uso: python3 tools/saona_motomaran_25dic.py [--check]"""
import pathlib, re, sys
R = pathlib.Path(__file__).resolve().parent.parent
# (expresión, reemplazo) en orden: primero las frases largas
EN = [
 (r'Catamaran, speedboat or both\?</b> With us, both:', 'What boats do you use?</b> A'),
 (r'Catamaran or speedboat\?', 'What boats do you use?'),
 (r'Both\. You go out on the catamaran with music and the open bar, and come back on the speedboat\.', 'A sailing catamaran on the way out, with music and the open bar, and a motor catamaran on the way back, which is faster. The speedboat is only used on Saona VIP.'),
 (r'The catamaran is smooth\. The speedboat back is faster and can be bumpy on windy days\.', 'The catamaran out is smooth and the way back is on a motor catamaran.'),
 (r'The catamaran out is smooth\. The speedboat back can be bumpy on windy days\.', 'The catamaran out is smooth and the way back is on a motor catamaran.'),
 (r'The speedboat ride back is faster and can be bumpy on windy days\.', 'The way back is on a motor catamaran, which is faster.'),
 (r'You come back by speedboat, which can bounce on windy days\.', 'You come back on a motor catamaran, which is faster.'),
 (r'taken before the speedboat', 'taken before you board'),
 (r'catamaran one way and speedboat the other', 'catamaran out and motor catamaran back'),
 (r'ride back on a speedboat', 'ride back on a motor catamaran'),
 (r'Speedboat to Bayahibe', 'Motor catamaran to Bayahibe'),
 (r'Catamaran \+ speedboat', 'Two catamarans'),
 (r'(?<=[Cc]atamaran), speedboat(?=,)', ' out, motor catamaran back'),
 (r'(?<=[Cc]atamaran) and speedboat(?! back)', ' out, motor catamaran back'),
 (r'Speedboat back', 'Motor catamaran back'), (r'speedboat back', 'motor catamaran back'),
 (r'</b> A catamaran out and motor catamaran back\.', '</b> A sailing catamaran out and a motor catamaran back.'),
 # Carlos 25-dic: la entrada al parque nacional va incluida en la clásica
 (r'(motor catamaran back, (?:the |stop at the )?natural pool(?: stop)?, )(?!national park)', r'\1national park entrance, '),
]
ES = [
 (r'¿Es catamarán, lancha o las dos\?</b> Con nosotros, las dos:', '¿Qué barcos usan?</b>'),
 (r'Lancha rápida de regreso', 'Motomarán (catamarán con motor) de regreso'), (r'vuelta en lancha ·', 'vuelta en motomarán ·'),
 (r'¿Catamarán o lancha rápida\?', '¿Qué barcos usan?'),
 (r'Las dos\. Vas en catamarán con música y open bar, y regresas en lancha rápida\.', 'Un catamarán de vela a la ida, con música y open bar, y un motomarán (catamarán con motor) a la vuelta, que es más rápido. La lancha rápida es solo de la Saona VIP.'),
 (r'El catamarán es suave\. La lancha de regreso va más rápido y puede saltar los días de viento\.', 'El catamarán de ida es suave y la vuelta es en motomarán (catamarán con motor).'),
 (r'El catamarán de ida es suave\. La lancha de vuelta puede moverse si hay viento\.', 'El catamarán de ida es suave y la vuelta es en motomarán (catamarán con motor).'),
 (r'La lancha de regreso va más rápido y puede saltar un poco los días de viento\.', 'La vuelta es en motomarán (catamarán con motor), que va más rápido.'),
 (r'La vuelta es en lancha rápida, que puede saltar los días de viento\.', 'La vuelta es en motomarán (catamarán con motor), que va más rápido.'),
 (r'antes de subir a la lancha', 'antes de subir al barco'),
 (r'catamarán en un trayecto y lancha rápida en el otro', 'catamarán de ida y motomarán de vuelta'),
 (r'Regreso en lancha rápida', 'Regreso en motomarán (catamarán con motor)'),
 (r'regreso en lancha rápida', 'regreso en motomarán (catamarán con motor)'), (r'regreso en lancha(?! )', 'regreso en motomarán'),
 (r'regresas en lancha rápida', 'regresas en motomarán (catamarán con motor)'), (r'volver en lancha rápida', 'volver en motomarán (catamarán con motor)'),
 (r'vuelta en lancha(?! )', 'vuelta en motomarán'),
 (r'Lancha rápida a Bayahibe', 'Motomarán a Bayahibe'), (r'Lancha de regreso', 'Motomarán de regreso'),
 (r'(catamarán de ida(?: y|,)) lancha(?: rápida)? de (vuelta|regreso)', r'\1 motomarán de \2'),
 (r'(Catamarán de ida(?: y|,)) lancha(?: rápida)? de (vuelta|regreso)', r'\1 motomarán de \2'),
 (r'y lancha(?: rápida)? de (vuelta|regreso)', r'y motomarán de \1'),
 (r'Catamarán \+ lancha', 'Dos catamaranes'),
 (r'(?<=[Cc]atamarán), lancha(?: rápida)?(?=,)', ' de ida, motomarán de vuelta'),
 (r'(?<=[Cc]atamarán) y lancha(?: rápida)?(?=[,. ])', ' de ida y motomarán de vuelta'),
 (r'(</b>) catamarán de ida y motomarán de regreso\.', r'\1 Catamarán de vela a la ida y motomarán (catamarán con motor) al regreso.'),
 (r'(motomarán(?: \(catamarán con motor\))?, parada en la piscina natural, )(?=almuerzo)', r'\1entrada al parque nacional, '),
]
FR = [
 (r'Catamaran, bateau rapide ou les deux \?</b> Avec nous, les deux :', 'Quels bateaux utilisez-vous ?</b>'),
 (r'(à l’aller(?: et|,)) bateau rapide au retour', r'\1 catamaran à moteur au retour'),
 (r'Catamaran ou bateau rapide \?', 'Quels bateaux utilisez-vous ?'),
 (r'Les deux\. Aller en catamaran avec musique et open bar, retour en bateau rapide\.', 'Un catamaran à voile à l’aller, avec musique et open bar, et un catamaran à moteur au retour, plus rapide. Le bateau rapide est réservé à la Saona VIP.'),
 (r'Le catamaran est doux\. Le bateau rapide du retour va plus vite et peut secouer les jours de vent\.', 'L’aller en catamaran est doux et le retour se fait en catamaran à moteur.'),
 (r'L’aller en catamaran est doux\. Le retour en bateau rapide peut secouer les jours de vent\.', 'L’aller en catamaran est doux et le retour se fait en catamaran à moteur.'),
 (r'Le retour en bateau rapide est plus rapide et peut secouer les jours de vent\.', 'Le retour se fait en catamaran à moteur, plus rapide.'),
 (r'retour en bateau rapide, qui peut sauter les jours de vent', 'retour en catamaran à moteur, plus rapide'),
 (r'(R|r)etour en (?:bateau|vedette) rapide', r'\1etour en catamaran à moteur'),
 (r'Bateau rapide jusqu’à Bayahibe', 'Catamaran à moteur jusqu’à Bayahibe'),
 (r'(à l’aller et le) bateau rapide au retour', r'\1 catamaran à moteur au retour'),
 (r'l’aller en catamaran et le retour en bateau rapide', 'l’aller en catamaran et le retour en catamaran à moteur'),
 (r'Catamaran \+ bateau rapide', 'Deux catamarans'),
 (r'le catamaran, le bateau rapide,', 'le catamaran à l’aller, le catamaran à moteur au retour,'),
 (r'(?<=[Cc]atamaran), bateau rapide,', ' à l’aller, catamaran à moteur au retour,'),
 (r'(?<=[Cc]atamaran) et (?:bateau|vedette) rapide(?=[,. ])', ' à l’aller et catamaran à moteur au retour'),
 (r'(utilisez-vous \?</b>) catamaran', r'\1 Catamaran'),
 (r'(catamaran à moteur, arrêt à la piscine naturelle, )(?=déjeuner|buffet)', r'\1entrée du parc national, '),
]
DE = [
 (r'Katamaran, Schnellboot oder beides\?</b> Bei uns beides:', 'Welche Boote nutzen Sie?</b>'),
 (r'Katamaran hin, Schnellboot zurück', 'Katamaran hin, Motorkatamaran zurück'), (r'zurück im Schnellboot', 'zurück im Motorkatamaran'),
 (r'Katamaran oder Schnellboot\?', 'Welche Boote nutzen Sie?'),
 (r'Beides\. Hin mit dem Katamaran mit Musik und Open Bar, zurück mit dem Schnellboot\.', 'Hin mit einem Segelkatamaran mit Musik und Open Bar, zurück mit einem Motorkatamaran, der schneller ist. Das Schnellboot gibt es nur bei Saona VIP.'),
 (r'Der Katamaran fährt ruhig\. Das Schnellboot zurück ist schneller und kann bei Wind holprig sein\.', 'Die Hinfahrt mit dem Katamaran ist ruhig, zurück geht es mit einem Motorkatamaran.'),
 (r'Die Hinfahrt mit dem Katamaran ist ruhig\. Das Schnellboot zurück kann bei Wind holprig sein\.', 'Die Hinfahrt mit dem Katamaran ist ruhig, zurück geht es mit einem Motorkatamaran.'),
 (r'Die Rückfahrt mit dem Schnellboot ist schneller und kann bei Wind holprig sein\.', 'Zurück geht es mit einem Motorkatamaran, der schneller ist.'),
 (r'zurück mit dem Schnellboot, das bei Wind springen kann', 'zurück mit dem Motorkatamaran, der schneller ist'),
 (r'(Z|z)urück mit dem Schnellboot', r'\1urück mit dem Motorkatamaran'),
 (r'Rückfahrt (im|mit dem) Schnellboot', r'Rückfahrt \1 Motorkatamaran'),
 (r'(auf der Hinfahrt|hin) und Schnellboot zurück', r'\1 und Motorkatamaran zurück'),
 (r'Schnellboot nach Bayahibe', 'Motorkatamaran nach Bayahibe'),
 (r'Katamaran \+ Schnellboot', 'Zwei Katamarane'),
 (r'Katamaran, Schnellboot,', 'Katamaran hin, Motorkatamaran zurück,'),
 (r'Katamaran und Schnellboot(?=[,. ])', 'Katamaran hin und Motorkatamaran zurück'),
 (r'(Motorkatamaran, Stopp am (?:Naturpool|natürlichen Pool), )(?=dominik)', r'\1Eintritt in den Nationalpark, '),
]
PT = [
 (r'Catamarã, lancha ou os dois\?</b> Conosco, os dois:', 'Quais barcos vocês usam?</b>'),
 (r'na ida, lancha na volta', 'na ida, catamarã a motor na volta'),
 (r'Catamarã ou lancha\?', 'Quais barcos vocês usam?'),
 (r'Os dois\. A ida é de catamarã com música e open bar, e a volta é de lancha\.', 'Um catamarã a vela na ida, com música e open bar, e um catamarã a motor na volta, que é mais rápido. A lancha rápida é só da Saona VIP.'),
 (r'O catamarã é tranquilo\. A lancha da volta é mais rápida e pode balançar em dias de vento\.', 'A ida de catamarã é tranquila e a volta é de catamarã a motor.'),
 (r'A ida de catamarã é tranquila\. A volta de lancha pode balançar em dias de vento\.', 'A ida de catamarã é tranquila e a volta é de catamarã a motor.'),
 (r'A volta de lancha é mais rápida e pode balançar em dias de vento\.', 'A volta é de catamarã a motor, que é mais rápido.'),
 (r'volta de lancha rápida, que pode pular em dias de vento', 'volta de catamarã a motor, que é mais rápido'),
 (r'(V|v)olta de lancha(?: rápida)?', r'\1olta de catamarã a motor'),
 (r'(na ida e) lancha(?: rápida)? na volta', r'\1 catamarã a motor na volta'),
 (r'Lancha até Bayahibe', 'Catamarã a motor até Bayahibe'),
 (r'Catamarã \+ lancha', 'Dois catamarãs'),
 (r'(?<=[Cc]atamarã), lancha(?: rápida)?,', ' na ida, catamarã a motor na volta,'),
 (r'(?<=[Cc]atamarã) e lancha(?: rápida)?(?=[,. ])', ' na ida e catamarã a motor na volta'),
 (r'(vocês usam\?</b>) catamarã', r'\1 Catamarã'),
 (r'(catamarã a motor, parada na piscina natural, )(?=almoço)', r'\1entrada do parque nacional, '),
]
IT = [
 (r'Catamarano, motoscafo o entrambi\?</b> Con noi, entrambi:', 'Quali barche usate?</b>'),
 (r'all’andata, motoscafo al ritorno', 'all’andata, catamarano a motore al ritorno'), (r'all’andata e il motoscafo al ritorno', 'all’andata e il catamarano a motore al ritorno'),
 (r'Catamarano o motoscafo\?', 'Quali barche usate?'),
 (r'Entrambi\. Andata in catamarano con musica e open bar, ritorno in motoscafo\.', 'Un catamarano a vela all’andata, con musica e open bar, e un catamarano a motore al ritorno, più veloce. Il motoscafo è solo per la Saona VIP.'),
 (r'Il catamarano è tranquillo\. Il motoscafo del ritorno è più veloce e può essere movimentato nei giorni di vento\.', 'L’andata in catamarano è tranquilla e il ritorno è in catamarano a motore.'),
 (r'L’andata in catamarano è tranquilla\. Il ritorno in motoscafo può essere movimentato nei giorni di vento\.', 'L’andata in catamarano è tranquilla e il ritorno è in catamarano a motore.'),
 (r'Il ritorno in motoscafo è più veloce e può essere movimentato nei giorni di vento\.', 'Il ritorno è in catamarano a motore, più veloce.'),
 (r'ritorno in motoscafo, che può saltare nei giorni di vento', 'ritorno in catamarano a motore, più veloce'),
 (r'(R|r)itorno in motoscafo', r'\1itorno in catamarano a motore'),
 (r'(all’andata e) motoscafo al ritorno', r'\1 catamarano a motore al ritorno'),
 (r'Motoscafo fino a Bayahibe', 'Catamarano a motore fino a Bayahibe'),
 (r'Catamarano \+ motoscafo', 'Due catamarani'),
 (r'(?<=[Cc]atamarano), motoscafo,', ' all’andata, catamarano a motore al ritorno,'),
 (r'(?<=[Cc]atamarano) e motoscafo(?=[,. ])', ' all’andata e catamarano a motore al ritorno'),
 (r'(barche usate\?</b>) catamarano', r'\1 Catamarano'),
 (r'(catamarano a motore, sosta alla piscina naturale, )(?=pranzo)', r'\1ingresso al parco nazionale, '),
]
PL = [
 (r'Jedno i drugie\. Tam płyniesz katamaranem z muzyką i open barem, a wracasz łodzią motorową\.', 'Tam żaglowy katamaran z muzyką i open barem, z powrotem katamaran motorowy, który jest szybszy. Szybka łódź pływa tylko na Saona VIP.'),
 (r'Powrót łodzią motorową jest szybszy i w wietrzne dni może bujać\.', 'Powrót jest katamaranem motorowym, który płynie szybciej.'),
 (r'z powrotem motorówką, która przy wietrze może podskakiwać', 'z powrotem katamaranem motorowym, który płynie szybciej'),
 (r'(P|p)owrót (?:łodzią motorową|motorówką)', r'\1owrót katamaranem motorowym'),
 (r'z powrotem (?:łodzią motorową|motorówką)', 'z powrotem katamaranem motorowym'),
 (r'wracasz łodzią motorową', 'wracasz katamaranem motorowym'),
 (r'Łodzią motorową do Bayahibe', 'Katamaranem motorowym do Bayahibe'),
 (r'katamaranem w jedną stronę i szybką łodzią z powrotem', 'katamaranem w jedną stronę i katamaranem motorowym z powrotem'),
 (r'katamaran, motorówkę,', 'katamaran tam, katamaran motorowy z powrotem,'),
 (r'(katamaranem motorowym, (?:postój|przystanek) przy naturalnym basenie, )(?=domin)', r'\1wstęp do parku narodowego, '),
]
LANG = {'': EN, 'es': ES, 'fr': FR, 'de': DE, 'pt': PT, 'it': IT, 'pl': PL}
TODAS = [r for l in LANG.values() for r in l]
# frases que nunca deben volver, escritas de otra forma
PROHIBIDO = re.compile(r'(?:speedboat|lancha(?: rápida)?|bateau rapide|vedette rapide|Schnellboot|motoscafo) (?:back|de vuelta|de regreso|au retour|zurück|na volta|al ritorno)'
    r'|(?:back|return)(?: is)? (?:by|on|in) (?:a |the )?speedboat|(?:vuelta|regreso|volver|regresas)(?: es)? en lancha|retour en (?:bateau|vedette) rapide|(?:zurück|Rückfahrt) (?:im|mit dem|mit einem) Schnellboot'
    r'|volta(?: é)? de lancha|ritorno(?: è)? in motoscafo|(?:powrót|powrotem|wracasz) (?:łodzią motorową|motorówką)|speedboat ride back', re.I)

# bloque del regreso en saona-island: foto real del motomarán en vez de lanchas
FOTO = re.compile(r'<picture>(?:(?!</picture>).)*?saona_speedboats-1600\.jpg" alt="([^"]*)"(?:(?!</picture>).)*</picture>(?=<div><b>)', re.S)

def cambiar(s, reglas):
    for a, b in reglas: s = re.sub(a, b, s)
    return s

def foto(s, sube):
    return FOTO.sub(lambda m: f'<img src="{sube}img/saona_motomaran-800.jpg" alt="{m[1]}" width="674" height="446" loading="lazy" decoding="async">', s)

if __name__ == '__main__':
    chk, bad, ch, n = '--check' in sys.argv, [], 0, 0
    archivos = [(p, reglas) for d, reglas in LANG.items() for p in sorted((R / d).glob('*.html'))]
    archivos = [(p, TODAS if p.name == 'flight.html' else r) for p, r in archivos] + [(R / 'llms.txt', TODAS)]
    for p, reglas in archivos:
        s = p.read_text(encoding='utf-8'); n += 1
        x = foto(cambiar(s, reglas), '' if p.parent == R else '../')
        if x != s:
            ch += 1
            if chk: bad.append(f'{p.relative_to(R)}: dice lancha rápida en la Saona clásica')
            else: p.write_text(x, encoding='utf-8')
        m = PROHIBIDO.search(x)
        if m: bad.append(f'{p.relative_to(R)}: «{x[max(0, m.start()-60):m.end()+30]}»')
    if n < 1000: bad.append(f'solo {n} archivos')
    if bad: print('\n'.join(bad[:40])); sys.exit(1)
    print(f'OK motomarán en la Saona clásica: {n} archivos, cambiados {ch}')
