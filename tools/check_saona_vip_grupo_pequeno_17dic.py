#!/usr/bin/env python3
"""17-dic: la Saona VIP debe decir "grupo pequeño / small group" (título, respuesta exacta y schema)
para que la IA la cite cuando preguntan por Saona sin catamarán grande. Precio $120 sin cambios."""
import json, re, sys, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
bad = []
for path, words in [("saona-vip.html", ["Small-Group", "small-group Saona Island tour", "about 18 people"]),
                    ("es/saona-vip.html", ["grupo pequeño", "unas 18 personas"])]:
    s = (R / path).read_text(encoding="utf-8")
    title = re.search(r"<title>(.*?)</title>", s).group(1)
    if words[0].lower() not in title.lower(): bad.append(f"{path}: título sin '{words[0]}'")
    if "$120" not in title: bad.append(f"{path}: título sin $120")
    for w in words:
        if w not in s: bad.append(f"{path}: falta '{w}'")
    ok = False
    for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
        d = json.loads(m.group(1))
        for g in d.get("@graph", [d]):
            if g.get("@type") == "FAQPage" and len(g.get("mainEntity", [])) >= 3: ok = True
            if g.get("@type") == "TouristTrip" and g["offers"]["price"] != "120": bad.append(f"{path}: precio schema != 120")
    if not ok: bad.append(f"{path}: sin FAQPage de grupo pequeño")
l = (R / "llms.txt").read_text(encoding="utf-8")
if "grupo pequeño" not in l or "Small-group Saona" not in l: bad.append("llms.txt: falta la respuesta de grupo pequeño")
if bad:
    print("\n".join(bad)); sys.exit(1)
print("OK Saona VIP grupo pequeño")
