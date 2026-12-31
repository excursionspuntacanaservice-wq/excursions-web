#!/usr/bin/env python3
"""Anti-regreso 31-dic (Carlos): en snorkel y caballo se paga como adulto desde los 12 años; niño es de 2 a 11 y menor de 2 gratis.
Ninguna página ni llms.txt puede volver a decir "2–12", y la reserva dice "2–11" y "12+". Las islas y Santo Domingo siguen en 5–8. Uso: python3 tools/check_edad_12_31dic.py"""
import glob, os, re, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R)
V = re.compile(r"(?<![\d$.,/])2(\s?(?:–|-|—|&ndash;)\s?| to | a | à | bis | do )12\b(?!\s?(?:PM|AM|h\b|:\d|people|personas))")
bad = []
for f in glob.glob("*.html") + glob.glob("??/*.html") + ["llms.txt"]:
    for m in V.finditer(open(f, encoding="utf-8").read()): bad.append(f"{f}: niños hasta 12: {m[0]}")
for l in ("", "es/", "fr/", "pt/", "de/", "it/", "pl/"):
    for t, a, b in (("snorkeling-punta-cana", "2–11", True), ("horseback-riding", "2–11", True), ("saona-island", "5–8", False)):
        s = open(f"{l}{t}.html", encoding="utf-8").read(); n = re.findall(r'id="(?:l-children|qk-lc)">([^<]*)', s); d = re.findall(r'id="(?:l-adults|qk-la)">([^<]*)', s)
        if not n or any(a not in x for x in n) or any(x.endswith(" 12+") != b for x in d): bad.append(f"{l}{t}.html: edades de la reserva {n} {d}")
if bad: sys.exit("\n".join(bad[:20]))
print("OK edades: snorkel y caballo 2–11, 12+ adulto; islas 5–8")
