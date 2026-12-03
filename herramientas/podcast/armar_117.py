"""Arma la transcripción por turnos del episodio 117 a partir de las palabras de Whisper.
Uso: python3 -I armar.py transcripts/117.json salida.md
- Recorta los anuncios que mete la plataforma (antes de "Bienvenidos" y después del cierre).
- Los minutos cuentan desde que empieza la plática (OFFSET).
- Quita muletillas sueltas (eh, ehm, mmm) y corrige nombres.
"""
import json, re, sys, unicodedata

OFFSET = 62.0
FIN_TXT = 'gracias a ti'

# (inicio del turno, quién habla). Se buscan en orden.
TURNOS = [
    ('Bienvenidos y bienvenidas', 'Memo'),
    ('Pues nada Memo mil gracias', 'Nuño'),
    ('Gracias por hacer el espacio', 'Memo'),
    ('Pues fue bueno para', 'Nuño'),
    ('Curioso porque estuve en una plática', 'Memo'),
    ('No creo que ellos debieron', 'Nuño'),
    ('24000 atletas este este wow', 'Memo'),
    ('Yo ya lo estaba viendo', 'Nuño'),
    ('Creo que cuando empieza el primer evento', 'Memo'),
    ('A ver es que yo también vengo', 'Nuño'),
    ('Te tocaba salir y no has llegado', 'Memo'),
    ('Pues al principio sí que hacíamos', 'Nuño'),
    ('Qué se sintió después de haber completado', 'Memo'),
    ('A mí la emoción que me acuerdo', 'Nuño'),
    ('Por qué México', 'Memo'),
    ('Porque yo estaba aquí Álvaro', 'Nuño'),
    ('Cuando empiezan tú dijiste', 'Memo'),
    ('Totalmente', 'Nuño'),
    ('tener capitanes y por un lado', 'Memo'),
    ('Ese era mi objetivo', 'Nuño'),
    ('Te costó tomar esa decisión', 'Memo'),
    ('Sí fueron o sea', 'Nuño'),
    ('Creo que ese es un miedo', 'Memo'),
    ('No y sobre todo cuando lo dejé', 'Nuño'),
    ('Qué crees que hicieron diferente', 'Memo'),
    ('Pues yo creo que replicar', 'Nuño'),
    ('En comparación con otros países', 'Memo'),
    ('Sí o sea nosotros en comparación', 'Nuño'),
    ('Lo que España le tocó', 'Memo'),
    ('Sí Está siendo más rápido', 'Nuño'),
    ('Todos con pancartas', 'Memo'),
    ('Eso no pasa en otros países', 'Nuño'),
    ('Como bien han escuchado en los episodios', 'PATROCINIO'),
    ('Algo que creo que también es importante regresarnos', 'Memo'),
    ('Sí o sea luego esos temas operacionales', 'Nuño'),
    ('Justo si eres atleta y te tocaba', 'Memo'),
    ('El tema de los baños', 'Nuño'),
    ('Curiosamente ese es', 'Memo'),
    ('Eso a ver según ha ido creciendo', 'Nuño'),
    ('Algo que me ha platicado mucho Alan', 'Memo'),
    ('Pues muchas veces se', 'Nuño'),
    ('Qué es lo más costoso', 'Memo'),
    ('62000 atletas', 'Nuño'),
    ('De 2400 a 62000', 'Memo'),
    ('No es crecer el equipo', 'Nuño'),
    ('Y también el poder el que tenga', 'Memo'),
    ('Sí En un día de evento En un', 'Nuño'),
    ('En un día de evento En un día de evento sí', 'Memo'),
    ('En un día de evento sí O sea', 'Nuño'),
    ('Ya veo de dónde vienen', 'Memo'),
    ('Si eres un atleta híbrido', 'PROMO'),
    ('Oye pues creo que también', 'Memo'),
    ('Bueno empezando en Monterrey', 'Nuño'),
    ('Creo que algo muy importante de Hyrox', 'Memo'),
    ('Sí había era un poco irregular', 'Nuño'),
    ('Es bueno qué bueno saberlo', 'Memo'),
    ('No o sea la idea en Puebla', 'Nuño'),
    ('Claro También algo que quisiera aprovechar', 'Memo'),
    ('Sí sí cien por cien', 'Nuño'),
    ('Sí y yo que he competido', 'Memo'),
    ('Y los plátanos por ejemplo', 'Nuño'),
    ('Qué podemos esperar de la siguiente', 'Memo'),
    ('Pues muchas mejoras', 'Nuño'),
    ('Si él compite', 'Memo'),
    ('Sí justo Y luego también', 'Nuño'),
    ('Y cómo ves el futuro', 'Memo'),
    ('Pues eh creo que queda mucho', 'Nuño'),
    ('Justamente ahorita que estaba viendo', 'Memo'),
    ('Pues estamos calculando', 'Nuño'),
    ('Y mucha gente de fuera', 'Memo'),
    ('No es que no sé o sea no tengo', 'Nuño'),
    ('Van a cambiar el layout', 'Memo'),
    ('No es que por el espacio', 'Nuño'),
    ('Sí es el único', 'Memo'),
    ('Con centímetros', 'Nuño'),
    ('Qué bueno escuchar eso', 'Memo'),
    ('Sí es que o sea si lo piensas', 'Nuño'),
    ('Ya hasta me emocioné', 'Memo'),
    ('Estamos analizando', 'Nuño'),
    ('Algún spoiler', 'Memo'),
    ('Por ahora no', 'Nuño'),
    ('Me encanta Qué opinas', 'Memo'),
    ('Todo va a sumar', 'Nuño'),
    ('Sin duda Sin duda', 'Memo'),
    ('Así es y un tema también', 'Nuño'),
    ('Primeros auxilios Sí', 'Memo'),
    ('Sí primeros auxilios', 'Nuño'),
    ('Por último me gustaría', 'Memo'),
    ('Uff', 'Nuño'),
    ('Hablando de esos errores', 'Memo'),
    ('O sea cagada épica', 'Nuño'),
    ('De la misma forma me pasa', 'Memo'),
    ('Por ahora pocas', 'Nuño'),
    ('Muy bien', 'Memo'),
    ('Eso vamos a tener', 'Nuño'),
    ('Ya los probaremos', 'Memo'),
    ('Los van a notar bien', 'Nuño'),
    ('Aprovechan esa parte', 'Memo'),
    ('O sea realmente y la gente', 'Nuño'),
    ('Claro y ese creo', 'Memo'),
    ('Y luego también es física', 'Nuño'),
    ('Con razón en Cancún', 'Memo'),
    ('Sí pues ahí en Cancún', 'Nuño'),
    ('No no tener que poner', 'Memo'),
    ('Uf', 'Nuño'),
    ('Me encanta Nuño', 'Memo'),
    ('Ahí nos vemos', 'Nuño'),
    ('Voy no vamos los dos', 'Memo'),
    ('A darle', 'Nuño'),
    ('Muchas gracias Nuño', 'Memo'),
    ('Gracias a ti', 'Nuño'),
]

CORRECCIONES = [
    (r'\bAlan Benavid\b', 'Alan Benabib'), (r'\bAsdeportes\b', 'Asdeporte'),
    (r'\bque es Mo y\b', 'que es Moritz y'), (r'\bCristian\b', 'Christian'),
    (r'\bGran Palais\b', 'Grand Palais'), (r'\bLaxbo, Guadalajara\b', 'Expo Guadalajara'),
    (r'\brockstones\b', 'roxzones'), (r'\breduzo\b', 'reduces'), (r'\bpatocinio\b', 'patrocinio'),
    (r'\bcunclillas\b', 'cuclillas'), (r'\btopezarme\b', 'tropezarme'), (r'echando por base', 'echando porras'),
    (r'\bdoler, doler crece\b', 'duele crecer'), (r'\bparque fundidora\b', 'Parque Fundidora'),
    (r'\bcapitanes\b', 'Capitanes'), (r'Hyrox, (Puebla|Tokio|Cape Town)', r'Hyrox \1'),
    (r'\b10\.30\b', '10:30'), (r'2\.500\.2700', '2,500, 2,700'), (r'\bVenue\b', 'venue'),
    (r'\bWaves\b', 'waves'), (r'\bInfoPoints\b', 'info points'), (r'\bYoung Stars\b', 'Youngstars'),
    (r'\bvídeo\b', 'video'), (r'\bdel,\s+como de las cuadras', 'como de las cuadras'),
    (r'(\d{1,3})\.(\d{3})\b', r'\1,\2'),
    (r'(?<!\.)\.(?!\.)\s+(?=[a-záéíóúñ])', ' '),          # punto suelto de Whisper antes de minúscula
    (r'^Uff, No sé', 'Uff... no sé'), (r'Eso vamos a tener\. cambio', 'Eso vamos a tener: cambio'),        # 24.000 -> 24,000 (como se escribe en México)
]
MULETILLAS = {'eh', 'ehm', 'mmm', 'em'}

def norm(t):
    t = unicodedata.normalize('NFC', t.lower())
    return re.sub(r'[^\wáéíóúüñ]', '', t)

def mmss(s):
    s = max(0, int(s)); h, m, x = s // 3600, s % 3600 // 60, s % 60
    return '%d:%02d:%02d' % (h, m, x) if h else '%d:%02d' % (m, x)

def main():
    ws = json.load(open(sys.argv[1]))['words']
    toks = [norm(w['text']) for w in ws]
    # inicio y fin de la plática
    i0 = next(i for i, t in enumerate(toks) if t == 'bienvenidos')
    # índices de cada turno
    pos, cortes = i0, []
    for frase, quien in TURNOS:
        objetivo = [norm(x) for x in frase.split()]
        objetivo = [x for x in objetivo if x]
        j = pos
        while j < len(toks):
            k, n = j, 0
            while n < len(objetivo) and k < len(toks):
                if not toks[k]: k += 1; continue
                if toks[k] != objetivo[n]: break
                k += 1; n += 1
            if n == len(objetivo): break
            j += 1
        else:
            sys.exit('No encontré el turno: %r (después de %s)' % (frase, mmss(ws[pos]['start'] - OFFSET)))
        cortes.append((j, quien)); pos = j + 1
    # fin: después de "Gracias a ti"
    fin = cortes[-1][0] + 3
    salida, anterior = [], None
    for n, (j, quien) in enumerate(cortes):
        k = cortes[n + 1][0] if n + 1 < len(cortes) else fin
        palabras = ws[j:k]
        if quien == 'PATROCINIO':
            salida.append('[%s] *Mensaje del patrocinador del podcast, Good Express.*' % mmss(palabras[0]['start'] - OFFSET)); anterior = None; continue
        if quien == 'PROMO':
            continue
        # párrafos de unas 110 palabras, cortados en un punto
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
            for a, b in CORRECCIONES: texto = re.sub(a, b, texto)
            texto = texto[:1].upper() + texto[1:]
            nombre = ('**%s:** ' % quien) if (p_i == 0 and quien != anterior) or p_i == 0 else ''
            salida.append('[%s] %s%s' % (mmss(p[0]['start'] - OFFSET), nombre, texto))
        anterior = quien
    open(sys.argv[2], 'w', encoding='utf-8').write('\n\n'.join(salida) + '\n')
    print('turnos: %d, párrafos: %d, palabras: %d' % (len(cortes), len(salida), sum(len(s.split()) for s in salida)))

if __name__ == '__main__':
    main()
