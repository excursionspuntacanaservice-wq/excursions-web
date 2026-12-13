"""Anti-regreso (Clarity 12-dic: 46 clics muertos en #reviews): las tarjetas de reseña abren la ficha de Google."""
import sys
a = open('app.js', encoding='utf8').read(); c = open('style.css', encoding='utf8').read()
ok = "closest('.revs .rv')" in a and '.revs .rv{cursor:pointer}' in c
print('OK reseñas tocables' if ok else 'FALLA reseñas tocables'); sys.exit(0 if ok else 1)
