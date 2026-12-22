#!/usr/bin/env python3
"""19-dic: páginas "Saona desde tu hotel" (7 idiomas).
Hipótesis: ChatGPT (vía Bing) elige la página cuyo TÍTULO nombra el hotel + recogida + hora + precio
(cana.tours "Saona Island tour from your hotel · Hard Rock Hotel" sale 1.º en Bing; nosotros fuera del top 5).
Cambia <title> y og:title usando los datos de la propia tabla de la página (no inventa nada) y
añade un TouristTrip con Offer (mismo precio que la página) al JSON-LD. Idempotente.
"""
import json, re, sys, pathlib, html
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import saona_macao_22dic as SM
ROOT = pathlib.Path(__file__).resolve().parent.parent
LANGS = {
  '':   ('saona-island-from-', 'Saona Island Tour with Pickup at {h}: {t}, {p} per adult', 'Saona Island day trip with hotel pickup at {h}', 'en'),
  'es': ('isla-saona-desde-', 'Excursión Isla Saona con recogida en {h}: {t}, {p} por adulto', 'Excursión de un día a Isla Saona con recogida en {h}', 'es'),
  'fr': ('saona-island-from-', 'Excursion île Saona avec prise en charge à l’hôtel – {h} : {t}, {p} par adulte', 'Excursion d’une journée à l’île Saona avec prise en charge à l’hôtel – {h}', 'fr'),
  'de': ('saona-island-from-', 'Saona-Ausflug mit Hotelabholung – {h}: {t}, {p} pro Erwachsenem', 'Tagesausflug zur Insel Saona mit Hotelabholung – {h}', 'de'),
  'pt': ('saona-island-from-', 'Passeio Ilha Saona com busca no hotel – {h}: {t}, {p} por adulto', 'Passeio de um dia à Ilha Saona com busca no hotel – {h}', 'pt'),
  'it': ('saona-island-from-', 'Escursione Isola Saona con prelievo in hotel – {h}: {t}, {p} a persona', 'Escursione di un giorno all’Isola Saona con prelievo in hotel – {h}', 'it'),
  'pl': ('saona-island-from-', 'Wycieczka na Saonę z odbiorem z hotelu – {h}: {t}, {p} za osobę', 'Jednodniowa wycieczka na wyspę Saona z odbiorem z hotelu – {h}', 'pl'),
}
ROW = re.compile(r'<th scope="row">([^<]*)</th><td>([^<]*)</td>')
def pages():
    for d,(pre,*_ ) in LANGS.items():
        base = ROOT / d if d else ROOT
        for f in sorted(base.glob(pre + '*.html')):
            s = f.read_text(encoding='utf-8')
            if 'data-hotel-exacto="1"' in s: continue  # páginas de hotel exacto: título propio (tools/saona_hotel_exacto_19dic.py)
            rows = ROW.findall(s)
            if len(rows) >= 5 and rows[0][0].strip() in ('Hotel','Hôtel','Hotel ', 'Hotél'):
                yield d, f, s, rows
def main(check=False):
    n = bad = 0
    for d, f, s, rows in pages():
        pre, tt, tn, lang = LANGS[d]
        h = html.unescape(rows[0][1]).strip(); t = html.unescape(rows[2][1]).strip(); p = html.unescape(rows[4][1]).strip()
        m0 = re.match(r'^\$[\d.,]+', p)
        if not m0: continue
        p = m0.group(0)
        title = tt.format(h=h, t=t, p=p)
        # 22-dic: Saona desde Macao con 1–3 personas = $75 + $60 de transporte por reserva (tools/saona_macao_22dic.py)
        if '$60' in html.unescape(rows[4][1]): title += ' ' + SM.L[lang]['TR']
        rel = f.relative_to(ROOT).as_posix(); url = 'https://excursionspuntacana.net/' + rel
        et = html.escape(title, quote=True)
        if check:
            ok = f'<title>{et}</title>' in s and '"TouristTrip"' in s and f'content="{et}"' in s
            if not ok: print('FALTA', rel); bad += 1
            n += 1; continue
        s2 = re.sub(r'<title>[^<]*</title>', f'<title>{et}</title>', s, count=1)
        s2 = re.sub(r'(<meta property="og:title" content=")[^"]*(")', lambda m: m.group(1)+et+m.group(2), s2, count=1)
        s2 = re.sub(r'(<meta name="twitter:title" content=")[^"]*(")', lambda m: m.group(1)+et+m.group(2), s2, count=1)
        if '"TouristTrip"' not in s2:
            trip = {"@type":"TouristTrip","name":tn.format(h=h),"inLanguage":lang,"url":url,
                    "description":title,"touristType":"Saona Island day trip",
                    "provider":{"@type":"TravelAgency","name":"Excursions Punta Cana","legalName":"CASTILLO GLOBAL LLC","telephone":"+18299621705","url":"https://excursionspuntacana.net"},
                    "offers":{"@type":"Offer","price":p.lstrip('$').replace(',',''),"priceCurrency":"USD","availability":"https://schema.org/InStock",
                              "url":url,"validFrom":"2026-12-19","category":"per adult, hotel pickup included, free cancellation up to 24 h before"}}
            m = re.search(r'(<script type="application/ld\+json">)(.*?)(</script>)', s2, re.S)
            data = json.loads(m.group(2))
            if isinstance(data, dict) and '@graph' in data: data['@graph'].append(trip)
            else: data = {"@context":"https://schema.org","@graph":[data, trip]}
            s2 = s2[:m.start(2)] + json.dumps(data, ensure_ascii=False) + s2[m.end(2):]
        if s2 != s: f.write_text(s2, encoding='utf-8'); n += 1
    print(('revisadas' if check else 'cambiadas'), n, 'fallos', bad)
    return bad
if __name__ == '__main__':
    sys.exit(1 if main('--check' in sys.argv) else 0)
