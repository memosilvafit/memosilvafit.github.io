"""Arma la transcripción por turnos de un episodio a partir de las palabras de Whisper.

Uso:
  python3 -I armar.py <número> <carpeta con transcripts/>            escribe podcast/<número>.transcripcion.md
  python3 -I armar.py <número> <carpeta> --minutos "frase" "frase"   imprime el minuto de cada frase

Cada episodio lleva su receta en turnos/<número>.json:
  {"inicio": "Bienvenidos y bienvenidas",       frase donde empieza la transcripción (antes: anuncios, intro, promos)
   "anuncios": [["", "Bienvenidos y"], ["Bibi para Arturo", "Nuestro paciente"]],
                                                anuncios que la plataforma pegó al mp3: [frase donde empieza el anuncio
                                                ("" = desde el inicio), frase donde vuelve el episodio]. [] si no trae.
   "fin": "Gracias a ti",                       última frase de la plática (después va el cierre y anuncios)
   "turnos": [["Bienvenidos y", "Memo"], ["Pues nada Memo", "Nuño"], ...],
   "correcciones": [["Alan Benavid", "Alan Benabib"], ...]}
- En "turnos", quien habla puede ser "QUITAR" (se omite: tu promo a media plática) o "NOTA:texto"
  (se pone esa nota en cursiva, por ejemplo el mensaje de un patrocinador).
- Sin "turnos", el episodio es de una sola voz: van párrafos con minuto y sin nombre.
- Los minutos cuentan como en el audio original, sin los anuncios. Para saber si el mp3 trae anuncios: si dura
  lo mismo que dice el feed, no trae; si dura más, buscarlos (DiDi, Clara, Luna...) al inicio, a media plática y al final.
- Al terminar imprime "anuncios_mp3" y "duracion_mp3" para el encabezado de podcast/<número>.md: el reproductor
  los usa para caer en el minuto correcto aunque el mp3 que le toque a cada quien traiga anuncios o no.
"""
import json, os, re, sys, unicodedata

AQUI = os.path.dirname(os.path.abspath(__file__))
SITIO = os.path.dirname(os.path.dirname(AQUI))

COMUNES = [
    (r'(?<!\.)\.(?!\.)\s+(?=[a-záéíóúñ])', ' '),     # punto suelto de Whisper antes de minúscula
    (r'(\d{1,3})\.(\d{3})\b', r'\1,\2'),            # 24.000 -> 24,000 (como se escribe en México)
    (r'\bvídeo', 'video'), (r'\bVenue\b', 'venue'), (r'\bpatocinio\b', 'patrocinio'),
]
MULETILLAS = {'eh', 'ehm', 'mmm', 'em', 'mm'}

def norm(t):
    t = unicodedata.normalize('NFC', t.lower())
    return re.sub(r'[^\wáéíóúüñ]', '', t)

def mmss(s):
    s = max(0, int(s)); h, m, x = s // 3600, s % 3600 // 60, s % 60
    return '%d:%02d:%02d' % (h, m, x) if h else '%d:%02d' % (m, x)

def buscar(toks, frase, desde=0):
    obj = [x for x in (norm(p) for p in frase.split()) if x]
    for j in range(desde, len(toks)):
        k, n = j, 0
        while n < len(obj) and k < len(toks):
            if not toks[k]: k += 1; continue
            if toks[k] != obj[n]: break
            k += 1; n += 1
        if n == len(obj): return j, k
    return None, None

def main():
    num, carpeta = sys.argv[1], sys.argv[2]
    ws = json.load(open(os.path.join(carpeta, 'transcripts', '%s.json' % num)))['words']
    toks = [norm(w['text']) for w in ws]
    receta = json.load(open(os.path.join(AQUI, 'turnos', '%s.json' % num), encoding='utf-8'))
    i0, _ = buscar(toks, receta['inicio'])
    if i0 is None: sys.exit('No encontré el inicio: %r' % receta['inicio'])
    # Anuncios de la plataforma: tramos [inicio, fin) en segundos del mp3
    tramos, desde = [], 0
    for ini_txt, vuelve_txt in receta.get('anuncios', []):
        a0 = 0.0
        if ini_txt:
            j, _ = buscar(toks, ini_txt, desde)
            if j is None: sys.exit('No encontré el anuncio: %r' % ini_txt)
            a0 = max(0.0, ws[j]['start'] - 0.3)
        j, _ = buscar(toks, vuelve_txt, next((i for i, w in enumerate(ws) if w['start'] >= a0), 0))
        if j is None: sys.exit('No encontré dónde vuelve el episodio: %r' % vuelve_txt)
        tramos.append((a0, max(a0, ws[j]['start'] - 0.3))); desde = j
    def original(t):
        return t - sum(min(t, e) - s for s, e in tramos if s < t)
    en_anuncio = lambda t: any(s <= t < e for s, e in tramos)

    if '--minutos' in sys.argv:
        for frase in sys.argv[sys.argv.index('--minutos') + 1:]:
            j, _ = buscar(toks, frase, i0)
            print('%-9s %s' % (mmss(original(ws[j]['start'])) if j is not None else 'NO', frase))
        return

    _, fin = buscar(toks, receta['fin'], i0) if receta.get('fin') else (None, len(ws))
    if fin is None: sys.exit('No encontré el fin: %r' % receta['fin'])
    cortes, pos = [], i0
    for frase, quien in receta.get('turnos') or [[receta['inicio'], '']]:
        j, _ = buscar(toks, frase, pos)
        if j is None or j >= fin:
            sys.exit('No encontré el turno: %r (después de %s)' % (frase, mmss(original(ws[pos]['start']))))
        cortes.append((j, quien)); pos = j + 1
    correcciones = COMUNES + [tuple(c) for c in receta.get('correcciones', [])]

    salida = []
    for n, (j, quien) in enumerate(cortes):
        k = cortes[n + 1][0] if n + 1 < len(cortes) else fin
        palabras = [w for w in ws[j:k] if not en_anuncio(w['start'])]
        if quien == 'QUITAR' or not palabras: continue
        if quien.startswith('NOTA:'):
            salida.append('[%s] *%s*' % (mmss(original(palabras[0]['start'])), quien[5:].strip())); continue
        parrafos, actual = [], []
        for w in palabras:
            if norm(w['text']) in MULETILLAS:
                # "¿eh?" al final de una frase: el punto se queda en la palabra anterior
                if w['text'].rstrip().endswith(('?', '.')) and actual and not actual[-1]['text'].rstrip().endswith(('.', '?', '!')):
                    actual[-1] = dict(actual[-1], text=actual[-1]['text'].rstrip().rstrip(',') + '.')
                continue
            actual.append(w)
            if len(actual) >= 110 and w['text'].rstrip().endswith(('.', '?', '!')):
                parrafos.append(actual); actual = []
        if actual: parrafos.append(actual)
        for p_i, p in enumerate(parrafos):
            texto = ' '.join(w['text'].strip() for w in p)
            texto = re.sub(r'\s+([,.?!])', r'\1', texto)
            texto = re.sub(r',\s*,', ',', texto).strip(' ,')
            for a, b in correcciones: texto = re.sub(a, b, texto)
            texto = texto[:1].upper() + texto[1:]
            nombre = ('**%s:** ' % quien) if (p_i == 0 and quien) else ''
            salida.append('[%s] %s%s' % (mmss(original(p[0]['start'])), nombre, texto))
    destino = os.path.join(SITIO, 'podcast', '%s.transcripcion.md' % num)
    open(destino, 'w', encoding='utf-8').write('\n\n'.join(salida) + '\n')
    print('%s: %d turnos, %d párrafos, %d palabras, termina en: %s' % (
        num, len(cortes), len(salida), sum(len(s.split()) for s in salida), mmss(original(ws[fin - 1]['end']))))
    print('anuncios_mp3: %s' % ', '.join('%.1f-%.1f' % t for t in tramos))
    print('duracion_mp3: %.1f' % json.load(open(os.path.join(carpeta, 'transcripts', '%s.json' % num))).get('duration', 0))

if __name__ == '__main__':
    main()
