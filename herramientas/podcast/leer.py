"""Pasa las palabras de Whisper a bloques con minuto, para leer la plática.
Uso: python3 leer.py transcripts/117.json [inicio_seg] > lectura.txt
Corta un bloque en pausas de 1.2 s o más, o a los 40 s."""
import json, sys

d = json.load(open(sys.argv[1]))
inicio = float(sys.argv[2]) if len(sys.argv) > 2 else 0.0
ws = d['words']

def mmss(s):
    s = max(0, int(s)); h, m, x = s // 3600, s % 3600 // 60, s % 60
    return '%d:%02d:%02d' % (h, m, x) if h else '%d:%02d' % (m, x)

bloque, ini, prev = [], None, None
for w in ws:
    if prev is not None and (w['start'] - prev['end'] >= 1.2 or w['start'] - ini >= 40):
        print('[%s] %s' % (mmss(ini - inicio), ' '.join(x['text'].strip() for x in bloque).strip()))
        bloque, ini = [], None
    if ini is None: ini = w['start']
    bloque.append(w); prev = w
if bloque: print('[%s] %s' % (mmss(ini - inicio), ' '.join(x['text'].strip() for x in bloque).strip()))
