"""Tanda 1: qué movimiento 3D le toca a cada ejercicio del catálogo. Los omitidos llevan su motivo."""
import json, os, re
Z = {'chest': 'pecho', 'triceps': 'triceps', 'biceps': 'biceps', 'shoulders': 'deltoides', 'forearms': 'antebrazo', 'quadriceps': 'cuadriceps', 'hamstrings': 'isquios', 'glutes': 'gluteos', 'calves': 'gemelos', 'adductors': 'aductores', 'abductors': 'abductores', 'lats': 'dorsal', 'middle back': 'espalda_media', 'lower back': 'lumbar', 'traps': 'trapecio', 'abdominals': 'abdomen'}
OMITE = {'Clock_Push-Up': 'las manos cambian de lugar en cada repetición', 'Single-Arm_Push-Up': 'apoyo a una mano', 'One_Arm_Floor_Press': 'barra a una mano', 'Standing_Towel_Triceps_Extension': 'requiere compañero y toalla', 'Machine_Bicep_Curl': 'máquina propia', 'Leverage_Shoulder_Press': 'máquina propia', 'Machine_Shoulder_Military_Press': 'máquina propia', 'Leverage_Deadlift': 'máquina propia', 'Weighted_Squat': 'carga colgada de un cinturón', 'Squat_with_Plate_Movers': 'los pies se deslizan', 'Close-Grip_Push-Up_off_of_a_Dumbbell': 'agarre sobre mancuerna vertical', 'Zottman_Curl': 'el agarre cambia entre subida y bajada', 'Decline_Close-Grip_Bench_To_Skull_Crusher': 'combina dos ejercicios', 'Pushups_Close_and_Wide_Hand_Positions': 'alterna dos posiciones de manos', 'Straight_Bar_Bench_Mid_Rows': 'postura propia sobre banco', 'Cross_Body_Hammer_Curl': 'pendiente de ajustar el cruce', 'Barbell_Guillotine_Bench_Press': 'pendiente: bajada al cuello', 'Neck_Press': 'pendiente: bajada al cuello'}
def config(x):
    n, t, eq0 = x['e'].lower() if x.get('e') else '', x['t'], x['eq']; h = lambda r: re.search(r, n) is not None; uno = h(r'one[- ]arm'); sent = h('seated'); k = {}
    if t == 'bench':
        k = dict(post='piso' if h('floor') else 'banco', acc='press', cam='banco', eq='barra', w=.40)
        if h('incline'): k.update(ang=32, toca=1.33)
        if h('decline'): k.update(ang=-16, toca=1.25)
        if eq0 == 'dumbbell': k.update(eq='mancuernas')
        if eq0 == 'kettlebell': k.update(eq='rusas', g=1, cam='banco')
        if h('smith'): k['eq'] = 'smith'
        if h('close-grip|close grip'): k.update(w=.21, codo=(.28, -.9, -.5), toca=1.25); k.update(g=1) if eq0 == 'dumbbell' else None
        if h('wide-grip'): k.update(w=.50)
        if h('neutral|palms facing|hammer'): k.update(g=1, codo=(.35, -.85, -.5))
        if h('reverse triceps'): k.update(g=2, w=.30, codo=(.3, -.9, -.5))
        if uno: k['una'] = True
        if h('board'): k['tope'] = .10
        if h('pin press'): k['tope'] = .14
        if h('chain'): k['extra'] = 'cadena'
        if h('with bands'): k['extra'] = 'banda-piso'
        if h('reverse band'): k['extra'] = 'banda-techo'
    elif t == 'squat':
        k = dict(post='pie', acc='sentadilla', cam='frente', **(dict(pie=.18, punta=12) if eq0 == 'dumbbell' else {}), eq={'body': 'nada', 'dumbbell': 'mancuernas', 'machine': 'smith', 'band': 'banda'}.get(eq0, 'barra'))
        if h('box|bench'): k.update(cajon=.44, ycajon=.44, prof=.565, incl=44)
        if h('full'): k.update(prof=.40, incl=44)
        if h('narrow'): k.update(pie=.12, punta=8, incl=46, prof=.52)
        if h('wide|power squat'): k.update(pie=.36, punta=32, incl=40)
        if h('chair'): k.update(adel=-.30, incl=12, prof=.52)
        if h('chain'): k['extra'] = 'cadena'
        if h('with bands') and eq0 != 'band': k['extra'] = 'banda-piso'
        if h('reverse band'): k['extra'] = 'banda-techo'
        if eq0 == 'band': k['polea'] = [(.225, -.03, .02), (-.225, -.03, .02)]
    elif t == 'curl':
        k = dict(post='sentado' if sent else 'de-pie', acc='curl', cam='frente', eq={'dumbbell': 'mancuernas', 'ezbar': 'ez', 'cable': 'polea', 'other': 'disco'}.get(eq0, 'corta'), g=2, w=.24)
        if h('ez'): k['eq'] = 'ez'
        if h('close-grip'): k['w'] = .13
        if h('wide-grip'): k['w'] = .33
        if h('reverse'): k['g'] = 0
        if h('plate'): k['w'] = .13
        if eq0 == 'dumbbell' and k['g'] == 2 and not h('hammer|inner'): k['supina'] = True
        if h('hammer'): k['g'] = 1
        if h('rope'): k.update(eq='cuerda', w=.10)
        if h('with band'): k['extra'] = 'banda-piso'
        if h('inner'): k['giro'] = 32
        if h('alternate'): k['alt'] = True
        if uno: k['una'] = True
        if eq0 == 'cable': k['polea'] = [(.24 if uno else 0, -.78, .10)]
    elif t == 'overheadPress':
        k = dict(post='sentado' if sent else 'de-pie', acc='militar', cam='frente', eq={'dumbbell': 'mancuernas', 'kettlebell': 'rusas', 'cable': 'polea', 'band': 'banda'}.get(eq0, 'barra'), w=.33)
        if sent and eq0 in ('dumbbell', 'barbell'): k['respaldo'] = True
        if h('smith'): k.update(eq='smith', post='sentado')
        if h('behind neck'): k.update(nuca=True, cam='atras')
        if h('palms?-in'): k['g'] = 1
        if h('arnold') and eq0 == 'dumbbell': k['arnold'] = True
        if uno: k['una'] = True
        if k['eq'] in ('polea', 'banda'): k['polea'] = [(.40, -.06, .06), (-.40, -.06, .06)] if k['eq'] == 'polea' else [(.17, -.05, .02), (-.17, -.05, .02)]
    elif t == 'bentRow':
        k = dict(post='bisagra', acc='remo', cam='atras', eq={'dumbbell': 'mancuernas', 'kettlebell': 'rusas', 'machine': 'smith'}.get(eq0, 'barra'), w=.33)
        if h('rear delt'): k.update(w=.44, toca=1.27, abre=1.1)
        if h('reverse grip'): k.update(g=2, w=.27, abre=.1)
        if h('palms in') or eq0 == 'kettlebell': k['g'] = 1
        if h('long bar|t-bar'): k.update(eq='larga', g=1, w=.035, incl=58, asa=h('t-bar'), cam='frente' if False else 'atras')
        if h('t-bar'): k['w'] = .09
        if uno: k.update(una=True)
        if uno and eq0 == 'dumbbell': k.update(post='rodilla-banco', g=1, una='r', cam='atras-der')
        if h('alternating'): k['alt'] = True
    elif t == 'deadlift':
        k = dict(post='pie', acc='peso_muerto', cam='atras', eq='barra', w=.27)
        if h('sumo'): k.update(pie=.40, punta=38, w=.17, incl=48)
        if h('deficit'): k.update(tarima=.07, incl=64)
        if h('rack pull'): k.update(ini=.50, incl=44)
        if h('trap bar'): k.update(eq='hexagonal', g=1, w=.33, incl=46, cam='frente')
        if h('chain'): k['extra'] = 'cadena'
        if h('with bands'): k['extra'] = 'banda-piso'
        if h('reverse band'): k['extra'] = 'banda-techo'
        if x['p'] == ['hamstrings']: k['cam'] = 'atras'
    elif t == 'pushup':
        k = dict(post='plancha', acc='lagartija', cam='plancha', eq='nada', w=.29)
        if h('incline'): k.update(manos=.46, yb=-.10)
        if h('decline|elevated'): k.update(pies=.46)
        if h('close'): k.update(w=.13, abre=.25)
        if h('wide'): k.update(w=.42, abre=1.2)
        if h('reverse grip'): k.update(g=2, w=.24, abre=.3)
    elif t in ('skullcrusher', 'overheadTriceps'):
        pie = t == 'overheadTriceps'; k = dict(post=('sentado' if sent else 'de-pie') if pie else 'banco', acc='triceps', cam='lado', eq={'dumbbell': 'mancuernas', 'ezbar': 'ez', 'cable': 'polea', 'band': 'banda'}.get(eq0, 'corta'), g=0, w=.17)
        if h('ez'): k['eq'] = 'ez'
        if h('decline'): k['ang'] = -16
        if h('incline'): k['ang'] = 32
        if eq0 == 'dumbbell' and not pie: k['g'] = 0 if h('pronated') else 2 if h('supinated') else 1
        if h('pronated grip'): k['g'] = 0
        if h('behind the head'): k['hasta'] = 134
        if h('to chin|triceps press') and not pie: k['hasta'] = 108
        if uno or h('one arm'): k['una'] = True
        if pie and eq0 == 'dumbbell': k.update(eq='mancuernas', g=1) if k.get('una') else k.update(eq='mancuerna2', g=1, w=.055)
        if h('rope'): k.update(eq='cuerda', g=1, w=.09)
        if k['eq'] == 'banda': k.update(g=1)
        if eq0 in ('cable', 'band'): k['polea'] = ([(.2 if k.get('una') else 0, .62, .10)] if pie else [(0, 1.35, .10)]) if k['eq'] != 'banda' else ([(.15, .10, .02), (-.15, .10, .02)] if pie else [(.17, 1.2, .05), (-.17, 1.2, .05)])
    return k
def cargar():
    L = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lista.json'), encoding='utf-8')); V, om = {}, []
    for x in L:
        if x['id'] in OMITE: om.append((x['id'], OMITE[x['id']])); continue
        k = config(x); p, s = [Z[m] for m in x['p'] if m in Z], [Z[m] for m in x['s'] if m in Z]; key = json.dumps([k, p, sorted(s)], sort_keys=True); V.setdefault(key, dict(k=k, p=p, s=s, ids=[]))['ids'].append(x['id'])
    # tandas 2 y 3, siempre después de las anteriores para no mover su numeración
    import catalogo2, catalogo3, catalogo4b; L = list(V.values()); A = os.path.dirname(os.path.abspath(__file__))
    for t, cfg in ((2, catalogo2.CFG), (3, catalogo3.CFG), (4, catalogo4b.CFG)):
        W = {}
        for x in json.load(open(os.path.join(A, f'lista{t}.json'), encoding='utf-8')):
            k = dict(cfg[x['id']], t=t); p, s = [Z[m] for m in x['p'] if m in Z], [Z[m] for m in x['s'] if m in Z]; key = json.dumps([k, p, sorted(s)], sort_keys=True); W.setdefault(key, dict(k=k, p=p, s=s, ids=[]))['ids'].append(x['id'])
        L += list(W.values())
    hechos = {i for v in L for i in v['ids']}; return L, [q for q in om + list(catalogo2.OMITE2.items()) + list(catalogo3.OMITE3.items()) if q[0] not in hechos]

if __name__ == '__main__':
    v, om = cargar(); print(len(v), 'videos', sum(len(x['ids']) for x in v), 'ejercicios', len(om), 'omitidos'); print(len({json.dumps(x['k'], sort_keys=True) for x in v}), 'movimientos')
