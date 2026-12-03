"""Imprime el minuto (desde que empieza la plática) de cada frase. Uso: python3 -I minutos.py transcripts/117.json < frases.txt"""
import json, sys
sys.path.insert(0, '.')
from armar_117 import norm, mmss, OFFSET
ws = json.load(open(sys.argv[1]))['words']; toks = [norm(w['text']) for w in ws]
for frase in sys.stdin.read().strip().splitlines():
    obj = [x for x in (norm(p) for p in frase.split()) if x]; hallado = None
    for j in range(len(toks)):
        k, n = j, 0
        while n < len(obj) and k < len(toks):
            if not toks[k]: k += 1; continue
            if toks[k] != obj[n]: break
            k += 1; n += 1
        if n == len(obj): hallado = j; break
    print('%-9s %s' % (mmss(ws[hallado]['start'] - OFFSET) if hallado is not None else 'NO', frase))
