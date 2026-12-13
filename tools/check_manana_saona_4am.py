"""Anti-regreso (ChatGPT 12-dic 11:40 PM: "conflicting booking cutoffs": la página de mañana decía 10 PM para Saona y la de Saona 4 AM)."""
import sys
ok = True
for p, row in [('punta-cana-excursions-tomorrow.html', 'Online until 4 AM on tour day'), ('es/excursiones-punta-cana-manana.html', 'En línea hasta las 4 AM del día del tour')]:
    s = open(p, encoding='utf8').read(); i = s.find('saona-island.html#bk-side')
    ok &= row in s[i:i + 1500]
l = open('llms.txt', encoding='utf8').read()
ok &= 'Isla Saona, hasta las 4:00 AM del mismo día del tour' in l
print('OK Saona 4 AM coherente' if ok else 'FALLA: corte de Saona contradictorio'); sys.exit(0 if ok else 1)
