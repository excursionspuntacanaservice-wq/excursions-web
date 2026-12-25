#!/usr/bin/env python3
"""24-dic: Catalina, Santo Domingo y Saona VIP no salen el 25-dic-2026 ni el 1-ene-2027 (confirmado). El calendario ya cierra esos días
(noSale en app.js); aquí lo dice el texto de todas sus páginas (7 idiomas), para el turista y para ChatGPT, que cita fechas exactas.
Uso: python3 tools/festivos_catalina_sd_vip_24dic.py [--check]"""
import pathlib, re, sys
R = pathlib.Path(__file__).resolve().parent.parent
N = {  # nombre con artículo, como sujeto
    'en': ('The Catalina Island tour', 'The Santo Domingo tour', 'Saona VIP', 'The buggy tour', 'The ATV tour', 'The snorkeling tour', 'The Samaná tour'), 'es': ('La excursión a Isla Catalina', 'El tour de Santo Domingo', 'La Saona VIP', 'El tour en buggy', 'El tour en ATV', 'El tour de snorkel', 'El tour de Samaná'),
    'fr': ('L’excursion à l’île Catalina', 'La visite de Saint-Domingue', '', 'L’excursion en buggy', 'L’excursion en quad', 'L’excursion de snorkeling', 'L’excursion à Samaná'), 'pt': ('O passeio à Ilha Catalina', 'O passeio a Santo Domingo', '', 'O passeio de buggy', 'O passeio de quadriciclo', 'O passeio de snorkel', 'O passeio a Samaná'),
    'de': ('Der Ausflug zur Insel Catalina', 'Der Ausflug nach Santo Domingo', '', 'Die Buggy-Tour', 'Die Quad-Tour', 'Die Schnorcheltour', 'Der Ausflug nach Samaná'), 'it': ('L’escursione all’isola Catalina', 'Il tour di Santo Domingo', '', 'Il tour in buggy', 'Il tour in quad', 'Il tour di snorkeling', 'Il tour a Samaná'),
    'pl': ('Wycieczka na wyspę Catalina', 'Wycieczka do Santo Domingo', '', 'Wycieczka buggy', 'Wycieczka quadem', 'Wycieczka na snorkeling', 'Wycieczka do Samaná')}
T = {'en': '{} <b>does not run on December 25, 2026 or January 1, 2027</b>. The calendar only shows the dates we run.',
     'es': '{} <b>no sale el 25 de diciembre de 2026 ni el 1 de enero de 2027</b>. El calendario solo muestra los días que salimos.',
     'fr': '{} <b>n’a pas lieu le 25 décembre 2026 ni le 1er janvier 2027</b>. Le calendrier ne montre que les jours où nous partons.',
     'pt': '{} <b>não acontece em 25 de dezembro de 2026 nem em 1º de janeiro de 2027</b>. O calendário só mostra os dias em que saímos.',
     'de': '{} <b>findet am 25. Dezember 2026 und am 1. Januar 2027 nicht statt</b>. Der Kalender zeigt nur Tage, an denen wir fahren.',
     'it': '{} <b>non si effettua il 25 dicembre 2026 né il 1º gennaio 2027</b>. Il calendario mostra solo i giorni in cui partiamo.',
     'pl': '{} <b>nie odbywa się 25 grudnia 2026 ani 1 stycznia 2027</b>. Kalendarz pokazuje tylko dni, w które jeździmy.'}
CAT = re.compile(r'^(catalina-island|isla-catalina)(\.html$|-)'); SD = re.compile(r'^santo-domingo(\.html$|-)'); VIP = re.compile(r'^saona-vip\.html$')
BUG = re.compile(r'^(dune-)?buggy(\.html$|-(atv-)?(from|desde|punta-cana-pr))'); ATV = re.compile(r'^atv\.html$')  # Carlos 24-dic: buggy y ATV tampoco
# Carlos 25-dic: el 1-ene el snorkel SÍ sale (sus páginas ya no llevan aviso; pasado el 25-dic sale todos los días) y Samaná NO
SNK = re.compile(r'^(snorkeling-punta-cana(-price)?\.html$|snorkel-punta-cana-precio\.html$|snorkel(ing)?-(from|desde)-)'); SAM = re.compile(r'^(samana(-tour-price)?|tour-samana-precio)\.html$')


def page(s, txt):
    s = re.sub(r'<p class="fest" data-fest="24">.*?</p>', '', s, flags=re.S)
    if 'class="top-cta"' in s: k = s.index('</p>', s.index('class="top-cta"')) + 4
    elif 'class="noask"' in s: k = s.index('</p>', s.index('class="noask"')) + 4
    elif 'data-cancelled hidden></p>' in s: k = s.index('data-cancelled hidden></p>') + len('data-cancelled hidden></p>')  # VIP
    if 'class="tb-main"' in s and 'class="noask"' not in s and 'class="intro big"' in s: k = s.index('</p>', s.index('<p class="intro big">', s.index('class="tb-main"'))) + 4
    if not txt: return s
    return s[:k] + f'<p class="fest" data-fest="24">{txt}</p>' + s[k:]


def files():
    for l in T:
        for p in sorted((R if l == 'en' else R / l).glob('*.html')):
            if re.search(r'(-dates|-fechas)\.html$', p.name): continue  # páginas de fechas: ya lo dicen día por día
            i = 0 if CAT.match(p.name) else 1 if SD.match(p.name) else 2 if VIP.match(p.name) else 3 if BUG.match(p.name) else 4 if ATV.match(p.name) else 5 if SNK.match(p.name) else 6 if SAM.match(p.name) else None
            if i is None: continue
            s = p.read_text(encoding='utf-8')
            if i == 5: yield p, s, ''; continue
            if 'http-equiv="refresh"' not in s: yield p, s, T[l].format(N[l][i])


if __name__ == '__main__':
    chk, bad, n, ch = '--check' in sys.argv, [], 0, 0
    for p, s, txt in files():
        n += 1; t = page(s, txt)
        if t != s:
            ch += 1
            if chk: bad.append(f'{p.relative_to(R)}: el aviso del 25-dic y el 1-ene no es el correcto')
            else: p.write_text(t, encoding='utf-8')
    if n < 70: bad.append(f'solo {n} páginas')
    if bad: sys.exit('\n'.join(bad[:20]) + f'\nFALLA ({len(bad)})')
    print(f'OK Catalina, Santo Domingo, VIP, buggy, ATV, snorkel y Samaná: {n} páginas con el aviso correcto de los dos días' + ('' if chk else f', cambiadas {ch}'))
