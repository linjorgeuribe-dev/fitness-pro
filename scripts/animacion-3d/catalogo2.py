"""Tanda 2: movimiento 3D de cada ejercicio, por identificador. OMITE2 guarda los que se quedan en 2D y su motivo."""
ABAJO = (0, 0, -1)
LATERAL = dict(acc='arco', d0=(.14, -.04, -1), d1=(1, -.16, -.02), pul=((0, -1, 0), (0, -1, 0)), polo=((.2, 1, 0), (0, 1, .35)), r=(.985, .965), alza=(0, 7), cam='frente')
FRENTE = dict(acc='arco', d0=(.0, -.17, -1), d1=(0, -1, .06), pul=((-1, 0, 0), (-1, 0, 0)), polo=((.5, 1, 0), (.8, 0, -.6)), r=(.985, .97), alza=(0, 6), cam='lado-frente')
ARRIBA = dict(d1=(0, -.05, 1), via=(0, -1, .06), polo=((.5, 1, 0), (.8, -.5, 0)), alza=(0, 20))
APERTURA = dict(post='banco', acc='arco', cam='banco', eq='mancuernas', d0=(-.18, -.05, 1), d1=(1, -.10, -.06), pul=((0, 1, 0), (0, 1, 0)), polo=((1, -.2, 0), (0, -.3, -1)), r=(.965, .90))
POST = dict(acc='arco', eq='mancuernas', d0=(-.05, -.05, -1), d1=(1, -.22, -.04), pul=((0, -1, 0), (0, -1, 0)), polo=((1, .2, 0), (0, .5, 1)), r=(.96, .94), cam='atras')
JALON = dict(post='jalon', acc='lin', eq='polea', polea=[(0, -.16, 2.22)], w=.44, lat=True, g0=(.44, -.13, .52), g1=(.44, -.185, -.02), f0=(0, .10, 1), f1=(0, .12, 1), tipo=0, polo=((.8, -.3, -1), (.75, .15, -1)), alza=(16, -3), cam='atras')
REMO = dict(post='remo-sent', acc='lin', eq='polea', polea=[(0, -1.05, .60)], w=.05, g0=(.055, -.575, -.10), g1=(.055, -.13, -.345), f0=(0, -1, -.1), f1=(0, -1, .02), tipo=1, polo=((.5, .3, -1), (.45, .6, -.8)), cam='atras-lado')
MENTON = dict(post='de-pie', acc='lin', w=.17, g0=(.17, -.135, -.565), g1=(.17, -.16, -.085), f0=(0, -.05, -1), f1=(-.35, -.10, -.75), tipo=0, polo=((.8, .4, 0), (1, .05, .75)), alza=(0, 8), cam='frente', ex=(1, 1.4, 1))
EMPUJE = dict(post='de-pie', acc='codo', eq='polea', incl=9, polea=[(0, -.56, 1.98)], br=(0, .02, -1), d0=(0, -.86, .50), d1=(0, -.16, -1), tipo=(0, 0), gw=.17, w=.17, cam='lado-frente')
PATADA = dict(post='bisagra', incl=76, acc='codo', eq='mancuernas', br=(.05, 1, .10), d0=(0, -.12, -1), d1=(.02, 1, .02), tipo=(1, 1), cam='lado-atras')
INCL = dict(post='banco', ang=50, acc='codo', eq='mancuernas', br=(.10, .10, -1), br1=(.08, -.02, -1), d0=(.10, -.12, -1), d1=(.04, -.74, .68), tipo=(1, 2), cam='banco')
CRUCE = dict(post='zanc-fija', acc='arco', eq='polea', d0=(1, .10, .22), d1=(.02, -.80, -.62), pul=((0, .15, 1), (0, -.62, .8)), polo=((0, 1, -.6), (1, .4, 0)), r=(.94, .95), polea=[(1.02, .10, 2.02), (-1.02, .10, 2.02)], cam='frontal')
ROTA = dict(post='de-pie', acc='codo', una=True, br=(.05, -.05, -1), pul=((0, 0, 1), (0, 0, 1)), cam='frontal')
ENCOGE = dict(post='de-pie', acc='encogida', tipo=0, gw=.30, w=.30, dy=-.22, cam='atras')
ZANC = dict(post='pie', acc='zancada', cam='zancada')
BIS = dict(post='pie', acc='bisagra', cam='atras-lado')
FRO = dict(post='pie', acc='frontal', cam='frente', incl=26, prof=.49, pie=.20)
DOM = dict(post='colgado', acc='dominada', eq='nada', zb=2.24, w=.34, tipo=0, zmax=2.9, cam='colgado')
def m(b, **k): return {**b, **k}
MC = dict(eq='mancuernas'); BA = dict(eq='corta', gw=.20, w=.20)
RUSO = dict(post='de-pie', acc='militar', cam='frente', eq='rusas', alt=True, w=.33)
CFG = {
 # Jalones y dominadas
 'Wide-Grip_Lat_Pulldown': JALON, 'Wide-Grip_Pulldown_Behind_The_Neck': m(JALON, g1=(.44, .125, .075), polo=((.8, -.3, -1), (.8, 0, -1)), lean0=-10, lean=-13, cabeza=22, polea=[(0, .10, 2.22)], ex=(1, 1, 1)),
 'Close-Grip_Front_Lat_Pulldown': m(JALON, w=.17, lat=False, g0=(.17, -.13, .575), g1=(.17, -.20, -.05), polo=((.4, -.6, -1), (.5, -.1, -1))),
 'Underhand_Cable_Pulldowns': m(JALON, w=.19, lat=False, tipo=2, g0=(.19, -.13, .575), g1=(.19, -.19, -.07), polo=((.2, -.7, -1), (.25, .1, -1))),
 'V-Bar_Pulldown': m(JALON, eq='vbar', w=.065, lat=False, tipo=1, g0=(.065, -.13, .56), g1=(.065, -.215, -.08), polo=((.3, -.7, -1), (.5, .0, -1))),
 'One_Arm_Lat_Pulldown': m(JALON, una=True, lat=False, w=.2, tipo=(0, 1), g0=(.19, -.10, .575), g1=(.235, -.13, -.09), polo=((.4, -.6, -1), (.3, .3, -1)), polea=[(.19, -.16, 2.22)]),
 'Pullups': DOM, 'Chin-Up': m(DOM, w=.19, tipo=2, abre=.15, arr=(.17, -.13)), 'V-Bar_Pullup': m(DOM, eq='vbar', w=.065, tipo=1, abre=.4, arr=(.20, -.12), lean=(0, 20), cab=20),
 'Wide-Grip_Rear_Pull-Up': m(DOM, w=.44, nuca=True, arr=(-.105, -.09), lean=(0, -8)), 'Weighted_Pull_Ups': m(DOM, lastre=True, cam='atras-lado'), 'Band_Assisted_Pull-Up': m(DOM, liga=True, cam='atras-lado'), 'Mixed_Grip_Chin': m(DOM, w=.24, mixto=True, abre=.4, arr=(.16, -.14)),
 'Gironda_Sternum_Chins': m(DOM, w=.21, tipo=2, abre=.35, arr=(.27, .0), lean=(8, 46), cab=44, recto=True),
 # Remo, jalón recto, tríceps en polea, face pull
 'Seated_Cable_Rows': m(REMO, eq='vbar', w=.065, g0=(.065, -.565, -.10), g1=(.065, -.14, -.33)), 'Seated_One-arm_Cable_Pulley_Rows': m(REMO, una=True, w=.2, g0=(.19, -.565, -.10), g1=(.215, -.05, -.31), polea=[(.19, -1.05, .60)]),
 'Straight-Arm_Pulldown': dict(post='de-pie', acc='arco', eq='polea', incl=18, gw=.24, w=.24, d0=(0, -1, .42), d1=(0, -.02, -1), pul=((-1, 0, 0), (-1, 0, 0)), polo=((.8, .3, -.5), (.5, 1, 0)), r=(.95, .95), alza=(4, 0), polea=[(0, -1.02, 2.02)], cam='lado-frente'),
 'Rope_Straight-Arm_Pulldown': dict(post='de-pie', acc='arco', eq='cuerda', incl=18, gw=.12, w=.12, d0=(0, -1, .42), d1=(0, -.02, -1), pul=((0, .4, 1), (0, -1, 0)), polo=((.8, .3, -.5), (.5, 1, 0)), r=(.95, .95), alza=(4, 0), polea=[(0, -1.02, 2.02)], cam='lado-frente'),
 'Triceps_Pushdown': EMPUJE, 'Reverse_Grip_Triceps_Pushdown': m(EMPUJE, tipo=(2, 2)), 'Triceps_Pushdown_-_Rope_Attachment': m(EMPUJE, eq='cuerda', tipo=(1, 1), gw=.10, w=.10), 'Triceps_Pushdown_-_V-Bar_Attachment': m(EMPUJE, tipo=(.35, .35), gw=.12, w=.12),
 'Cable_One_Arm_Tricep_Extension': m(EMPUJE, una=True, gw=None, polea=[(.2, -.56, 1.98)]),
 'Face_Pull': dict(post='de-pie', acc='lin', eq='cuerda', w=.1, incl=-4, polea=[(0, -1.15, 1.62)], g0=(.07, -.58, .06), g1=(.20, -.13, .13), f0=(0, -1, .05), f1=(-.15, -.75, .65), tipo=1, polo=((1, .1, -.5), (1, .15, -.05)), cam='lado-frente'),
 # Elevaciones
 'Side_Lateral_Raise': m(LATERAL, post='de-pie', **MC), 'Seated_Side_Lateral_Raise': m(LATERAL, post='sentado', **MC), 'Power_Partials': m(LATERAL, post='de-pie', d1=(.62, -.10, -1), **MC), 'One-Arm_Side_Laterals': m(LATERAL, post='de-pie', una=True, **MC),
 'Dumbbell_Raise': m(LATERAL, post='de-pie', pul=((-1, 0, 0), (0, -1, 0)), **MC) , 'Lateral_Raise_-_With_Bands': m(LATERAL, post='de-pie', eq='banda', polea=[(.17, -.05, .02), (-.17, -.05, .02)]), 'Cable_Seated_Lateral_Raise': m(LATERAL, post='sentado', eq='polea', cruza=True, polea=[(.92, .28, .13), (-.92, .28, .13)]),
 'Standing_Low-Pulley_Deltoid_Raise': m(LATERAL, post='de-pie', eq='polea', una=True, d0=(-.42, -.42, -1), polea=[(-.80, -.12, .13)], r=(.93, .965)),
 'Front_Dumbbell_Raise': m(FRENTE, post='de-pie', alt=True, **MC), 'Front_Two-Dumbbell_Raise': m(FRENTE, post='de-pie', **MC), 'Front_Plate_Raise': m(FRENTE, post='de-pie', eq='disco-f', gw=.20, w=.20, pul=((0, -1, 0), (0, 0, 1)), d0=(0, -.36, -1)),
 'Single_Dumbbell_Raise': m(FRENTE, post='de-pie', eq='mancuerna2', gw=.055, w=.055, pul=((0, -1, 0), (0, 0, 1)), d0=(0, -.26, -1), d1=(0, -1, .12)), 'Front_Cable_Raise': m(FRENTE, post='de-pie', eq='polea', una=True, polea=[(.20, .50, .13)]),
 'Standing_Dumbbell_Straight-Arm_Front_Delt_Raise_Above_Head': {**FRENTE, **ARRIBA, 'post': 'de-pie', **MC}, 'Standing_Front_Barbell_Raise_Over_Head': {**FRENTE, **ARRIBA, 'post': 'de-pie', **BA},
 # Remo al mentón y encogimientos
 'Upright_Barbell_Row': m(MENTON, eq='corta'), 'Upright_Cable_Row': m(MENTON, eq='polea', polea=[(0, -.40, .13)]), 'Smith_Machine_Upright_Row': m(MENTON, eq='smith', w=.24, g0=(.24, -.15, -.56), g1=(.24, -.15, -.11), ex=(1, 1, 1)), 'Standing_Dumbbell_Upright_Row': m(MENTON, w=.16, g0=(.16, -.15, -.56), g1=(.20, -.14, -.10), **MC),
 'Dumbbell_One-Arm_Upright_Row': m(MENTON, una=True, w=.16, g0=(.16, -.15, -.56), g1=(.20, -.14, -.10), **MC), 'Upright_Row_-_With_Bands': m(MENTON, eq='banda', polea=[(.15, -.05, .02), (-.15, -.05, .02)]),
 'Barbell_Shrug': m(ENCOGE, eq='barra'), 'Barbell_Shrug_Behind_The_Back': m(ENCOGE, eq='barra', dy=.32, cam='atras'), 'Smith_Machine_Behind_the_Back_Shrug': m(ENCOGE, eq='smith', dy=.32), 'Cable_Shrugs': m(ENCOGE, eq='polea', gw=.22, w=.22, polea=[(0, -.42, .13)]), 'Dumbbell_Shrug': m(ENCOGE, eq='mancuernas', gw=None, tipo=1, dy=-.02, sx=.14),
 # Aperturas y cruces
 'Dumbbell_Flyes': APERTURA, 'Incline_Dumbbell_Flyes': m(APERTURA, ang=32), 'Decline_Dumbbell_Flyes': m(APERTURA, ang=-16), 'Incline_Dumbbell_Flyes_-_With_A_Twist': m(APERTURA, ang=32, pul=((-.8, .6, 0), (0, 1, 0))), 'One-Arm_Flat_Bench_Dumbbell_Flye': m(APERTURA, una=True),
 'Flat_Bench_Cable_Flyes': m(APERTURA, eq='polea', polea=[(1.05, .46, .13), (-1.05, .46, .13)]), 'Incline_Cable_Flye': m(APERTURA, ang=32, eq='polea', polea=[(1.05, .40, .13), (-1.05, .40, .13)]),
 'Cable_Crossover': CRUCE, 'Low_Cable_Crossover': m(CRUCE, d0=(.62, .06, -1), d1=(.0, -1, .10), polea=[(1.02, .10, .13), (-1.02, .10, .13)], pul=((.75, 0, .6), (1, 0, .3)), polo=((.2, 1, 0), (1, .2, -.6)), incl=4), 'Single-Arm_Cable_Crossover': m(CRUCE, una=True, polea=[(1.02, .10, 2.02)]),
 'Cross_Over_-_With_Bands': m(CRUCE, eq='banda', d0=(1, .02, -.02), d1=(.02, -1, -.05), pul=((0, 0, 1), (0, 0, 1)), incl=6, polea=[(.03, 1.02, 1.42), (-.03, 1.02, 1.42)]),
 'Cable_Iron_Cross': dict(post='de-pie', acc='arco', eq='polea', d0=(1, -.05, .42), d1=(.20, -.10, -1), pul=((0, -1, 0), (0, -1, 0)), polo=((0, 1, -.3), (.3, 1, 0)), r=(.965, .97), alza=(12, 0), polea=[(1.10, 0, 2.02), (-1.10, 0, 2.02)], cam='frontal'),
 'Bent_Over_Dumbbell_Rear_Delt_Raise_With_Head_On_Bench': m(POST, post='bisagra', incl=78, frente=True), 'Seated_Bent-Over_Rear_Delt_Raise': m(POST, post='bisagra-sent'), 'Bent_Over_Low-Pulley_Side_Lateral': m(POST, post='bisagra', incl=76, una=True, eq='polea', d0=(-.35, -.05, -1), polea=[(-.85, -.30, .13)]),
 'Lying_Rear_Delt_Raise': m(POST, post='prono', ang=4, zp=.78), 'Dumbbell_Lying_Rear_Lateral_Raise': m(POST, post='prono', ang=15, zp=.72), 'Reverse_Flyes': m(POST, post='prono', ang=32, zp=.70, dp=.52),
 'Band_Pull_Apart': dict(post='de-pie', acc='arco', eq='liga-manos', d0=(0, -1, 0), d1=(1, -.08, -.02), pul=((-1, 0, 0), (0, -1, 0)), polo=((.7, .1, -.7), (0, 1, -.4)), r=(.97, .97), cam='frente'),
 'Back_Flyes_-_With_Bands': dict(post='de-pie', acc='arco', eq='banda', d0=(-.06, -1, 0), d1=(1, -.10, 0), pul=((0, 0, 1), (0, -.1, 1)), polo=((.8, .1, -.6), (0, 1, -.4)), r=(.97, .96), polea=[(.03, -1.10, 1.42), (-.03, -1.10, 1.42)], cam='atras'),
 'Cable_Rear_Delt_Fly': dict(post='de-pie', acc='arco', eq='polea', cruza=True, d0=(-.30, -1, .06), d1=(1, .02, -.02), pul=((0, 0, 1), (0, -.1, 1)), polo=((.8, .1, -.6), (0, 1, -.4)), r=(.95, .96), polea=[(.75, -1.0, 1.55), (-.75, -1.0, 1.55)], cam='atras'),
 # Rotaciones de hombro y curl alto en polea
 'Cable_Internal_Rotation': m(ROTA, eq='polea', polea=[(1.05, -.22, 1.05)], d0=(.90, -.45, 0), d1=(-.72, -.70, 0)), 'External_Rotation_with_Cable': m(ROTA, eq='polea', polea=[(-.95, -.28, 1.05)], d0=(-.72, -.70, 0), d1=(.86, -.50, 0)),
 'Internal_Rotation_with_Band': m(ROTA, eq='banda', polea=[(1.05, -.22, 1.05)], d0=(.90, -.45, 0), d1=(-.72, -.70, 0)), 'External_Rotation_with_Band': m(ROTA, eq='banda', polea=[(-.95, -.28, 1.05)], d0=(-.72, -.70, 0), d1=(.86, -.50, 0)),
 'High_Cable_Curls': dict(post='de-pie', acc='codo', eq='polea', br=(1, -.10, .03), d0=(1, -.10, .10), d1=(-.45, -.12, .90), pul=((0, 1, 0), (0, 1, 0)), pc=(0, 0, -1), hom=4, polea=[(1.15, -.10, 1.95), (-1.15, -.10, 1.95)], cam='frontal'),
 'Overhead_Cable_Curl': dict(post='de-pie', acc='codo', eq='polea', br=(1, -.10, .16), d0=(1, -.10, .16), d1=(-.45, -.12, .90), pul=((0, 1, 0), (0, 1, 0)), pc=(0, 0, -1), hom=6, polea=[(1.15, -.10, 2.05), (-1.15, -.10, 2.05)], cam='frontal'),
 # Curl inclinado, patada de tríceps y press alternado
 'Incline_Dumbbell_Curl': INCL, 'Alternate_Incline_Dumbbell_Curl': m(INCL, alt=True), 'Incline_Hammer_Curls': m(INCL, tipo=(1, 1)), 'Flexor_Incline_Dumbbell_Curls': m(INCL, tipo=(2, 2)), 'Incline_Inner_Biceps_Curl': m(INCL, tipo=(2, 2), d0=(.22, -.10, -1), d1=(.55, -.45, .62), br=(.14, .08, -1), br1=(.14, 0, -1)),
 'Tricep_Dumbbell_Kickback': PATADA, 'Standing_Bent-Over_Two-Arm_Dumbbell_Triceps_Extension': PATADA, 'Standing_Bent-Over_One-Arm_Dumbbell_Triceps_Extension': m(PATADA, una=True), 'Seated_Bent-Over_Two-Arm_Dumbbell_Triceps_Extension': m(PATADA, post='bisagra-sent', incl=74), 'Seated_Bent-Over_One-Arm_Dumbbell_Triceps_Extension': m(PATADA, post='bisagra-sent', incl=74, una=True),
 'Alternating_Kettlebell_Press': RUSO, 'Kettlebell_Seesaw_Press': RUSO, 'Standing_Alternating_Dumbbell_Press': m(RUSO, eq='mancuernas'), 'Alternating_Cable_Shoulder_Press': m(RUSO, eq='polea', polea=[(.40, -.06, .06), (-.40, -.06, .06)]),
 # Pierna
 'Dumbbell_Lunges': m(ZANC, alt=True, **MC), 'Barbell_Lunge': m(ZANC, alt=True, eq='barra'), 'Dumbbell_Rear_Lunge': m(ZANC, alt=True, modo='atras', **MC), 'Elevated_Back_Lunge': m(ZANC, alt=True, modo='atras', eq='barra', sube=.12), 'Split_Squat_with_Dumbbells': m(ZANC, modo='fija', **MC),
 'Barbell_Step_Ups': dict(post='pie', acc='subida', eq='barra', alt=True, escalon=(-.40, .40), cam='zancada'), 'Dumbbell_Step_Ups': dict(post='pie', acc='subida', alt=True, escalon=(-.40, .40), cam='zancada', **MC), 'Step-up_with_Knee_Raise': dict(post='pie', acc='subida', eq='nada', alt=True, rodilla=True, escalon=(-.40, .40), cam='zancada'),
 'One_Leg_Barbell_Squat': dict(post='pie', acc='bulgara', eq='barra', banca=(.62, .46), cam='zancada'), 'Smith_Single-Leg_Split_Squat': dict(post='pie', acc='bulgara', eq='smith', banca=(.62, .46), cam='zancada'), 'Suspended_Split_Squat': dict(post='pie', acc='bulgara', eq='nada', correa=True, cam='zancada'),
 'Front_Barbell_Squat': m(FRO, eq='barra', frontal='cruz'), 'Front_Barbell_Squat_To_A_Bench': m(FRO, eq='barra', frontal='cruz', cajon=.44, ycajon=.40, prof=.565), 'Front_Squat_Clean_Grip': m(FRO, eq='barra', frontal='cargada'), 'Front_Squats_With_Two_Kettlebells': m(FRO, eq='rusas'), 'Goblet_Squat': m(FRO, eq='rusas', frontal='copa'),
 'Romanian_Deadlift': m(BIS, eq='barra', w=.27, fin=68, baja=.085, atras=.22), 'Stiff-Legged_Barbell_Deadlift': m(BIS, eq='barra', w=.27, fin=84, baja=.03, atras=.14, ybar=-.16), 'Smith_Machine_Stiff-Legged_Deadlift': m(BIS, eq='smith', w=.27, fin=80, baja=.03, atras=.15, ybar=-.15), 'Stiff-Legged_Dumbbell_Deadlift': m(BIS, w=.20, fin=82, baja=.03, atras=.14, ybar=-.14, **MC),
 'Good_Morning': m(BIS, eq='barra', espalda=True, fin=72, baja=.07), 'Stiff_Leg_Barbell_Good_Morning': m(BIS, eq='barra', espalda=True, fin=74, baja=.025, atras=.15), 'Band_Good_Morning': m(BIS, eq='banda', espalda=True, fin=72, baja=.05, polea=[(.13, -.03, .02), (-.13, -.03, .02)]),
}
OMITE2 = {'Full_Range-Of-Motion_Lat_Pulldown': 'poleas cruzadas con trayectoria en arco', 'One_Arm_Chin-Up': 'a un brazo, el tronco gira', 'Leg_Press': 'máquina propia (tanda 3)', 'Barbell_Hip_Thrust': 'tanda 3', 'Barbell_Glute_Bridge': 'tanda 3', 'Leverage_Shrug': 'máquina propia', 'Calf-Machine_Shoulder_Shrug': 'máquina propia', 'Smith_Machine_One-Arm_Upright_Row': 'barra guiada a una mano',
 'Reverse_Machine_Flyes': 'máquina propia', 'Barbell_Walking_Lunge': 'el cuerpo se desplaza', 'Bodyweight_Walking_Lunge': 'el cuerpo se desplaza', 'Barbell_Curls_Lying_Against_An_Incline': 'la fuente no deja clara la posición de la barra', 'Good_Morning_off_Pins': 'requiere soportes', 'Hanging_Bar_Good_Morning': 'barra colgada de cadenas', 'Band_Good_Morning_Pull_Through': 'banda al cuello desde un poste'}
