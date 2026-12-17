"""Arma paginas/polo-travel-workouts.html: la semana de viaje de Polo.

Sale de su semana del 23 al 29 de noviembre de 2026 en CoachRX y del doc "Polo · Semana de viaje".
Tres versiones según el equipo.

Los videos son los mismos que Memo tiene guardados en la biblioteca de ejercicios de CoachRX
(Index → Exercises; se copió el link de YouTube de cada uno). Si un ejercicio no existe en CoachRX
con ese nombre, se usa el video del mismo movimiento y la página lo dice ("Video: …").

Para cambiar algo: editar los datos de abajo y correr
    python3 herramientas/viaje/polo.py && python3 construir.py
"""
import html, os

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SALIDA = os.path.join(RAIZ, 'paginas', 'polo-travel-workouts.html')

# Biblioteca de CoachRX: nombre del ejercicio → id de YouTube (y segundo de inicio, o vertical)
VIDEOS = {
    'Dumbbell Bulgarian Split Squat': 'MGh5po3i5cE',
    'Bulgarian Split Squat': '7Aqeb8UHl4k',
    'Squat Jumps': 'YGGq0AE5Uyc',
    'Cyclist Goblet Squat': 'TysYZ7rKhpM',
    'Dumbbell Hamstring Curl': 'I_76ClIR8z8',
    'Slider Leg Curl': 'kkkTfzi2gj4',
    'Side Lying Leg Raises': 'zrZuHi7EeWs',
    'Copenhagen Adduction Isometric Hold Knee Supported': 'CYx36X2yHjc',
    'Incline Dumbbell Curl': 'aG7CXiKxepw',
    'Dumbbell Curl': 'l1tXK8CzxB4',
    'Dumbbell Skull Crushers': 'jO2Jl9eZpXk',
    'Dumbbell Bench Press': 'ZaDlbm8E8Tg',
    'Dumbbell Floor Press': 'jjlekYs1cfQ',
    'Plyometric Push-Up': 'GNVQos5I0qk',
    'Bent Over Dumbbell Row': 'aVH_cG4UISc',
    'Strict Pull-Up': 'jgFel4wZl3I',
    'Arnold Dumbbell Press': 'hHmFzFaSn7U',
    'Kneeling Dumbbell 3 Point Row': 't4cgf40FNIM',
    'Single Arm Bent Over Dumbbell Row': '_LJQDmOcTbE',
    'Prone T on Bench': 'qZ9HUW7RZC4',
    'Bent Over Lateral Raise': 'wTwRHd52Yrk',
    'Incline Dumbbell Y Raise': '6ypV9s2KwtU',
    'Prone I Raise': '8NZ-jnfZdEU',
    'Prone T Raise': 'yejKRcxeH90',
    'Prone Y Raise': 'w1AWGKubE5U',
    'Dumbbell Single Leg Romanian Deadlift': 'pJewPISyHjw',
    'Single Leg Romanian Deadlift': 'plcU3-k6fao',
    'Broad Jumps': 'vPQv1gmrfUo',
    'Dumbbell Romanian Deadlift': '6USOovx8pYI',
    'Incline Dumbbell Bench Press': 'jMQA3XtJSgo',
    'Deficit Push-Up': 'nLnrNuQFlao',
    'Dumbbell Pullover': 'CSkSflHdC3A',
    'Side Lying Incline Dumbbell Lateral Raise': ('_l1DaliXFTQ', 0, True),   # Short (vertical)
    'Dumbbell Lateral Raise': '8aUc9snLOxU',
    'Dumbbell Overhead Tricep Extension': 'a9oPnZReIRE',
    'Incline Dumbbell Hammer Curl': '1Z6XiaBxwHQ',
    'Dumbbell Hammer Curl': 'RIEMoYL_h1Y',
    'Dumbbell Reverse Lunge from Riser': 'bwzHxx3Aorc',
    'Reverse Nordic Curls Band Assisted': '-yf6BI9d4Us',
    'Bodyweight Bicep Curl': ('vByJfI8acOw', 71),
    'Backpack Bicep Curls': 'dKqtGGScQhQ',
    'Tricep Extension on Fixed Bar': '2Dzi35OV7gw',
    'Feet Elevated Push-Up': 'yvBlNJCvTOI',
    'Inverted Row on Smith Machine': ('jzP9LuI3icE', 23),
    'Pike Push-up': 'kh5BFOxXnEQ',
    'Single Arm Ring Row': 'MwoVNtRlrfc',
    'Supinated Ring Row': 'M52o9ys7jU4',
    'Single Leg Hip Thrust': 'vYHqQmurSUk',
    'Diamond Push-Ups': 'XtU2VQVuLYs',
    'Single Leg Triple Jump': 'rMM9BKNP74A',
    'Pogo Jumps': ('iU-TKr4YesM', 12),
    'Shoulders Elevated Single Leg Hip Thrust': 'b8lu0MK34uA',
    # Versiones cortas y otros workouts
    'Jump Lunge': 'BR1A8T9SjIU',
    'Alternating Dumbbell Snatch': 'Gpw5TLxtF1A',
    'Dumbbell Deadlift': 'zfuc5ynsTlc',
    'Burpee Broad Jump': 'q7FF-rVgSa0',
    'Lateral Burpee Over Dumbbell': 'ZxFVFxMn6GY',
    'Dumbbell Clean': 'F6-7W1WaT4k',
    'Dumbbell Thruster': 'sLIswEpOHng',
    'Dumbbell Overhead Walking Lunge': 'Q1UiU4LKrNQ',
    'Row': 'AiRsxDVbymw',
    'Deadlift': 'TN3DHmd1Fe8',
    'Double Unders': 'RoDMjAJiICM',
    'Single Unders': 'FDwiTmxE_Qo',
    'Bench Press': 'ejI1Nlsul9k',
}

def ej(l, n, s, rpe, d, nota='', video=None, alt=(), despues=''):
    """l: letra · n: ejercicio · s: series × reps · rpe · d: descanso · video: nombre en CoachRX si es otro
    · alt: [(texto del botón, ejercicio en CoachRX)] · despues: letra del ejercicio al que sigue"""
    return dict(l=l, n=n, s=s, rpe=rpe, d=d, nota=nota, video=video or n, alt=list(alt), despues=despues)

ITY = ej('Cal.', 'Prone ITY Raise', '3 × 30 (10 I, 10 T, 10 Y)', '', '1 min',
         'Calentamiento. Boca abajo en el piso: 10 reps de cada letra, con pausa arriba.',
         video='Prone I Raise', alt=[('Video de la T', 'Prone T Raise'), ('Video de la Y', 'Prone Y Raise')])
JUMP = lambda a: ej('', 'Squat Jumps', '3 × 3', '5', '30-60 s',
                    'Al terminar los 3 sets de %s. Saltos muy rápidos y explosivos, no deben acumular fatiga.' % a, despues=a)
PLYO = lambda a, extra='': ej('', 'Plyometric Push-Up', '3 × 3', '5', '30-60 s',
                              'Al terminar los 3 sets de %s%s. Empuja tan fuerte que las manos despeguen del piso.' % (a, extra), despues=a)
BROAD = lambda extra='': ej('', 'Broad Jumps', '3 × 3', '5', '30-60 s',
                            'Al terminar los 3 sets de A%s. Salto largo con los dos pies, cae suave y camina de regreso. Sin espacio, haz Squat Jumps.' % extra, despues='A')
FALLO = 'Último set al fallo; apúntame las reps.'

AMRAP = 'AMRAP: todas las rondas y repeticiones posibles en el tiempo estipulado, en el orden de los ejercicios.'
POCO_PESO = 'Si tienes poco peso, puedes hacer más reps para llegar al RPE en cada ejercicio.'
CORTAS = {
    'martes': ('AMRAP 20 min', [
        ej('1', 'Cyclist Goblet Squat', '15-20 reps', '9', ''),
        ej('2', 'Squat Jumps', '5 reps', '', '', 'Brinca lo más alto que puedas en cada rep.'),
        ej('3', 'Dumbbell Romanian Deadlift', '15-20 reps', '9', ''),
        ej('4', 'Jump Lunge', '10 reps alternando piernas', '', ''),
    ]),
    'jueves': ('AMRAP 20 min', [
        ej('1', 'Dumbbell Bench Press', '12-15 reps', '9', ''),
        ej('2', 'Plyometric Push-Up', '5 reps', '', ''),
        ej('3', 'Bent Over Dumbbell Row', '15-20 reps', '9', ''),
        ej('4', 'Alternating Dumbbell Snatch', '12 reps alternando brazos', '8', ''),
    ]),
    'viernes': ('AMRAP 25 min', [
        ej('1', 'Dumbbell Deadlift', '15-20 reps', '9', ''),
        ej('2', 'Incline Dumbbell Bench Press', '15-20 reps', '9', ''),
        ej('3', 'Dumbbell Pullover', '15-20 reps', '9', ''),
        ej('4', 'Dumbbell Lateral Raise', '15-20 reps', '9', ''),
        ej('5', 'Burpee Broad Jump', '5 reps', '', '', 'En cada salto, lo más lejos que puedas.'),
    ]),
}

# Otros workouts: (formato, título, equipo, [líneas del formato], ejercicios, nota)
OTROS = [
    ('For time · Time cap 16 min', 'Conditioning', 'Mancuernas', ['4 rondas de:'], [
        ej('1', 'Lateral Burpee Over Dumbbell', '12 reps', '', ''),
        ej('2', 'Dumbbell Clean', '12 reps', '', ''),
        ej('3', 'Lateral Burpee Over Dumbbell', '12 reps', '', ''),
        ej('4', 'Dumbbell Thruster', '12 reps', '', ''),
    ], ''),
    ('3 rondas for time · Time cap 15 min', 'Full Body Strength', 'Mancuernas, banco y barra de dominadas', ['3 rondas de:'], [
        ej('1', 'Dumbbell Overhead Walking Lunge', '25 m', '', ''),
        ej('2', 'Alternating Dumbbell Snatch', '20 reps alternando brazos', '', ''),
        ej('3', 'Pull-Ups', '20 reps', '', '', video='Strict Pull-Up'),
        ej('4', 'Dumbbell Bench Press', '20 reps', '', ''),
    ], 'Escoge el mismo peso para todos los ejercicios: uno que te permita hacer todas las reps de cada ejercicio en máximo 2 sets, en cada ronda.'),
    ('AMRAP 20 min', 'Full Body Strength + Conditioning', 'Remo o espacio para correr, barra o mancuernas y cuerda', [], [
        ej('1', 'Row', '300 m', '', '', 'O 300 m corriendo.'),
        ej('2', 'Deadlift', '10 reps', '', '', 'O Dumbbell Deadlift.', alt=[('Con mancuernas: Dumbbell Deadlift', 'Dumbbell Deadlift')]),
        ej('3', 'Double Unders', '50 reps', '', '', 'O 100 Single Unders.', alt=[('Single Unders', 'Single Unders')]),
    ], 'Escoge un peso con el que puedas sacar, con dificultad, las 10 repeticiones seguidas en todos los sets de deadlift sin perder técnica.'),
    ('10-9-8-7-6-5-4-3-2-1', 'Upper Body', 'Barra, banco de press y barra de dominadas', [], [
        ej('1', 'Bench Press', '10 a 1 reps', '', '', 'Con tu peso corporal en la barra.'),
        ej('2', 'Pull-Ups', '10 a 1 reps', '', '', video='Strict Pull-Up'),
    ], 'Completa el esquema de repeticiones de cada ejercicio: 10 Bench Press, 10 Pull-Ups, 9 Bench Press, 9 Pull-Ups… así hasta llegar a 1.'),
]

VERSIONES = [
    ('banco', 'Banco + mancuernas', 'Banco reclinable y mancuernas', 'Cada día tiene versión completa y versión corta: un AMRAP de 20-25 min.', [
        ('Martes', 'Lower Body', '~50 min', 'La sentadilla con barra se vuelve trabajo a una pierna con mancuernas.', [
            ej('A', 'Dumbbell Bulgarian Split Squat', '3 × 8-12 por pierna', '8', '2 min',
               'Pie de atrás sobre el banco plano. Intención de subir lo más rápido que puedas.'),
            JUMP('A'),
            ej('B', 'Cyclist Goblet Squat', '2 × 12-15', '8-9', '2 min', 'Talones sobre un disco. Sustituye la extensión de pierna.'),
            ej('C', 'Dumbbell Hamstring Curl', '3 × 12-15', '8', '1-2 min',
               'Boca abajo en el banco con una mancuerna entre los pies. Si no te acomoda, Slider Leg Curl.',
               alt=[('Alternativa: Slider Leg Curl', 'Slider Leg Curl')]),
            ej('D1', 'Side Lying Leg Raises', '2 × 15-20 por pierna', '8', 'Pasa a D2',
               'Acostado de lado, pausa de 2 segundos arriba. Si te sobran reps, una mancuerna sobre el muslo.'),
            ej('D2', 'Copenhagen Adduction Isometric Hold Knee Supported', '3 × 15-20 s por pierna', '8', '1-2 min', 'Rodilla sobre el banco.'),
            ej('E1', 'Incline Dumbbell Curl', '3 × 12-15', '8-9', 'Pasa a E2',
               'Banco a 45° para E1 y E2, así no lo mueves entre ejercicios. Último set al fallo.'),
            ej('E2', 'Incline Dumbbell Skull Crusher', '3 × 12-15', '8-9', '1-2 min',
               'En el mismo banco a 45° (en el video es en banco plano). Último set al fallo.', video='Dumbbell Skull Crushers'),
        ]),
        ('Jueves', 'Upper Body', '~45 min', 'Banca con mancuernas y lagartijas explosivas en lugar de la barra; sin poleas, la espalda se trabaja con dos remos.', [
            ej('A1', 'Dumbbell Bench Press', '3 × 8-12', '8', 'Lo necesario'),
            PLYO('A1'),
            ej('A2', 'Bent Over Dumbbell Row', '3 × 8-12', '8', 'Entre sets de A1',
               'De pie con dos mancuernas, torso a 45° y codos pegados; así el banco se queda plano para A1. Si hay barra, Strict Pull-Up 3 × 7 como en casa.',
               alt=[('Si hay barra: Strict Pull-Up', 'Strict Pull-Up')]),
            ej('B', 'Arnold Dumbbell Press', '3 × 10-12', '8-9', '2-3 min'),
            ej('C', 'Kneeling Dumbbell 3 Point Row', '3 × 12-15 por brazo', '8-9', '2 min', 'Rodilla y mano en el banco; lleva el codo hacia la cadera.'),
            ej('D', 'Prone T on Bench', '2 × 15-18', '8-9', '1-2 min',
               'Boca abajo en el banco plano y mancuernas ligeras; abre los brazos en T. Sustituye el reverse pec dec.'),
            ej('E', 'Incline Dumbbell Y Raise', '4 × 12-15', '9', '1 min', 'Sube el banco a 30-45°, pecho apoyado.'),
        ]),
        ('Viernes', 'Full Body', '~50 min', 'El peso muerto con déficit se vuelve RDL a una pierna y saltos largos.', [
            ITY,
            ej('A', 'Dumbbell Single Leg Romanian Deadlift', '3 × 8-10 por pierna', '8', '2 min',
               'Mancuerna en la mano contraria a la pierna de apoyo, o una en cada mano. Cadera cuadrada al bajar.'),
            BROAD(),
            ej('B', 'Dumbbell Romanian Deadlift', '2 × 10-15', '8', '2 min'),
            ej('C', 'Incline Dumbbell Bench Press', '3 × 8-12', '8-9', '1-2 min'),
            ej('D', 'Dumbbell Pullover', '3 × 10-12', '8-9', '1-2 min',
               'Acostado en el banco plano, brazos casi estirados; baja hasta sentir el estiramiento del dorsal.'),
            ej('E', 'Side Lying Incline Dumbbell Lateral Raise', '3 × 15-18 por brazo', '8', '1 min',
               'De lado sobre el banco inclinado. Sustituye la lateral en polea.'),
            ej('F1', 'Dumbbell Overhead Tricep Extension', '3 × 12-15', '9', 'Pasa a F2',
               'De pie, una mancuerna con las dos manos; así el banco se queda inclinado para F2. ' + FALLO),
            ej('F2', 'Incline Dumbbell Hammer Curl', '3 × 12-15', '9', '1-2 min', FALLO),
        ]),
    ]),
    ('mancuernas', 'Solo mancuernas', 'Sin banco ni poleas', '', [
        ('Martes', 'Lower Body', '~45 min', 'Sin banco, la sentadilla a una pierna se vuelve zancada hacia atrás con déficit y el femoral se trabaja deslizando una toalla.', [
            ej('A', 'Dumbbell Reverse Lunge from Riser', '3 × 8-12 por pierna', '8', '2 min',
               'Pie de adelante sobre un disco o escalón de 5-10 cm. Si hay algo firme a la altura de la rodilla, haz Dumbbell Bulgarian Split Squat.',
               alt=[('Alternativa: Dumbbell Bulgarian Split Squat', 'Dumbbell Bulgarian Split Squat')]),
            JUMP('A'),
            ej('B', 'Cyclist Goblet Squat', '2 × 12-15', '8-9', '2 min', 'Talones sobre un disco o un escalón. Sustituye la extensión de pierna.'),
            ej('C', 'Slider Leg Curl', '3 × 10-15', '8', '1-2 min',
               'Boca arriba, talones sobre una toalla en piso liso; sube la cadera y jala los talones hacia ti. Si te sobran reps, a una pierna. Si el piso del gym no resbala, hazlo en tu cuarto con calcetines.'),
            ej('D1', 'Side Lying Leg Raises', '2 × 15-20 por pierna', '8', 'Pasa a D2',
               'Acostado de lado, pausa de 2 segundos arriba. Si te sobran reps, una mancuerna sobre el muslo.'),
            ej('D2', 'Copenhagen Adduction Isometric Hold Knee Supported', '3 × 15-20 s por pierna', '8', '1-2 min',
               'Rodilla sobre una caja, una silla o la orilla de la cama.'),
            ej('E1', 'Dumbbell Curl', '3 × 12-15', '8-9', 'Pasa a E2', 'De pie, sin balanceo. Último set al fallo.'),
            ej('E2', 'Dumbbell Floor Skull Crusher', '3 × 12-15', '8-9', '1-2 min',
               'Acostado en el piso (en el video es en banco). Último set al fallo.', video='Dumbbell Skull Crushers'),
        ]),
        ('Jueves', 'Upper Body', '~45 min', 'La banca se hace en el piso y todo lo demás de pie o inclinado.', [
            ej('A1', 'Dumbbell Floor Press', '3 × 8-12', '8', 'Lo necesario',
               'Acostado en el piso, rodillas dobladas; los codos tocan el piso suave en cada rep.'),
            PLYO('A1'),
            ej('A2', 'Bent Over Dumbbell Row', '3 × 8-12', '8', 'Entre sets de A1',
               'Dos mancuernas, torso a 45° y espalda neutra. Si hay barra, Strict Pull-Up 3 × 7 como en casa.',
               alt=[('Si hay barra: Strict Pull-Up', 'Strict Pull-Up')]),
            ej('B', 'Arnold Dumbbell Press', '3 × 10-12', '8-9', '2-3 min', 'De pie.'),
            ej('C', 'Single Arm Bent Over Dumbbell Row', '3 × 12-15 por brazo', '8-9', '2 min',
               'Mano libre apoyada en un rack o en la rodilla; lleva el codo hacia la cadera.'),
            ej('D', 'Bent Over Lateral Raise', '2 × 15-18', '8-9', '1-2 min',
               'Torso casi paralelo al piso. Si se te carga la espalda baja, apoya la frente en un rack o una pared.'),
            ej('E', 'Prone Y Raise', '4 × 12-15', '9', '1 min',
               'Boca abajo en el piso, pulgares arriba y pausa de 2 segundos arriba. Si te sobran reps, mancuernas muy ligeras.'),
        ]),
        ('Viernes', 'Full Body', '~50 min', 'El press inclinado se vuelve lagartija con déficit sobre las mancuernas y el pullover se hace en el piso.', [
            ITY,
            ej('A', 'Dumbbell Single Leg Romanian Deadlift', '3 × 8-10 por pierna', '8', '2 min',
               'Mancuerna en la mano contraria a la pierna de apoyo, o una en cada mano. Cadera cuadrada al bajar.'),
            BROAD(),
            ej('B', 'Dumbbell Romanian Deadlift', '2 × 10-15', '8', '2 min'),
            ej('C', 'Deficit Push-Up', '3 × 10-20', '8-9', '1-2 min',
               'Manos sobre dos mancuernas hexagonales para bajar el pecho más abajo de las manos. Si te sobran reps, pies sobre un escalón.'),
            ej('D', 'Dumbbell Floor Pullover', '3 × 10-15', '8-9', '1-2 min',
               'Acostado en el piso (en el video es en banco), brazos casi estirados; baja la mancuerna detrás de la cabeza hasta casi tocar el piso.',
               video='Dumbbell Pullover'),
            ej('E', 'Dumbbell Lateral Raise', '3 × 15-20', '8', '1 min', 'Sube hasta la altura del hombro, sin balanceo.'),
            ej('F1', 'Dumbbell Overhead Tricep Extension', '3 × 12-15', '9', 'Pasa a F2', 'De pie, una mancuerna con las dos manos. ' + FALLO),
            ej('F2', 'Dumbbell Hammer Curl', '3 × 12-15', '9', '1-2 min', FALLO),
        ]),
    ]),
    ('peso-corporal', 'Peso corporal', 'Cuarto de hotel o parque',
     'Necesitas una cama o silla firme, el marco de una puerta, una mesa firme y una toalla. Una mochila con ropa o botellas sirve para agregar peso.', [
        ('Martes', 'Lower Body', '~40 min', 'Sin peso, el esfuerzo sale de las reps, de bajar en 3 segundos y de trabajar una pierna a la vez.', [
            ej('A', 'Bulgarian Split Squat', '3 × 12-20 por pierna', '8', '1-2 min',
               'Pie de atrás en la cama o una silla; baja en 3 segundos. Si llegas a 20 lejos del RPE, haz pausa de 2 segundos abajo o carga la mochila.'),
            JUMP('A'),
            ej('B', 'Reverse Nordic', '2 × 8-12', '8', '2 min',
               'De rodillas sobre una almohada, cuerpo recto de rodillas a cabeza; inclínate hacia atrás solo hasta donde controles el regreso. Sin banda, el rango es más corto que en el video.',
               video='Reverse Nordic Curls Band Assisted'),
            ej('C', 'Slider Leg Curl', '3 × 8-15', '8', '1-2 min',
               'Boca arriba, talones sobre una toalla o en calcetines sobre piso liso; sube la cadera y jala los talones hacia ti. Si te sobran reps, a una pierna.'),
            ej('D1', 'Side Lying Leg Raises', '2 × 20-25 por pierna', '8', 'Pasa a D2', 'Acostado de lado, pausa de 2 segundos arriba.'),
            ej('D2', 'Copenhagen Adduction Isometric Hold Knee Supported', '3 × 15-20 s por pierna', '8', '1-2 min',
               'Rodilla sobre la orilla de la cama o una silla.'),
            ej('E1', 'Bodyweight Bicep Curl', '3 × 12-20', '8-9', 'Pasa a E2',
               'Como en el video, pero bajo una mesa firme: tómala de la orilla con las palmas hacia ti y el cuerpo recto, y dobla los codos para llevar la frente a la mesa sin mover los hombros. Antes revisa que la mesa aguante tu peso. Si hay barra en el gym o en un parque, hazlo en la barra. Con mochila, Backpack Bicep Curls. Último set al fallo.',
               alt=[('Con mochila: Backpack Bicep Curls', 'Backpack Bicep Curls')]),
            ej('E2', 'Bodyweight Tricep Extension', '3 × 10-15', '8-9', '1-2 min',
               'Como en el video, pero con las manos en la orilla de un escritorio firme y el cuerpo recto; dobla los codos para llevar la frente hacia las manos y regresa empujando con el tríceps. Si hay barra en el gym, hazlo en la barra. Último set al fallo.',
               video='Tricep Extension on Fixed Bar'),
        ]),
        ('Jueves', 'Upper Body', '~40 min', 'Lagartijas con los pies elevados en lugar de la banca, y remos con una mesa o el marco de la puerta en lugar de las dominadas y la polea.', [
            ej('A1', 'Feet Elevated Push-Up', '3 × 10-20', '8', 'Lo necesario', 'Pies en la cama o una silla; baja en 3 segundos.'),
            PLYO('A1', ', en el piso'),
            ej('A2', 'Inverted Row', '3 × 8-15', '8', 'Entre sets de A1',
               'Acostado bajo una mesa firme, tomado de la orilla, cuerpo recto; sube el pecho a la mesa. Antes revisa que la mesa aguante tu peso. Sin mesa firme, jala con las dos manos del marco de la puerta. Si hay una barra en un parque, Strict Pull-Up 3 × 7.',
               video='Inverted Row on Smith Machine', alt=[('Si hay barra: Strict Pull-Up', 'Strict Pull-Up')]),
            ej('B', 'Pike Push-up', '3 × 8-12', '8-9', '2 min',
               'Cadera arriba en V invertida y baja la cabeza entre las manos. Si te sobran reps, pies sobre la cama.'),
            ej('C', 'Single Arm Door Frame Row', '3 × 12-15 por brazo', '8-9', '1-2 min',
               'Toma el marco de la puerta con una mano, pies cerca de la puerta y cuerpo recto inclinado hacia atrás; jala el codo hacia la cadera con pausa de 1 segundo.',
               video='Single Arm Ring Row'),
            ej('D', 'Prone T Raise', '2 × 15-20', '8-9', '1 min',
               'Boca abajo en el piso, pausa de 2 segundos arriba. Si te sobran reps, una botella de agua en cada mano.'),
            ej('E', 'Prone Y Raise', '4 × 12-15', '9', '1 min',
               'Boca abajo en el piso, pulgares arriba y pausa de 2 segundos arriba. Si te sobran reps, una botella de agua en cada mano.'),
        ]),
        ('Viernes', 'Full Body', '~45 min', 'La bisagra de cadera se hace a una pierna y con pausas, y los brazos con lagartijas cerradas y curl bajo la mesa.', [
            ITY,
            ej('A', 'Shoulders Elevated Single Leg Hip Thrust', '3 × 12-20 por pierna', '8', '1-2 min',
               'Hombros en la orilla de la cama o el sofá, pausa de 2 segundos arriba.'),
            BROAD(', en un pasillo o afuera'),
            ej('B', 'Single Leg Romanian Deadlift', '2 × 10-15 por pierna', '8', '1-2 min',
               'Baja en 3 segundos y haz pausa abajo. Si te sobran reps, la mochila en la mano contraria a la pierna de apoyo.'),
            ej('C', 'Deficit Push-Up', '3 × 10-20', '8-9', '1-2 min',
               'Manos sobre dos sillas o dos pilas de libros firmes, para bajar el pecho más abajo de las manos.'),
            ej('D', 'Supinated Inverted Row', '3 × 8-15', '8-9', '1-2 min',
               'Igual que el Inverted Row del jueves, con las palmas hacia ti. Sin mesa firme, Single Arm Door Frame Row.',
               video='Supinated Ring Row'),
            ej('E', 'Water Bottle Lateral Raise', '3 × 20-30', '8-9', '1 min',
               'Una botella de 1-1.5 L en cada mano, o la mochila con una mano.', video='Dumbbell Lateral Raise'),
            ej('F1', 'Diamond Push-Ups', '3 × 10-25', '9', 'Pasa a F2',
               'Manos juntas bajo el pecho, formando un diamante con los dedos. ' + FALLO),
            ej('F2', 'Bodyweight Bicep Curl', '3 × 12-20', '9', '1-2 min',
               'Igual que el martes: bajo una mesa firme o en una barra. ' + FALLO),
        ]),
    ]),
]

SEMANA = [
    ('Lun', 'Run', 'Training Peaks, afuera o en caminadora.', [
        ej('Cal.', 'Single Leg Triple Jump', '3 × 3 saltos por pierna', '', 'Antes del run')]),
    ('Mar', 'Lower Body', 'La de tu versión.', 'martes'),
    ('Mié', 'Bike', 'Training Peaks. Si no hay bici, mira abajo.', [
        ej('Cal.', 'Pogo Jumps', '5 × 10 s', '', '50 s', 'Rodillas firmes; despega del piso lo más rápido posible.')]),
    ('Jue', 'Upper Body', 'La de tu versión.', 'jueves'),
    ('Vie', 'Full Body', 'La de tu versión.', 'viernes'),
    ('Sáb', 'Bicicleta', '60 min de bici fácil.', None),
    ('Dom', 'Descanso', 'Si quieres, 20-30 min de bici o caminata muy fácil.', None),
]

# ---------- HTML ----------
e = lambda t: html.escape(str(t), quote=True)
PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l11-6.5z" fill="currentColor"/></svg>'

def video(nombre):
    v = VIDEOS[nombre]
    if isinstance(v, str): v = (v,)
    return v[0], (v[1] if len(v) > 1 else 0), (len(v) > 2 and v[2])

def atributos(nombre, propio):
    vid, t, vertical = video(nombre)
    a = ' data-yt="%s"' % vid
    if t: a += ' data-t="%d"' % t
    if vertical: a += ' data-vertical="1"'
    if nombre != propio: a += ' data-vn="%s"' % e(nombre)
    liga = 'https://youtu.be/%s%s' % (vid, '?t=%d' % t if t else '')
    return a, liga, vid

def caja(x, clave):
    a, liga, vid = atributos(x['video'], x['n'])
    chips = [x['s']]
    if x['rpe']: chips.append('RPE ' + x['rpe'])
    d = x['d']
    if d: chips.append(d if d.startswith(('Pasa', 'Entre', 'Antes')) else ('Descanso: lo necesario' if d == 'Lo necesario' else 'Descanso ' + d))
    letra = x['l'] or '+'
    sobre = '<span class="ej-sobre">Después de %s</span>' % e(x['despues']) if x['despues'] else ''
    alts = ''.join('<a class="ej-alt" href="https://youtu.be/%s"%s>%s %s</a>' % (
        video(n)[0], atributos(n, '')[0], PLAY, e(txt)) for txt, n in x['alt'])
    return ('<li class="ej%s" id="%s"><div class="ej-cab">'
            '<span class="ej-l%s">%s</span>'
            '<div class="ej-tit">%s<h4>%s</h4></div>'
            '<a class="ej-play" href="%s"%s aria-label="Ver el video de %s"><img src="https://i.ytimg.com/vi/%s/mqdefault.jpg" alt="" width="320" height="180" loading="lazy">%s</a>'
            '<div class="ej-det"><ul class="ej-presc">%s</ul>%s%s</div>'
            '</div><div class="ej-video" hidden></div></li>') % (
        ' despues' if x['despues'] else '', clave, ' chica' if len(letra) > 2 else '', e(letra), sobre, e(x['n']),
        liga, a, e(x['n']), vid, PLAY,
        ''.join('<li>%s</li>' % e(c) for c in chips),
        ('<p class="ej-nota">%s</p>' % e(x['nota'])) if x['nota'] else '',
        ('<div class="ej-alts">%s</div>' % alts) if alts else '')

def lista(ejercicios, clave):
    return '<ol class="ejercicios">%s</ol>' % ''.join(caja(x, '%s-%d' % (clave, i + 1)) for i, x in enumerate(ejercicios))

def formato(titulo, lineas):
    return '<div class="formato"><b>%s</b>%s</div>' % (e(titulo), ''.join('<p>%s</p>' % e(l) for l in lineas if l))

def dia(vclave, nombre, titulo, dur, intro, ejercicios):
    clave = '%s-%s' % (vclave, nombre.lower())
    n = len([x for x in ejercicios if not x['despues'] and x['l'] != 'Cal.'])
    corta = CORTAS.get(nombre.lower()) if vclave == 'banco' else None
    meta = '%s · %d ejercicios' % (dur, n) + (' · o corta: %s' % corta[0].split(' ', 1)[1] if corta else '')
    cuerpo = '<p class="dia-intro">%s</p>%s' % (e(intro), lista(ejercicios, clave))
    if corta:
        cuerpo = ('<div class="modo" role="group" aria-label="Duración">'
                  '<button type="button" data-modo="completa" aria-pressed="true">Completa<span>%s</span></button>'
                  '<button type="button" data-modo="corta" aria-pressed="false">Corta<span>%s</span></button></div>'
                  '<div class="modo-panel" data-modo="completa">%s</div>'
                  '<div class="modo-panel" data-modo="corta" hidden>%s%s</div>') % (
            e(dur), e(corta[0]), cuerpo, formato(corta[0], [AMRAP, POCO_PESO]), lista(corta[1], clave + '-corta'))
    return ('<details class="dia" data-dia="%s" id="%s"><summary><span class="dia-n">%s</span><span class="dia-t">%s</span>'
            '<span class="dia-m">%s</span></summary><div class="dia-cuerpo">%s</div></details>') % (
        nombre.lower(), clave, e(nombre), e(titulo), e(meta), cuerpo)

def otro(i, fmt, titulo, equipo, lineas, ejercicios, nota):
    clave = 'otro-%d' % (i + 1)
    return ('<details class="dia otro" id="%s"><summary><span class="dia-n">%s</span><span class="dia-t">%s</span>'
            '<span class="dia-m">%s</span></summary><div class="dia-cuerpo">%s%s</div></details>') % (
        clave, e(fmt), e(titulo), e(equipo), formato(fmt, lineas + [nota]), lista(ejercicios, clave))

def pagina():
    tabs = ''.join('<button type="button" role="tab" id="t-%s" aria-controls="v-%s" aria-selected="%s" data-v="%s"><b>%s</b><span>%s</span></button>' % (
        c, c, 'true' if i == 0 else 'false', c, e(t), e(sub)) for i, (c, t, sub, _, _) in enumerate(VERSIONES))
    paneles = ''.join('<div class="version%s" id="v-%s" role="tabpanel" aria-labelledby="t-%s" data-v="%s">%s%s</div>' % (
        ' activa' if i == 0 else '', c, c, c,
        ('<p class="version-nota">%s</p>' % e(nota)) if nota else '',
        ''.join(dia(c, *d) for d in dias)) for i, (c, t, sub, nota, dias) in enumerate(VERSIONES))
    semana = ''
    for corto, sesion, texto, extra in SEMANA:
        cuerpo = '<p>%s</p>' % e(texto)
        if isinstance(extra, str):
            cuerpo = '<p>%s <a class="abrir-dia" href="#workouts" data-abrir="%s">Abrir %s</a></p>' % (e(texto), extra, e(sesion))
        elif extra:
            cuerpo += '<ol class="ejercicios mini">%s</ol>' % ''.join(caja(x, 'semana-%s' % corto.lower()) for x in extra)
        semana += '<li%s><span class="anio">%s</span><div><h3>%s</h3>%s</div></li>' % (
            ' class="fuerza"' if isinstance(extra, str) else '', e(corto), e(sesion), cuerpo)

    return '''<!--
titulo: Workouts de viaje · Polo
og_titulo: Workouts de viaje
descripcion: La semana de entrenamiento de Polo para cuando sale de viaje: tres versiones según el equipo, con el video de cada ejercicio.
ruta: /polo-travel-workouts/
indexar: no
-->
<!-- Generada por herramientas/viaje/polo.py: no editar a mano -->
<section class="hero pagina viaje-hero">
  <div class="wrap">
    <span class="eyebrow etq">Polo · Run &amp; Lift</span>
    <h1 style="margin-top:12px">Workouts <span class="degradado">de viaje</span></h1>
  </div>
</section>

<section class="sep viaje" id="workouts">
  <div class="wrap viaje-wrap">
    <div class="cabeza"><div><span class="eyebrow">Workouts</span><h2>Elige tu <span class="degradado">versión</span></h2></div>
      <p class="lead">Según el equipo que haya. Si hay algo extra, como una barra de dominadas o una máquina de femoral, úsalo como en casa.</p></div>
    <div class="selector" role="tablist" aria-label="Versión según el equipo" data-viaje>%s</div>
    %s
  </div>
</section>

<section class="sep viaje" id="otros">
  <div class="wrap viaje-wrap">
    <div class="cabeza"><div><span class="eyebrow">Otros workouts</span><h2>Otros <span class="degradado">formatos</span></h2></div>
      <p class="lead">Cada uno dice qué equipo necesitas. For time: lo más rápido que puedas; el time cap es el tiempo máximo.</p></div>
    <div class="otros">%s</div>
  </div>
</section>

<section class="sep viaje" id="semana">
  <div class="wrap viaje-wrap">
    <div class="cabeza"><div><span class="eyebrow">Tu semana</span><h2>Los mismos días <span class="degradado">que en casa</span></h2></div>
      <p class="lead">Si el viaje empieza a media semana, arranca en el día que toque y sigue el orden.</p></div>
    <ol class="linea semana-viaje">%s</ol>
  </div>
</section>

<section class="sep viaje" id="reglas">
  <div class="wrap viaje-wrap">
    <div class="cabeza"><div><span class="eyebrow">Reglas del viaje</span><h2>Menos peso, <span class="degradado">mismo esfuerzo</span></h2></div>
      <p class="lead">En viaje el objetivo es mantener tu fuerza y tu músculo, y eso sale del esfuerzo de cada serie, no del peso.</p></div>
    <div class="reglas">
      <div class="caja"><h3>Con menos peso</h3><ol>
        <li><b>Calienta:</b> 5 min de cardio suave y 2 series ligeras del primer ejercicio.</li>
        <li><b>Llega al RPE de cada ejercicio.</b> RPE 8 = te quedan 2 reps; RPE 9 = te queda 1.</li>
        <li><b>Si pasas el tope del rango lejos del RPE:</b> baja en 3 segundos con 1 segundo de pausa abajo. Si aún te sobra, suma reps hasta llegar al RPE, máximo 25-30.</li>
        <li><b>Saltos y lagartijas explosivas, nunca cansado:</b> pocas reps, lo más rápido que puedas y descanso completo.</li>
        <li><b>Apúntame en CoachRX</b> qué versión hiciste, el peso de las mancuernas y las reps del último set.</li>
      </ol></div>
      <div class="caja"><h3>Si no hay bici</h3><ul>
        <li>Cámbiala por cardio de bajo impacto con el mismo tiempo e intensidad: elíptica, remo, escaladora o caminadora con 8-12 %% de inclinación.</li>
        <li>Sin gym: caminata rápida, mejor con subidas. El sábado, 45-60 min.</li>
        <li>Guíate por el RPE o la frecuencia cardiaca de Training Peaks, no por los watts.</li>
        <li>No la cambies por otro run: en tu semana corres un solo día.</li>
      </ul></div>
      <div class="caja"><h3>Si el viaje es corto</h3><ul>
        <li><b>1 día:</b> Full Body.</li>
        <li><b>2 días:</b> Lower Body y Upper Body.</li>
        <li><b>3 días:</b> las tres, con al menos un día entre Lower Body y Full Body.</li>
        <li>Si llegas cansado del vuelo o dormiste mal, quita un set a cada ejercicio y deja igual el RPE.</li>
      </ul></div>
    </div>
  </div>
</section>
''' % (tabs, paneles, ''.join(otro(i, *o) for i, o in enumerate(OTROS)), semana)

if __name__ == '__main__':
    open(SALIDA, 'w', encoding='utf-8').write(pagina())
    total = sum(len(d[4]) for v in VERSIONES for d in v[4]) + sum(len(c[1]) for c in CORTAS.values()) + sum(len(o[4]) for o in OTROS)
    print('Listo: %s (%d cajas de ejercicio)' % (os.path.relpath(SALIDA, RAIZ), total))
