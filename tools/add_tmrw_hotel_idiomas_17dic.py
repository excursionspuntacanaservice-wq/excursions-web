#!/usr/bin/env python3
"""17-dic: "¿Vas mañana?" visible en las páginas de hotel FR/DE/IT/PT/PL (tours-from-*.html), igual que EN/ES.

Por qué: Clarity 14–17 dic, ChatGPT manda visitas a páginas de hotel en otros idiomas
(fr/tours-from-lopesan-serenity-bay 5 sesiones, 5 usuarios, 1 página por sesión, scroll 25 %;
pt/tours-from-riu-palace-punta-cana 3) y esas páginas no tenían la respuesta "¿Vas mañana?" con
hotel + hora que EN/ES sí tienen (62 % compra para 0–3 días).
Hora y hotel salen de la propia intro (<b>hotel</b> … <b>hora</b> … <b>precio</b>); páginas sin hora
(cadenas, zonas, "se confirma por WhatsApp") no se tocan, igual que en EN. Corte 22 h = FAQ de la misma página.
Idempotente: si ya tiene class="tmrw" no la toca.
"""
import glob, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TXT = {
    'fr': '<b>Vous partez demain ?</b> Réservez ici ou sur WhatsApp jusqu’à 22 h (heure de Punta Cana) et nous venons vous chercher {pre} <b>{h}</b> à <b>{t}</b> pour l’île Saona. Votre billet arrive par e-mail dès que vous payez.',
    'de': '<b>Morgen unterwegs?</b> Buchen Sie hier oder per WhatsApp bis 22:00 Uhr (Ortszeit Punta Cana), und wir holen Sie {pre} <b>{h}</b> um <b>{t}</b> für die Insel Saona ab. Ihr Ticket kommt per E-Mail, sobald Sie bezahlt haben.',
    'it': '<b>Parti domani?</b> Prenota qui o su WhatsApp entro le 22:00 (ora di Punta Cana) e ti veniamo a prendere {pre} <b>{h}</b> alle <b>{t}</b> per l’Isola Saona. Il biglietto ti arriva per e-mail appena paghi.',
    'pt': '<b>Vai amanhã?</b> Reserve aqui ou pelo WhatsApp até as 22h (horário de Punta Cana) e buscamos você {pre} <b>{h}</b> às <b>{t}</b> para a Ilha Saona. Seu ticket chega por e-mail assim que você paga.',
    'pl': '<b>Jedziesz jutro?</b> Zarezerwuj tutaj lub na WhatsAppie do 22:00 (czasu Punta Cana), a odbierzemy Cię z {pre} <b>{h}</b> o <b>{t}</b> na wycieczkę na Wyspę Saona. Bilet przychodzi e-mailem zaraz po płatności.',
}
INTRO = re.compile(r'<p class="intro big">(.*?)</p><p class="top-cta">')


def target(t):
    m = INTRO.search(t)
    if not m:
        return None
    bs = re.findall(r'(\S+) <b>(.*?)</b>', m.group(1))
    if len(bs) < 3 or not re.match(r'\d', bs[1][1]):
        return None
    return bs[0][0], bs[0][1], bs[1][1]  # preposición, hotel, hora


def run():
    n = 0
    for lang, tx in TXT.items():
        for f in sorted(glob.glob(os.path.join(ROOT, lang, 'tours-from-*.html'))):
            t = open(f, encoding='utf-8').read()
            if 'class="tmrw"' in t:
                continue
            g = target(t)
            if not g:
                continue
            pre, h, tm = g
            if lang == 'pl':
                pre = 'hotelu'
            p = '<p class="tmrw">' + tx.format(pre=pre, h=h, t=tm) + '</p>'
            i = t.index('<p class="top-cta">')
            j = t.index('</p>', i) + 4
            t = t[:j] + p + t[j:]  # tras el botón principal, como EN/ES
            open(f, 'w', encoding='utf-8').write(t)
            n += 1
    return n


if __name__ == '__main__':
    print('cambiadas', run())
