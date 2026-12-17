# Anti-regreso 17-dic: ninguna página confiesa "pocas reseñas" (ChatGPT lo citó en contra el 17-dic).
import glob, re, sys
PAT = re.compile(r"few published reviews|only a few so far|pocas opiniones publicadas|Son pocas todavía|peu d’avis publiés|peu d'avis publiés|wenigen (veröffentlichten )?Bewertungen|Es sind noch wenige|niewiel(e|ką liczbą) opublikowanych opinii|Jest ich jeszcze niewiele|poche recensioni pubblicate|poucas avaliações publicadas", re.I)
bad = []
for f in glob.glob('**/*.html', recursive=True):
    t = open(f, encoding='utf-8', errors='ignore').read()
    if PAT.search(t): bad.append(f)
if bad:
    print('FALLA: confiesan pocas reseñas:', bad); sys.exit(1)
print('OK: ninguna página confiesa pocas reseñas')
