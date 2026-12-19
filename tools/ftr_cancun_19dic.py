#!/usr/bin/env python3
"""Enlace a excursionscancun.net en el pie de todas las páginas (Carlos 19-dic, tarjeta).
Motivo: Bing indexa 1 de 391 páginas de Cancún (dominio sin enlaces); ChatGPT usa Bing.
Uso: python3 tools/ftr_cancun_19dic.py        -> aplica (idempotente)
     python3 tools/ftr_cancun_19dic.py --check -> falla si alguna página con pie no lo tiene
"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
MARK = 'data-cancun="1"'
TXT = {
    'en': ('/', 'Also in Mexico:', 'Isla Mujeres catamaran from Cancún'),
    'es': ('/es/', 'También en México:', 'catamarán a Isla Mujeres desde Cancún'),
    'fr': ('/fr/', 'Aussi au Mexique :', 'catamaran pour Isla Mujeres depuis Cancún'),
    'pt': ('/pt/', 'Também no México:', 'catamarã para Isla Mujeres saindo de Cancún'),
    'de': ('/de/', 'Auch in Mexiko:', 'Katamaran nach Isla Mujeres ab Cancún'),
    'it': ('/it/', 'Anche in Messico:', 'catamarano per Isla Mujeres da Cancún'),
    'pl': ('/pl/', 'Także w Meksyku:', 'katamaran na Isla Mujeres z Cancún'),
}

def block(lang):
    path, pre, anchor = TXT.get(lang, TXT['en'])
    return (f'<p class="ftr-legal" {MARK}>{pre} <a href="https://excursionscancun.net{path}" '
            f'hreflang="{lang}">{anchor}</a></p>')

def pages():
    for p in sorted(ROOT.rglob('*.html')):
        if '.git' in p.parts or 'node_modules' in p.parts:
            continue
        yield p

def main():
    check = '--check' in sys.argv
    bad, done = [], 0
    for p in pages():
        s = p.read_text(encoding='utf-8')
        i = s.rfind('</div></div></footer>')
        if i < 0 or 'class="ftr"' not in s:
            continue
        if MARK in s:
            continue
        if check:
            bad.append(str(p.relative_to(ROOT)))
            continue
        m = re.search(r'<html lang="([a-z]{2})', s)
        lang = m.group(1) if m else 'en'
        s = s[:i] + block(lang) + s[i:]
        p.write_text(s, encoding='utf-8')
        done += 1
    if check:
        if bad:
            print(f'FALTA enlace a Cancún en el pie de {len(bad)} páginas, p. ej.: {bad[:5]}')
            print('Arreglo: python3 tools/ftr_cancun_19dic.py')
            sys.exit(1)
        print('OK: todas las páginas con pie enlazan a excursionscancun.net')
    else:
        print(f'Añadido en {done} páginas')

if __name__ == '__main__':
    main()
