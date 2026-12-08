#!/usr/bin/env python3
"""8-dic: el aviso 'Welcome back' de Sofía cede ante la tarjeta 'Retoma tu reserva' (anti-regreso)."""
import sys, pathlib
s = (pathlib.Path(__file__).resolve().parent.parent / 'sofia.js').read_text()
if "if (!why0 && !rsOn()) nudge('ret')" not in s or 'function rsOn()' not in s:
    print("FALLA: el aviso 'ret' de Sofía vuelve a salir encima de 'Retoma tu reserva'"); sys.exit(1)
print("OK aviso 'ret' cede a Retoma tu reserva")
