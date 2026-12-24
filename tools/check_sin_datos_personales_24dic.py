#!/usr/bin/env python3
"""24-dic: el repositorio es público. Falla si entra un correo o teléfono que no sea nuestro o de ejemplo, el nombre de un
proveedor o una clave. Datos de prueba: correos @example.com y teléfonos con 555. Nunca imprime el valor encontrado."""
import hashlib, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXT = ('.html', '.js', '.py', '.json', '.yml', '.yaml', '.md', '.txt', '.csv', '.css', '.xml', '.sh', '.toml')
CORREO = re.compile(r'(?<![\w.%+-])[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}')
DOMINIOS = {'excursionspuntacana.net', 'excursionscancun.net', 'excursionspc-partners.com', 'example.com', 'example.org'}
# textos de ejemplo dentro de los campos del formulario
EJEMPLO = {'you', 'tu', 'voce', 'vous', 'sie', 'ty', 'name', 'nombre', 'nom', 'nome', 'imie'}
TEL = re.compile(r'(?<![\w.+/-])\+\d{1,3}[ .-]?\(?\d{2,4}\)?(?:[ .-]?\d{2,4}){2,3}(?![\w-])'
                 r'|(?<![\w.+/-])\(?\d{3}\)?[ -]\d{3}[ -]\d{4}(?![\w-])'
                 r'''|(?<=["'=/])1[2-9]\d{2}[2-9]\d{6}(?=["'&?<])''')
NUESTROS = {'18299621705', '8299621705', '13072426393', '3072426393'}
TEL_EJEMPLO = {'5511912345678', '4915123456789', '393123456789', '48512345678', '18090000000'}
CLAVE = re.compile(r'\b[sr]k_(?:live|test)_\w{10,}|\bwhsec_\w{10,}|\bAKIA[0-9A-Z]{16}\b|\bgh[pousr]_\w{30,}|\bEAA[A-Za-z0-9]{40,}|BEGIN [A-Z ]*PRIVATE KEY')
# huella (sha256, 12 primeros) de nombres de proveedores: aquí no se escriben
PROVEEDORES = {'7f8a66f24d11', 'a6761ccff119', '7f34799b1a05', 'c5f79fb9508a', '9f56d9621ec5', 'af9f3ea0cef4', '1b1a1aae9449'}
PALABRA = re.compile(r'[a-záéíóúñ]+')


def huella(s):
    return hashlib.sha256(s.encode()).hexdigest()[:12]


def fallos(texto, codigo=True):
    out = []
    for m in CORREO.finditer(texto):
        u, d = m.group(0).lower().rsplit('@', 1)
        if d not in DOMINIOS and u not in EJEMPLO:
            out.append((m.start(), 'correo'))
    for m in TEL.finditer(texto):
        n = re.sub(r'\D', '', m.group(0))
        if n not in NUESTROS and n not in TEL_EJEMPLO and '555' not in n:
            out.append((m.start(), 'teléfono'))
    out += [(m.start(), 'clave') for m in CLAVE.finditer(texto)]
    if codigo:
        prev = ''
        for m in PALABRA.finditer(texto.lower()):
            w = m.group(0)
            if huella(w) in PROVEEDORES or huella(prev + ' ' + w) in PROVEEDORES:
                out.append((m.start(), 'proveedor'))
            prev = w
    return out


def prueba():
    malos = ["'ana.lopez" + "@gmail.com'", "w: '1809" + "7654321'", '+1 809 ' + '765 4321', 'sk_' + 'live_abcdefghijkl']
    buenos = ["'jordy@example.com'", '+1 555 123 4567', 'info@excursionspuntacana.net', '+1 (829) 962-1705', 'wa.me/18299621705?']
    assert all(fallos(x) for x in malos), 'la prueba dejó pasar un dato que debía frenar'
    assert not any(fallos(x) for x in buenos), 'la prueba frena un dato permitido'


def main():
    prueba()
    fs = subprocess.run(['git', 'ls-files', '-co', '--exclude-standard'], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split('\n')
    mal = []
    for f in fs:
        p = os.path.join(ROOT, f)
        if not f.endswith(EXT) or not os.path.isfile(p):
            continue
        t = open(p, encoding='utf-8', errors='ignore').read()
        mal += [f'{f}:{t.count(chr(10), 0, i) + 1}: {q}' for i, q in fallos(t, f.endswith(('.js', '.py', '.yml', '.md')))]
    if mal:
        print('\n'.join(mal[:40]))
        sys.exit(f'{len(mal)} datos que no deben estar en un repositorio público (usa @example.com y teléfonos con 555)')
    print('Sin datos personales, proveedores ni claves')


if __name__ == '__main__':
    main()
