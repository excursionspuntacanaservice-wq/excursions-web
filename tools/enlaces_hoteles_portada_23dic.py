#!/usr/bin/env python3
"""23-dic: la portada (7 idiomas) enlaza en HTML las páginas de los hoteles que más clics y pagos traen.
Dato: las páginas de hotel dan 39 de los 84 clics de Google en 28 días y la portada no enlazaba ninguna.
También corrige la zona Uvero Alto de la tabla: Saona son $90 con 2–3 personas ($85 con 4 o más; Catalina y Santo Domingo $85).
Medir: 7-ene hoteles EN+ES en Bing (base 231 de 389); 21-ene clics de hotel en Google 28 d (base 39).
Uso: python3 tools/enlaces_hoteles_portada_23dic.py [--check]"""
import os, re, sys, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Orden por clics, llegadas de ChatGPT, pagos y chats (hilo de datos, 23-dic)
HOTELS = [('sunscape-coco-punta-cana', 'Sunscape Coco'), ('lopesan-serenity-bay', 'Lopesan Serenity Bay'), ('lopesan-caoba-lagoon', 'Lopesan Caoba Lagoon'),
          ('ocean-el-faro', 'Ocean El Faro'), ('ocean-blue-and-sand', 'Ocean Blue & Sand'), ('secrets-tides-punta-cana', 'Secrets Tides'), ('bahia-principe', 'Bahía Príncipe'),
          ('vista-sol-punta-cana', 'Vista Sol'), ('dreams-flora', 'Dreams Flora'), ('occidental-caribe', 'Occidental Caribe'), ('occidental-punta-cana', 'Occidental Punta Cana'),
          ('riu-bambu', 'Riu Bambu'), ('riu-republica', 'Riu Republica'), ('riu-palace-bavaro', 'Riu Palace Bávaro'), ('majestic-colonial', 'Majestic Colonial'),
          ('melia-caribe-beach', 'Meliá Caribe Beach'), ('barcelo-bavaro-palace', 'Barceló Bávaro Palace'), ('hard-rock-punta-cana', 'Hard Rock Punta Cana'),
          ('impressive-punta-cana', 'Impressive Punta Cana'), ('royalton-punta-cana', 'Royalton Punta Cana'), ('serenade-punta-cana', 'Serenade Punta Cana'),
          ('punta-cana-princess', 'Punta Cana Princess'), ('live-aqua-punta-cana', 'Live Aqua'), ('royalton-chic-punta-cana', 'Royalton Chic')]
T = {  # título, texto, enlace final, página con todos los hoteles
 'en': ('Tours from your hotel', 'Pickup time and price of every tour from your hotel:', 'All hotels', 'saona-island-pickup-by-hotel.html'),
 'es': ('Excursiones desde tu hotel', 'Hora de recogida y precio de cada tour desde tu hotel:', 'Todos los hoteles', 'isla-saona-recogida-por-hotel.html'),
 'fr': ('Excursions depuis votre hôtel', 'Heure de prise en charge et prix de chaque excursion depuis votre hôtel :', 'Tous les hôtels', 'hotel-pickup-by-area.html'),
 'de': ('Ausflüge ab Ihrem Hotel', 'Abholzeit und Preis jeder Tour ab Ihrem Hotel:', 'Alle Hotels', 'hotel-pickup-by-area.html'),
 'pt': ('Passeios saindo do seu hotel', 'Horário de busca e preço de cada passeio saindo do seu hotel:', 'Todos os hotéis', 'hotel-pickup-by-area.html'),
 'it': ('Escursioni dal tuo hotel', 'Orario di ritiro e prezzo di ogni escursione dal tuo hotel:', 'Tutti gli hotel', 'hotel-pickup-by-area.html'),
 'pl': ('Wycieczki z Twojego hotelu', 'Godzina odbioru i cena każdej wycieczki z Twojego hotelu:', 'Wszystkie hotele', 'hotel-pickup-by-area.html'),
}
UV = {'en': ('($85, from 2 people)', '($85; Saona for 2–3 people $90)'), 'es': ('($85, desde 2 personas)', '($85; Saona para 2–3 personas $90)'),
      'fr': ('($85, dès 2 personnes)', '($85 ; Saona pour 2–3 personnes $90)'), 'de': ('($85, ab 2 Personen)', '($85; Saona für 2–3 Personen $90)'),
      'pt': ('($85, a partir de 2 pessoas)', '($85; Saona para 2–3 pessoas $90)'), 'it': ('($85, da 2 persone)', '($85; Saona per 2–3 persone $90)'),
      'pl': ('($85, od 2 osób)', '($85; Saona dla 2–3 osób $90)')}
A, Z = '<!--hl23-->', '<!--/hl23-->'
END = '</tbody></table></div></div>'

def block(l):
    d = ROOT if l == 'en' else os.path.join(ROOT, l)
    h, p, allh, hub = T[l]; pre = 'excursiones-desde-' if l == 'es' else 'tours-from-'
    ls = []
    for slug, name in HOTELS:
        f = pre + slug + '.html'
        if not os.path.exists(os.path.join(d, f)): sys.exit(f'MAL: no existe {l}/{f}')
        ls.append(f'<li><a href="{f}">{html.escape(name)}</a></li>')
    if not os.path.exists(os.path.join(d, hub)): sys.exit(f'MAL: no existe {l}/{hub}')
    ls.append(f'<li><a href="{hub}"><b>{allh}</b></a></li>')
    return (f'{A}<div class="hl23" style="margin-top:32px"><h3 style="margin:0 0 6px">{h}</h3><p>{p}</p><ul style="list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:0 18px;line-height:2.6">'
            + ''.join(ls) + f'</ul></div>{Z}')

def main(check):
    bad = []
    for l in T:
        f = os.path.join(ROOT, '' if l == 'en' else l, 'index.html'); s = open(f, encoding='utf-8').read()
        t = re.sub(re.escape(A) + '.*?' + re.escape(Z), '', s, flags=re.S)
        t = t.replace('Uvero Alto ' + UV[l][0], 'Uvero Alto ' + UV[l][1])
        i = t.rfind(END, 0, t.index('<section class="owner">'))
        if i < 0: sys.exit('MAL: sin tabla de recogida en ' + f)
        i += len(END); t = t[:i] + block(l) + t[i:]
        if t != s:
            if check: bad.append(os.path.relpath(f, ROOT))
            else: open(f, 'w', encoding='utf-8').write(t)
    if bad: print('MAL: portada sin el bloque de hoteles o con Uvero Alto a $85 para Saona:', bad); sys.exit(1)
    print('OK portada enlaza', len(HOTELS), 'hoteles en 7 idiomas')
main('--check' in sys.argv)
