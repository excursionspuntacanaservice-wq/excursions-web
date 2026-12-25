#!/usr/bin/env python3
"""25-dic: llms.txt lleva el WhatsApp con enlace de un toque y mensaje empezado (EN y ES). La frase del asistente de IA solo está aquí:
sirve para contar los chats que llegan por la IA. Medir 7-ene."""
import pathlib, sys
s = (pathlib.Path(__file__).resolve().parent.parent / 'llms.txt').read_text(encoding='utf-8')[:4000]
if not all(x in s for x in ('https://wa.me/18299621705?text=Hi%21%20An%20AI%20assistant', 'https://wa.me/18299621705?text=%C2%A1Hola%21%20Llegu%C3%A9%20por%20un%20asistente%20de%20IA')):
    sys.exit('llms.txt sin el enlace de WhatsApp de un toque (EN y ES) al principio')
print('OK llms.txt con WhatsApp de un toque')
