"""Anti-regreso 14-dic: las páginas de zona (tour desde hoteles de X, EN/ES) dicen
pago con tarjeta en Stripe + cancelación gratis 24 h en la intro, antes del 1er botón."""
import re, glob, sys
EN = "You pay by card on Stripe and can cancel free up to 24 hours before."
ES = "Pagas con tarjeta en Stripe y puedes cancelar gratis hasta 24 horas antes."
pats = [f for f in glob.glob('*-from-*-hotels.html') + glob.glob('es/*-desde-hoteles-de-*.html')]
bad = []
for f in pats:
    t = open(f, encoding='utf-8').read()
    m = re.search(r'<p class="intro big">(.*?)</p>\s*<p class="top-cta">', t, re.S)
    want = ES if f.startswith('es/') else EN
    if not m or want not in m.group(1):
        bad.append(f)
print(f"{len(pats)} páginas de zona, {len(bad)} sin cancelación en la intro")
if len(pats) < 72 or bad:
    print("\n".join(bad[:20])); sys.exit(1)
