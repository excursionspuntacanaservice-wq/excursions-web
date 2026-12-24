#!/usr/bin/env python3
"""Genera group.html y group-organizer.html (página de grupo para cualquier grupo, 24-dic) a partir de group-demo.html.
Los datos (tour, fecha, hoteles, precio) viven en Make, almacén "Paginas de grupo" 235630; el precio lo pone el servidor.
Crear un grupo: Make 7576465. Datos y panel: 7576455. Cobro: 7576461. Con --check solo comprueba."""
import re, sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent
V = 'gg1'

def head(title, desc):
    s = (R / 'group-demo.html').read_text()
    s = s[:s.index('<main id="main">')]
    s = re.sub(r'<div class="demo-bar">.*?</div>', '', s)
    s = re.sub(r'<title>.*?</title>', f'<title>{title}</title>', s)
    s = re.sub(r'(<meta name="description" content=")[^"]*', rf'\g<1>{desc}', s)
    s = re.sub(r'(property="og:title" content=")[^"]*', rf'\g<1>{title}', s)
    s = re.sub(r'(property="og:description" content=")[^"]*', rf'\g<1>{desc}', s)
    s = re.sub(r'<meta property="og:url"[^>]*>', '', s)
    return s.replace('.demo-bar{', '#go-s{overflow-wrap:anywhere}#go-t{min-width:0!important}.og-hp{position:absolute;left:-9999px;width:1px;height:1px;overflow:hidden}.demo-bar{')

FOOT = ('</div></article></main>\n<footer class="ftr"><div class="wrap ftr-in"><div class="ftr-brand"><p class="ftr-legal"><b>CASTILLO GLOBAL LLC</b> dba Excursions Punta Cana<br>'
        '<a href="mailto:info@excursionspuntacana.net">info@excursionspuntacana.net</a> · WhatsApp +1 (829) 962-1705<br>'
        '<span data-t="legal">Payments processed securely by Stripe. Prices in US dollars.</span></p>'
        '<p class="ftr-legal" data-cancun="1">Also in Mexico: <a href="https://excursionscancun.net/" hreflang="en">Isla Mujeres catamaran from Cancún</a></p></div></div></footer>\n')
OPTS = lambda a, b: ''.join(f'<option>{i}</option>' for i in range(a, b + 1))

PAGE = head('Your group page · Excursions Punta Cana', 'Private group page: each person books and pays their own spot.') + f'''<main id="main"><article class="art"><div class="wrap narrow">
<p id="gg-load">Loading your group page…</p>
<div id="gg-off" hidden><h1 data-t="offh">This group page is not open</h1><p data-t="offp">Check the link your organizer sent you, or message us on WhatsApp and we will help you.</p><p><a class="btn btn-wa" href="https://wa.me/18299621705" target="_blank" rel="noopener">WhatsApp +1 (829) 962-1705</a></p></div>
<div id="gg" hidden>
<p class="kick" data-t="kick">Private group page</p>
<h1 id="gg-h"></h1>
<p class="intro big" data-t="intro">Each person books and pays their own spot here, so nobody has to collect money for the group.</p>
<div class="gx-hero"><img id="gg-img" src="img/saona_pool_people-800.jpg" alt="" width="800" height="450"><span class="gx-tag" id="gg-date"></span></div>
<div class="gx-facts"><div><small data-t="price">Price</small><b id="gg-pp"></b> <span data-t="perad">per adult</span></div>
<div id="gg-kf"><small data-t="kids">Kids</small><b id="gg-kid"></b></div>
<div><small data-t="pick">Pickup</small><b data-t="pickb">At your resort</b>, <span data-t="picks">we send your exact point and time before the tour</span></div>
<div><small data-t="canc">Cancellation</small><b data-t="cancb">Free</b> <span data-t="cancs">up to 24 h before</span></div></div>
<div class="gx-card" id="gg-inc" hidden><h2 style="margin-top:0;font-size:1.05rem" data-t="inc">Included</h2><ul id="gg-incl"></ul></div>
<h2 id="book" data-t="book">Book my spot</h2>
<form class="og-form" id="gg-f" novalidate>
<label><span data-t="name">Full name</span><input name="name" autocomplete="name" required></label>
<label><span data-t="email">Email (your ticket goes here)</span><input name="email" type="email" autocomplete="email" required></label>
<label><span data-t="wa">WhatsApp (with country code)</span><input name="whatsapp" type="tel" autocomplete="tel" placeholder="+1 555 123 4567" required></label>
<label><span data-t="hotel">Your resort</span><select name="hotel" required></select></label>
<label><span data-t="ad">Adults you are paying for</span><select name="adults">{OPTS(1, 20)}</select></label>
<div class="gx-two" id="gg-k"><label><span id="gg-kl"></span><select name="children">{OPTS(0, 10)}</select></label><label><span id="gg-bl"></span><select name="infants">{OPTS(0, 10)}</select></label></div>
<div class="og-hp" aria-hidden="true"><label>Website<input name="website" tabindex="-1" autocomplete="off"></label></div>
<p class="gp-tot" id="gg-tot"></p>
<p class="og-msg" id="gg-msg" role="alert" hidden></p>
<button class="btn btn-sea btn-block" type="submit" id="gg-btn" data-t="pay">Pay my spot securely</button>
<p class="small" data-t="note">You will be sent to Stripe to pay by card, Apple Pay or Google Pay. Your spot is confirmed when the payment goes through.</p>
</form>
<div class="gx-card" style="margin-top:1.4rem"><p style="margin:.2rem 0 .7rem" data-t="q">Questions about the price, the pickup or what to bring? Message us on WhatsApp.</p><a class="btn btn-wa" id="gg-wa" href="https://wa.me/18299621705" target="_blank" rel="noopener">WhatsApp +1 (829) 962-1705</a></div>
</div>
''' + FOOT + f'<script src="group.js?v={V}" defer></script></body></html>\n'

ORG = head('Who has booked · Your group · Excursions Punta Cana', 'Private list for the group organizer.') + '''<main id="main"><article class="art"><div class="wrap narrow">
<p class="kick" data-t="okick">Private · organizer only</p>
<h1 id="go-h" data-t="oh">Who has booked</h1>
<p class="intro" data-t="ointro">Everyone on this list has booked and paid. Refresh the page to update it. Please keep this link private.</p>
<p class="small"><span data-t="share">Link to share with your group:</span> <a id="go-s" href="group.html"></a></p>
<p><button class="btn btn-sea" id="go-rf" type="button" data-t="rf">Refresh</button> <span class="small" id="go-u"></span></p>
<p id="go-load" role="status"></p>
<div class="gp-sum" id="go-sum" hidden></div>
<table class="gp-t" id="go-t" hidden><thead><tr><th>#</th><th data-t="tn">Name</th><th data-t="tr">Resort</th><th data-t="tp">People</th></tr></thead><tbody></tbody></table>
<p class="small"><span data-t="ch">Questions or changes:</span> <a href="https://wa.me/18299621705" target="_blank" rel="noopener">WhatsApp +1 (829) 962-1705</a></p>
''' + FOOT + f'<script src="group.js?v={V}" defer></script></body></html>\n'

def check():
    bad = []
    js = (R / 'group.js').read_text()
    for f, want in (('group.html', PAGE), ('group-organizer.html', ORG)):
        s = (R / f).read_text()
        if s != want: bad.append(f + ' no coincide con el generador')
        if 'noindex' not in s: bad.append(f + ' tiene que ser noindex')
        if f + '<' in (R / 'sitemap.xml').read_text(): bad.append(f + ' no va en el sitemap')
        for k in set(re.findall(r'data-t="(\w+)"', s)):
            if not re.search(rf'\b{k}:', js): bad.append(f'{f}: falta la traducción {k}')
    if re.search(r'\bpp\s*[:=]\s*\d', js): bad.append('group.js no puede llevar precios escritos')
    if re.search(r'\(Grupo|Sarah|proveedor', js): bad.append('group.js muestra un nombre interno')
    if bad: print('FAIL', *bad, sep='\n'); sys.exit(1)
    print('OK página de grupo genérica')

if '--check' not in sys.argv:
    (R / 'group.html').write_text(PAGE); (R / 'group-organizer.html').write_text(ORG)
check()
