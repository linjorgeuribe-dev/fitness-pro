"""Tanda 4: los 226 ejercicios restantes. Canales explicados en tanda4.py; 'lento' = una repetición por video, para movimientos de varias fases."""
from catalogo3 import m, fk, MC, NUCA, CRUZ, CARGA, PALMA, SUP, PF, PB, AGB, SENT, AST, RESP, POSTE, APO, PRED, MUN, PM, BRAZ_AT
from catalogo2 import LATERAL, FRENTE, APERTURA, POST, BIS, FRO, DOM, EMPUJE, INCL, ENCOGE, ZANC, JALON, REMO
FL = dict(eq='nada')
def kf(*L, **k): return {**dict(post='kf', acc='kf', eq='nada', cam='oly'), 'kf': list(L), **k}
def P(x=.14, y=-.13, z=0, a=0, ya=10): return (x, y, z, a, ya)
# ───────────── Halterofilia ─────────────
ALTO = dict(p=(0, 9), t=2, n=2, hd=2)
def oly(ini, rec, arr=False, fin=None, tam=None, **k):
    """ini: piso|cajon|rodilla|muslo · rec: sentadilla|potencia|tijera|musculo|jalon|muerto · arr = arranque (agarre ancho, termina arriba)."""
    w = .42 if arr else .27; c = P(.20, -.13, 0, 0, 16); F = []
    PI = dict(pie=P(), fi=0, e=(1, .35, 0), t=(54, 58, 60, 60) if arr else (48, 52, 54, 54), n=34, hd=18, barra=(-.125, .226), pb=1, alza=0)
    RO = dict(barra=(-.105, .50), t=(50, 54, 56, 56) if arr else (46, 50, 52, 52), n=36, hd=20, pb=1); MU = dict(barra=(-.125, .74 if not arr else .80), t=(26, 29, 30, 30), n=20, hd=12, pb=1)
    EX = dict(pie=P(a=34), barra=(-.155, .92), t=(-5, -6, -6, -6), p=(-.05, 9), n=-4, hd=-4, alza=15, pb=None)
    HP = dict(pie=P(.16, a=24), barra=(-.185, 1.30 if arr else 1.20), fi=8, e=(1, .10, .65), p=(-.02, .93), t=2, n=0, hd=0, alza=10)
    if ini == 'piso': F += [(0, PI), (.18, RO), (.32, MU)]
    elif ini == 'cajon': F += [(0, {**PI, **RO}), (.26, MU)]
    elif ini == 'rodilla': F += [(0, {**PI, **RO, 'barra': (-.11, .44)}), (.26, MU)]
    else: F += [(0, {**PI, **MU})]
    t0 = F[-1][0]; esc = lambda x: t0 + (1 - t0) * x
    if rec == 'muerto': F += [(1, dict(barra=(-.145, .76), t=0, p=(0, 9), n=0, hd=2, pb=None))]
    elif rec == 'jalon': F += [(esc(.55), EX), (1, {**HP, 'pie': P(a=30), 'p': (-.05, 9), 'barra': (-.175, 1.12), 'fi': 4})]
    else:
        F += [(esc(.20), EX), (esc(.34), HP)]; z, tt = {'sentadilla': (.50, 25), 'potencia': (.76, 12), 'tijera': (.70, 4), 'musculo': (9, 0)}[rec]
        pies = dict(pl=(.12, -.52, 0, 0, 2), pr=(.12, .40, 0, 46, 4)) if rec == 'tijera' else dict(pie=c) if rec != 'musculo' else dict(pie=P())
        ey = -.02 if rec == 'tijera' else -.078
        if arr: F += [(esc(.46), dict(barra=(-.19, 1.52), fi=95, e=(1, -.25, -.25), p=(-.01, .84 if rec != 'musculo' else 9), t=6, pie=P(.18, -.13, .012 if rec != 'musculo' else 0, 6)) ), (esc(.60), dict(bw=(0, 0, 0, 1), barra=(-.05, 1.8), fi=184, e=(1, .05, -.3), p=(0, z), t=(tt - 2, tt, tt, tt), n=tt * .5, hd=0, alza=15, eqy=ey, **pies))]
        else: F += [(esc(.45), dict(barra=(-.205, 1.27), fi=100, e=(.75, -.5, -.75), p=(-.01, .82 if rec != 'musculo' else 9), t=8, pie=P(.18, -.13, .012, 6), alza=4)), (esc(.58), dict(bw=(0, 1, 0, 0), barra=(-.10, 1.40), fi=206, e=(.14, -1, -.06), p=(0, z), t=(tt - 2, tt, tt, tt), n=tt * .5, hd=0, alza=2, eqy=ey, **pies))]
        if rec == 'tijera': F += [(esc(.80), dict(p=(0, 9), pl=(.12, -.34, 0, 0, 4), pr=(.12, .10, 0, 16, 6), t=2, eqy=-.06))]
        if rec != 'musculo': F += [(1, {**ALTO, 'pie': c if rec != 'tijera' else P(.14), 'eqy': -.075})]
    if fin == 'envion':   # cargada completa y después envión en tijera
        F = [(t * .58, d) for t, d in F]; F += [(.66, dict(p=(0, .83), t=2, eqy=-.075)), (.73, dict(p=(0, 9), pie=P(.18, a=26), t=-2, eqy=-.09)), (.80, dict(bw=(0, 0, 0, 1), fi=184, e=(.9, -.2, -.5), alza=15, p=(0, .76), t=1, pl=(.12, -.50, 0, 0, 2), pr=(.12, .38, 0, 44, 4), eqy=-.03)), (1, {**ALTO, 'pie': P(.14), 'eqy': -.06})]
    if fin == 'press': F = [(t * .70, d) for t, d in F]; F += [(1, dict(bw=(0, 0, 0, 1), fi=184, e=(.9, -.2, -.6), alza=15, eqy=-.05))]
    e = dict(eq='barra', w=w, lento=rec not in ('muerto', 'jalon'), cam='oly'); e.update(k)
    if ini == 'cajon': e['esc'] = [('c', (.665, -.105, .137), (.20, .55, .274), 'caja', 0, 'm')]
    return kf(*F, **e)
FR = dict(bw=(0, 1, 0, 0), barra=(-.1, 1.4), fi=206, e=(.14, -1, -.06)); AR = dict(bw=(0, 0, 0, 1), fi=184, e=(.9, -.2, -.5), alza=15); NU = dict(bw=(0, 0, 1, 0), barra=(.05, 1.44), fi=160, e=(.7, .35, -1))
def envion(rec, w=.27, desde=FR, **k):
    z = {'potencia': .80, 'tijera': .72, 'sentadilla': .50, 'press': 9}[rec]; A = dict(pie=P(.16), p=(0, 9), t=2, n=2, hd=2, eqy=-.075, alza=0, **desde); pies = dict(pl=(.12, -.52, 0, 0, 2), pr=(.12, .40, 0, 46, 4)) if rec == 'tijera' else dict(pie=P(.20, ya=16)) if rec != 'press' else dict(pie=P(.16))
    F = [(0, A), (.24, dict(p=(0, .82), t=3, eqy=-.075)), (.40, dict(p=(0, 9), pie=P(.16, a=28), t=-2, eqy=-.09)), (.56, {**AR, 'p': (0, z), 't': 20 if rec == 'sentadilla' else 2, 'n': 4, 'eqy': -.02 if rec == 'tijera' else -.075, **pies})]
    if rec == 'press': F[-1] = (1, F[-1][1])
    else: F += [(1, {**ALTO, 'pie': P(.16) if rec == 'tijera' else P(.20, ya=16), 'eqy': -.07})]
    return kf(*F, **{**dict(eq='barra', w=w, lento=rec != 'press', cam='oly'), **k})
def sent(A, B=None, z=.49, t=24, pie=P(.21, ya=18), **k): a = dict(pie=pie, p=(0, 9), t=3, n=3, hd=2, eqy=-.075, alza=0); a.update(A); return kf((0, a), (1, {**dict(p=(0, z), t=(t - 2, t, t, t), n=t * .5, hd=t * .1, eqy=-.075), **(B or {})}), **{**dict(eq='barra', w=.27, cam='frente'), **k})
# ───────────── Pesas rusas ─────────────
LIB = dict(hr=('s', .12, .02, -.565), dr=(0, 0, -1), ur=(0, -1, 0), er=(.3, 1, 0), gr=0); CINT = dict(hr=('q', .175, -.055, 1.02), dr=(-.55, -.55, -.62), ur=(0, .9, -.6), er=(1, .75, 0), gr=0)
def lado(d, sd): return {k + sd: v for k, v in d.items()}
def ambos(d, una): return {**lado(d, 'l'), **({} if una else lado(d, 'r'))}
PR = P(.22, -.13, 0, 0, 16); BAL = dict(pie=PR, p=(.19, .73), t=(54, 58, 60, 60), n=40, hd=22)
def H_(x, una): return dict(h=('w', .035 if una else .085, .045, .44), d=(0, .5, -1), u=(-1, 0, 0), e=(.5, 1, 0), g=0)
SUB = dict(h=('s', -.05, -.24, -.50), d=(0, -.45, -1), u=(-1, .1, 0), e=(.5, 1, -.1), g=0); CIE = dict(h=('s', -.03, -.21, -.20), d=(-.05, -.85, -.45), u=(-.75, .55, .2), e=(.7, .6, -.5), g=.3)
RACK = dict(h=('s', -.055, -.150, -.01), d=(-.18, .0, 1), u=(-.15, 1, 0), e=(.35, -.35, -1), g=1); TOPE = dict(h=('s', -.02, .0, .575), d=(0, .15, 1), u=(-1, .25, 0), e=(.5, -.35, -1), g=1)
def rusa(rec='hombro', una=True, piso=False, tras=None, **k):
    """Cargada, arranque y envión con una o dos pesas rusas."""
    b = lambda d: ambos(d, una); lib = LIB if una else {}; I = {**BAL, **b(H_(0, una)), **lib, 'alza': 0}
    if piso: I.update(p=(.12, .58), t=(52, 56, 58, 58), **b(dict(h=('w', .05 if una else .13, -.13, .268), d=(0, .0, -1))))
    F = [(0, I)]
    if rec == 'hombro': F += [(.42, dict(p=(-.02, 9), t=-2, n=0, hd=0, pie=P(.22, a=12 if not piso else 6, ya=16), **b(SUB))), (.64, dict(pie=PR, p=(0, 9), t=0, **b(CIE))), (.84, dict(p=(.0, .88), t=3, **b(RACK))), (1, dict(p=(0, 9), t=0))]
    if rec == 'arranque':
        F += [(.34, dict(p=(-.02, 9), t=-3, n=0, hd=0, pie=P(.22, a=14, ya=16), **b(SUB))), (.52, dict(pie=PR, p=(0, 9), t=0, **b(dict(h=('s', .02, -.34, .08), d=(0, -1, .1), u=(-1, .1, .1), e=(.9, .3, -.3), g=.2)))), (.66, dict(p=(0, .90), **b(dict(h=('s', .0, -.20, .44), d=(0, -.35, 1), u=(-1, .2, 0), e=(.7, -.5, -.8), g=.65)))), (.80, dict(p=(0, .86), t=3, zl=14, zr=0 if una else 14, **b(TOPE))), (1, dict(p=(0, 9), t=0))]
    if tras:   # envión desde el hombro
        q = .0 if rec == 'rack' else .55; F = [(t * q, d) for t, d in F] if q else [(0, {'pie': P(.18), 'p': (0, 9), 't': 0, 'n': 2, 'hd': 2, **b(RACK), **(CINT if una else {}), 'alza': 0})]; s = lambda x: q + (1 - q) * x
        pies = dict(pl=(.12, .40, 0, 46, 4), pr=(.12, -.52, 0, 0, 2)) if tras == 'tijera' else dict(pie=P(.20))
        F += [(s(.26), dict(p=(0, .83), t=2)), (s(.42), dict(p=(0, 9), t=-1, pie=P(.18, a=26))), (s(.58), dict(p=(0, .71 if tras == 'tijera' else .82), t=2, zl=14, zr=0 if una else 14, **pies, **b(TOPE))), (1, dict(p=(0, 9), t=0, pie=P(.18)))]
    return kf(*F, **{**dict(eq='rusas', una=una, lento=bool(tras) or rec == 'arranque', cam='oly', cierre='puno'), **k})
def molino(baja_pesa=False, atras=False, arriba=True):
    """Molino: cadera hacia el lado de la pesa, tronco ladeado y girado, mano libre hacia el pie."""
    A = dict(pl=(.20, -.13, 0, 0, -40), pr=(.20, -.13, 0, 0, 45), kl=(-.5, -1, .1), kr=(.8, -1, .1), p=(0, 0, 9), t=0, lat=0, y=0, n=0, hd=-4, hy=10, hl=('s', -.03, 0, .575), dl=(0, .15, 1), ul=(-1, .25, 0), el=(.5, -.35, -1), gl=1, zl=14, zr=0, hr=('s', .08, -.03, -.57), dr=(0, 0, -1), ur=(0, -1, 0), er=(.3, 1, 0), gr=0)
    B = dict(p=(.13, .10, .84), t=(34, 42, 48, 50), lat=(-12, -24, -32, -36), y=(10, 22, 34, 44), n=34, hd=10, hy=50, hl=('s', -.02, .05, .575), hr=('s', -.02, -.06, -.575), dr=(0, 0, -1), ur=(0, -1, 0))
    if atras: A.update(hr=('q', .02, .135, 1.02), dr=(-1, .1, .1), ur=(0, .1, -1), er=(1, .8, 0)); B.pop('hr'); B.pop('dr'); B.pop('ur')
    return kf((0, A), (1, B), eq='rusas', una=not baja_pesa, cierre=dict(l='puno', r='puno' if baja_pesa else 'abierta'), cam='frontal')
# ───────────── Piso, plancha y suspensión ─────────────
def plancha(a, b=None, man=('w', .23, None), yb=1.19, zb=0, mid=(), **k):
    """Cuerpo recto: a/b = altura del hombro en cada extremo."""
    return
MP = dict(d=(-.12, -1, 0), u=(-1, 0, 0), e=(.8, .8, .35)); YH = -.215; HZ, HB = .575, .205
def lag(w=.27, za=0, zpie=0, baja=HB, sube=HZ, **k): A = dict(p=(0, 0), ln=(sube + za, 1.06, zpie), pie=(.10, 1.06, zpie, 66, 0), h=('w', w, YH, .014 + za), **MP); return kf((0, A), (1, dict(ln=(baja + za, 1.06, zpie))), cierre='plana', cam='plancha', **k)
ANT = dict(d=(.02, -1, 0), u=(0, 0, 1), e=(.15, .9, -1)); HA = .315
SU2 = dict(p=(0, .085), t=-90, n=-90, hd=-88); PISOF = dict(pie=(.13, -.74, 0, 0, 6), rod=(.1, -.4, 1)); NUC = dict(h=('k', .078, .01, .085), d=(-.35, .55, .55), u=(0, .7, -.7), e=(1, -.35, .1))
ENC = dict(p=(0, .087), t=(-88, -78, -66, -52), n=-38, hd=-34)
def der(d): return {k + 'r': v for k, v in d.items()}
def izq(d): return {k + 'l': v for k, v in d.items()}
MPISO = dict(h=('w', .30, .02, .014), d=(.1, -1, 0), u=(-1, 0, 0), e=(1, .3, .3))
TORRE = lambda x, y, h: ('poste', (x, y, 0), h)
def jala(x, y, z, *pts): return dict(t='cable', pts=[(('w', x, y, z), q) for q in pts])
def J(x, y, z, dz=.035): return dict(hl=('w', x + .012, y, z + dz), hr=('w', -(x - .012), y, z - dz))
DJ = lambda a, b=(0, 0, 1): dict(d=a, u=b)
ST = dict(pie=P(.20), p=(0, 9), t=2, n=2, hd=2, alza=0)
COLG = dict(eq='nada', zmax=2.9, cam='colgado-frente'); MARCO = [('marco', 0, 2.24, .72)]
CORR = lambda x, y, z=2.9: dict(t='cable', pts=[(('mano', 'l'), ('w', x, y, z)), (('mano', 'r'), ('w', -x, y, z))])
SEN4 = dict(pie=(.20, -.56, 0, 0, 12), rod=(.25, -.6, 1), p=(0, .565), t=2, n=2, hd=2, alza=0)
COSTADO = dict(p=(0, 0, .585), t=-90, y=90, n=-90, hd=-90, ml=-32, rl=38, mr=-38, rr=34, ab=0)
def _sin(d, *q, **k): return {**{a: b for a, b in d.items() if a not in q}, **k}
LA = dict(l='puno', r='floja'); AG4 = dict(h=('w', .165, .62, .44), d=(-.25, .1, -1), u=(0, -1, 0), e=(1, .2, .3))
SOSTEN = dict(hl=('c', -.02, -.16, 1.60), dl=(-.4, -.3, .9), ul=(.2, .9, .3), el=(.1, -1, .3), zl=0, zr=0, gl=0, gr=0)
def ZOT(b, x):
    A, C, D = ('s', x, -.05, -.57), ('s', x, -.36, -.26), ('s', x, -.22, .01); S, N = (1, 0, 0), (-1, 0, 0); e = (.1, 1, -.3)
    return [(0, dict(b, h=A, d=(0, -.05, -1), u=(.5, -1, 0), e=e)), (.18, dict(h=C, d=(0, -1, .05), u=(1, 0, .15))), (.38, dict(h=D, d=(0, -.5, .85), u=S)), (.47, dict(u=(0, .85, .5))), (.56, dict(h=D, d=(0, -.5, .85), u=N)), (.78, dict(h=C, d=(0, -1, .05), u=(-1, 0, .1))), (.94, dict(h=A, d=(0, -.05, -1), u=(-.8, -.6, 0))), (1, dict(u=(.5, -1, 0)))]
def cargada_alterna():
    R, C = RACK, dict(h=('s', -.05, -.10, -.57), d=(0, -.1, -1), u=(-1, 0, 0), e=(.5, 1, 0), g=0); BA = dict(pie=PR, p=(.15, .78), t=(42, 46, 48, 48), n=32, hd=18)
    return kf((0, dict(pie=PR, p=(0, 9), t=0, n=2, hd=2, alza=0, **lado(R, 'l'), **lado(C, 'r'))), (.34, dict(**BA, **lado(dict(CIE, h=('s', -.03, -.28, -.34)), 'l'), **lado(dict(C, h=('s', -.06, .10, -.565), d=(0, .2, -1)), 'r'))), (.60, dict(p=(-.02, 9), t=-2, n=0, hd=0, **lado(dict(C, h=('s', -.05, -.05, -.57)), 'l'), **lado(CIE, 'r'))), (.84, dict(p=(0, .89), t=3, **lado(C, 'l'), **lado(R, 'r'))), (1, dict(p=(0, 9), t=0)), eq='rusas', lento=True, cam='oly')
def tijera4(c): F = list(c['kf']); t, d = F[-2]; F[-2] = (t, {**d, 'p': (-.03, .66), 'pl': (.12, .42, 0, 46, 4), 'pr': (.12, -.52, 0, 0, 2)}); t, d = F[-1]; F[-1] = (t, {**d, 'pie': P(.17)}); return {**c, 'kf': F}
def palma4(c):
    F = [(t, dict(d)) for t, d in c['kf']]; F[0][1]['pa'] = 0; F[2][1]['pa'] = .2
    for i in (3, 4): F[i][1].update(hl=('s', .15, -.17, .0), dl=(.25, .75, .6), ul=(-1, .2, 0), el=(.2, -.5, -1), gl=.5, pa=1)
    return {**c, 'kf': F}
CFG = {
 # Cargadas
 'Clean': oly('piso', 'sentadilla'), 'Power_Clean': oly('piso', 'potencia'), 'Split_Clean': oly('piso', 'tijera'), 'Clean_from_Blocks': oly('cajon', 'sentadilla'), 'Power_Clean_from_Blocks': oly('cajon', 'potencia'), 'Hang_Clean': oly('muslo', 'sentadilla'), 'Hang_Clean_-_Below_the_Knees': oly('rodilla', 'sentadilla'),
 'Clean_Pull': oly('piso', 'jalon'), 'Clean_Deadlift': oly('piso', 'muerto'), 'Clean_and_Jerk': oly('piso', 'sentadilla', fin='envion'), 'Smith_Machine_Hang_Power_Clean': oly('muslo', 'potencia', eq='smith'),
 'Snatch': oly('piso', 'sentadilla', True), 'Power_Snatch': oly('piso', 'potencia', True), 'Split_Snatch': oly('piso', 'tijera', True), 'Snatch_from_Blocks': oly('cajon', 'sentadilla', True), 'Power_Snatch_from_Blocks': oly('cajon', 'potencia', True), 'Hang_Snatch': oly('muslo', 'sentadilla', True), 'Hang_Snatch_-_Below_Knees': oly('rodilla', 'sentadilla', True),
 'Muscle_Snatch': oly('muslo', 'musculo', True), 'Snatch_Pull': oly('piso', 'jalon', True), 'Snatch_Deadlift': oly('piso', 'muerto', True),
 'Clean_Shrug': dict(ENCOGE, eq='barra', gw=.27, w=.27, incl=12, dy=-.30), 'Snatch_Shrug': dict(ENCOGE, eq='barra', gw=.42, w=.42, incl=12, dy=-.30),
 'Split_Jerk': envion('tijera'), 'Power_Jerk': envion('potencia'), 'Squat_Jerk': envion('sentadilla', w=.36), 'Push_Press_-_Behind_the_Neck': envion('press', w=.36, desde=NU),
 'Jerk_Balance': kf((0, dict(pl=(.13, -.24, 0, 0, 4), pr=(.13, .14, 0, 14, 6), p=(0, 9), t=1, n=2, hd=2, eqy=-.05, alza=0, **FR)), (.26, dict(p=(0, .84), eqy=-.05)), (.42, dict(p=(0, 9), pr=(.13, .14, 0, 34, 6), eqy=-.06)), (.60, dict(p=(0, .70), pl=(.13, -.60, 0, 0, 2), pr=(.13, .28, 0, 48, 4), eqy=-.16, **AR)), (1, dict(p=(0, 9), pl=(.13, -.30, 0, 0, 4), pr=(.13, .02, 0, 8, 6), eqy=-.10)), eq='barra', w=.27, lento=True),
 'Jerk_Dip_Squat': sent({**FR, 'pie': P(.16)}, z=.80, t=3, cam='oly'), 'Overhead_Squat': sent(AR, z=.48, t=24, w=.42), 'Olympic_Squat': sent(NU, z=.47, t=27, w=.36), 'Zercher_Squats': kf((0, dict(pie=P(.22, ya=18), p=(0, 9), t=3, n=3, hd=2, h=('c', .13, -.235, 1.255), d=(-.25, -.15, 1), u=(.9, .3, .3), e=(.25, -.2, -1))), (1, dict(p=(.14, .50), t=(28, 32, 33, 33), n=18, hd=6)), eq='nada', din=[dict(t='barra-codo')], cam='frente'),
 'Snatch_Balance': kf((0, dict(pie=P(.14), p=(0, 9), t=2, n=2, hd=2, eqy=-.07, alza=0, **NU)), (.22, dict(p=(0, .84), eqy=-.07)), (.36, dict(p=(0, 9), pie=P(.16, a=24), eqy=-.08)), (.60, dict(p=(0, .48), pie=P(.21, ya=18), t=(22, 24, 24, 24), n=12, hd=2, eqy=-.075, **AR)), (1, dict(p=(0, 9), t=2, n=2, eqy=-.075)), eq='barra', w=.42, lento=True),
 'Frankenstein_Squat': kf((0, dict(pie=P(.21, ya=18), p=(0, 9), t=3, n=3, hd=2, h=('s', .02, -.575, .05), d=(0, -1, .05), u=(-1, 0, 0), e=(.7, 0, -.7))), (1, dict(p=(.055, .50), t=(22, 25, 25, 25), n=13, hd=3)), eq='nada', din=[dict(t='barra-frente')], cierre='abierta', cam='frente'),
 'Rack_Delivery': kf((0, dict(pie=P(.16), p=(0, 9), t=0, n=2, hd=2, barra=(-.15, 1.18), fi=4, e=(1, .05, .35), alza=4)), (.45, dict(barra=(-.19, 1.27), fi=95, e=(.8, -.5, -.7))), (1, dict(**FR, alza=2)), eq='barra', w=.27),
 'Romanian_Deadlift_from_Deficit': kf((0, dict(pie=P(.14, z=.12), p=(0, 9), t=2, n=2, hd=2, barra=(-.15, .3), fi=0, e=(.5, 1, .2))), (1, dict(p=(.235, .955), t=(76, 80, 82, 82), n=62, hd=48, barra=(-.135, .2))), eq='barra', w=.27, esc=[('c', (0, -.06, .06), (.62, .46, .12), 'caja')], cam='atras-lado'), 'Wide_Stance_Stiff_Legs': dict(BIS, eq='barra', w=.22, pie=.34, fin=84, baja=.03, atras=.14, ybar=-.15),
 # Buenos días y cadenas
 'Good_Morning_off_Pins': dict(BIS, eq='barra', espalda=True, fin=72, baja=.07, pines='soporte'), 'Hanging_Bar_Good_Morning': dict(BIS, eq='barra', espalda=True, fin=72, baja=.07, pines='cadena', zmax=2.3), 'Band_Good_Morning_Pull_Through': dict(BIS, eq='banda', espalda=True, fin=72, baja=.07, esc=[TORRE(0, 1.25, 1.1)], din=[dict(t='banda', pts=[(('w', .04, 1.21, .62), ('pec', .095, .045, 1.485)), (('w', -.04, 1.21, .62), ('pec', -.095, .045, 1.485))])], cam='perfil'),
 'Chain_Handle_Extension': dict(post='banco', acc='codo', eq='nada', asas4=True, cadenas=True, br=(.03, .05, 1), d0=(0, 0, 1), d1=(0, .96, -.15), tipo=(1, 1), cam='banco'),
 # Pelota
 'Ball_Leg_Curl': kf((0, dict(t=(-101, -99, -96, -93), p=(0, .235), n=-90, hd=-88, m=-2, r=-1, ab=3, pt=-10, **MPISO)), (1, dict(t=(-112, -108, -102, -96), p=(-.02, .31), m=-26, r=62, pt=-20)), esc4=[('esfera', (0, -.85, .28), .28)], esf=(0, .06), cierre='plana', cam='suelo'),
 'Exercise_Ball_Crunch': kf((0, dict(p=(0, .50), t=(-76, -92, -108, -116), n=-116, hd=-112, pie=(.19, -.52, 0, 0, 10), rod=(.15, -.5, 1), **NUC)), (1, dict(t=(-74, -76, -72, -62), n=-48, hd=-42)), esc4=[('esfera', (0, .20, .31), .31, (1, 1.02, 1))], cierre='abierta', cam='lado'),
 'Exercise_Ball_Pull-In': kf((0, dict(p=(.42, .60), t=(84, 84, 84, 84), n=74, hd=58, m=3, r=4, ab=3, pt=38, h=('w', .22, -.10, .014), **MP)), (1, dict(p=(.25, .76), t=(106, 100, 92, 86), m=-100, r=-12, pt=46)), esc4=[('esfera', (0, 1.1, .28), .28)], esf=(-.02, 0), cierre='plana', cam='plancha'),
 'Physioball_Hip_Bridge': kf((0, dict(p=(-.03, .31), t=(-48, -54, -60, -66), n=-58, hd=-52, pie=(.17, -.62, 0, 0, 8), rod=(.1, -.5, 1), h=('q', .17, -.10, .98), d=(-.7, -.3, -.6), u=(0, -.5, 1), e=(1, .5, 0))), (1, dict(p=(-.02, .505), t=(-88, -87, -86, -86), n=-78, hd=-72)), esc4=[('esfera', (0, .47, .27), .30, (1, 1, .9))], cierre='abierta', cam='lado'),
 'Push-Ups_With_Feet_On_An_Exercise_Ball': lag(.34, zpie=.50, baja=.22, sube=.55, esc4=[('esfera', (0, 1.02, .255), .255)]),
 'Weighted_Ball_Hyperextension': kf((0, dict(p=(.18, .60), t=(68, 84, 98, 108), n=104, hd=98, pie=(.17, 1.02, 0, 58, 4), rod=(.05, -.3, -1), h=('k', .10, -.02, .03), d=(-.3, .55, .75), u=(0, .7, -.6), e=(1, -.5, -.2))), (1, dict(t=(62, 62, 60, 56), n=52, hd=46)), din=[dict(t='disco4', en=('cab', 0, .105, .02), eje=(0, 1, .2))], esc4=[('esfera', (0, .02, .235), .235)], cierre='abierta', cam='perfil'),
 'Weighted_Ball_Side_Bend': kf((0, dict(p=(-.10, 0, .60), t=0, lat=(-58, -76, -92, -104), y=0, n=0, hd=0, pl=(-.62, -.26, 0, 0, 0), pr=(.62, .10, 0, 0, 0), kl=(.3, -1, .6), kr=(.2, -1, .6), hl=('k', .10, .0, .08), dl=(-.3, .5, .8), ul=(0, .7, -.6), el=(1, -.3, .3), hr=('c', -.10, -.16, 1.22), dr=(-1, .1, .1), ur=(0, .2, 1), er=(.5, -.6, -.5))), (1, dict(lat=(-52, -48, -38, -26))), esc4=[('esfera', (-.34, 0, .30), .30)], din=[dict(t='disco4', en=('cab', .125, .03, .08), eje=(1, .1, 0))], cierre='abierta', cam='frontal'),
 'Hip_Flexion_with_Band': fk(dict(p=(0, 0, .945), t=(3, 3, 3, 3), n=4, h=4, ml=6, rl=10, ptl=-10, mr=0, rr=1, ab=4), dict(ml=-88, rl=-4, ptl=0), una=True, esc=[TORRE(.10, .85, .5)], din=[dict(t='banda', pts=[(('w', .10, .81, .13), ('tob', 'l', 0, .03, .03))])], b=dict(m='cadera'), cam='perfil'),
 # Barra: hombro, pecho, brazo
 'Anti-Gravity_Press': kf((0, dict(p=(.36, .70), t=58, n=50, hd=40, pie=(.17, .98, 0, 58, 4), rod=(.05, -.5, -1), h=('s', .05, -.20, -.04), d=(0, -.35, .94), u=(-1, 0, 0), e=(.8, .5, -.9), alza=0)), (1, dict(h=('s', .05, -.48, .31), d=(0, -.84, .54), e=(.9, .2, -.5), alza=14)), eq='corta', w=.24, esc4=[('apoyo', 58)], cam='lado'),
 'Barbell_Ab_Rollout': kf((0, dict(p=(.30, .56), t=(70, 74, 78, 80), n=70, hd=58, pie=(.11, 1.10, 0, 64, 0), rod=(0, -.3, -1), h=('w', .24, -.38, .225), d=(0, -.1, -1), u=(-1, 0, 0), e=(.6, .5, .4))), (1, dict(p=(.42, .83), t=(112, 116, 118, 120), n=112, hd=100, pie=(.11, .98, 0, 52, 0), h=('w', .24, -.02, .225))), eq='barra', w=.24, cam='plancha'),
 'Barbell_Rollout_from_Bench': fk(dict(t=(92, 98, 102, 104), n=94, h=88, m=-20, r=90, pt=72, ab=5, fijo=(.34, .525)), dict(t=(104, 108, 111, 113), n=104, h=98, m=22), anc='rodilla', eq='barra', w=.24, b=dict(m='rodar', z=.225, w=.24), esc=[('banco', .72, .96, .46)], cam='lado'),
 'Barbell_Curls_Lying_Against_An_Incline': dict(post='banco', ang=48, acc='codo', eq='corta', gw=.27, w=.27, br=(.10, -.62, -1), br1=(.10, -.50, -1), d0=(0, -.95, -.42), d1=(0, -.55, .83), tipo=(2, 2), cam='banco'), 'Barbell_Hack_Squat': kf((0, dict(pie=P(.17, ya=12), p=(0, 9), t=4, n=3, hd=2, h=('s', .09, .13, -.56), d=(0, .1, -1), u=(-1, 0, 0), e=(.5, 1, 0))), (1, dict(p=(.06, .52), t=(20, 23, 24, 24), n=12, hd=2, pie=P(.17, a=14, ya=12), h=('s', .09, .22, -.535))), eq='barra', w=.29, cam='atras-lado'),
 'Barbell_Incline_Shoulder_Raise': dict(post='banco', ang=32, acc='protrae', eq='barra', gw=.26, w=.26, tipo=0, cam='banco'), 'Smith_Incline_Shoulder_Raise': dict(post='banco', ang=32, acc='protrae', eq='smith', gw=.26, w=.26, tipo=0, cam='banco'), 'Dumbbell_Incline_Shoulder_Raise': dict(post='banco', ang=32, acc='protrae', eq='mancuernas', gw=.16, w=.16, tipo=0, cam='banco'),
 'Bradford_Rocky_Presses': kf((0, dict(**SEN4, **{**FR, 'fi': 186, 'e': (.6, -.4, -1)})), (.5, dict(bw=(0, 0, 0, 1), fi=180, e=(.9, 0, -.6), alza=12, baja4=.20)), (1, dict(**{**NU, 'fi': 172, 'e': (.8, .1, -1)}, alza=0, baja4=0)), eq='barra', w=.38, esc=[('silla', 0, .46)], cam='frente'), 'Standing_Bradford_Press': kf((0, dict(**ST, **{**FR, 'fi': 190, 'e': (.5, -.5, -1)})), (.5, dict(bw=(0, 0, 0, 1), fi=180, e=(.9, 0, -.6), alza=12, baja4=.20)), (1, dict(**{**NU, 'fi': 172, 'e': (.8, .1, -1)}, alza=0, baja4=0)), eq='barra', w=.34, cam='frente'),
 'Car_Drivers': kf((0, dict(**ST, hl=('w', .135, -.56, 1.27), hr=('w', .135, -.56, 1.53), d=(0, -1, 0), ul=(.6, 0, .8), ur=(-.6, 0, .8), e=(.7, .2, -.7))), (.5, dict(hl=('w', .19, -.56, 1.40), hr=('w', .19, -.56, 1.40), ul=(0, 0, 1), ur=(0, 0, 1))), (1, dict(hl=('w', .135, -.56, 1.53), hr=('w', .135, -.56, 1.27), ul=(-.6, 0, .8), ur=(.6, 0, .8))), eq='volante', plano4=(0, 1, 0), cam='frente'),
 'Clean_and_Press': oly('piso', 'potencia', fin='press'), 'Decline_Close-Grip_Bench_To_Skull_Crusher': kf((0, dict(DECL := dict(p=(0, 0, .70), t=-106, n=-106, hd=-104, pie=(.13, -.60, .30, 0, 4), rod=(.2, -.7, 1)), h=('s', -.06, -.15, .53), d=(0, .1, 1), u=(-1, 0, 0), e=(.5, -.8, -.4))), (.22, dict(h=('s', -.06, -.27, .08), d=(0, .2, 1), e=(.35, -1, -.3))), (.46, dict(h=('s', -.06, -.06, .56), d=(0, .1, 1), e=(.3, -1, .2))), (.74, dict(h=('s', -.06, .17, .24), d=(0, .9, .1), e=(.15, -.5, 1))), (1, dict(h=('s', -.06, -.06, .56), d=(0, .1, 1), e=(.3, -1, .2))), eq='corta', w=.14, lento=True, esc4=[('declinado', 16, (0, 0, .70), ((0, -.555, .44), (0, -.36, .60)))], cam='banco'),
 'Finger_Curls': m(MUN, eq='corta', w=.17, fle=(-46, 26), dedos4=True), 'Front_Raise_And_Pullover': kf((0, dict(p=(0, PB), t=-90, n=-90, hd=-88, pie=(.30, -.56, 0, 0, 14), rod=(.35, -.6, 1), h=('s', .0, -.50, .24), d=(0, -.95, .35), u=(-1, 0, 0), e=(.6, .1, .8), alza=0)), (.5, dict(h=('s', 0, -.03, .565), d=(0, 0, 1), e=(.8, -.6, 0))), (1, dict(h=('s', 0, .54, .10), d=(0, 1, .1), e=(.5, 0, 1), alza=14)), eq='corta', w=.20, esc=[('banco', .36, 1.18, .46)], cam='banco'),
 'JM_Press': kf((0, dict(p=(0, PB), t=-90, n=-90, hd=-88, pie=(.30, -.56, 0, 0, 14), rod=(.35, -.6, 1), h=('s', -.03, -.09, .565), d=(0, .05, 1), u=(-1, 0, 0), e=(.4, -1, .1))), (.72, dict(h=('s', -.03, .0, .20), d=(0, .60, .80), e=(.35, -1, .25))), (1, dict(h=('s', -.03, -.06, .17), d=(0, .35, .94), e=(.35, -1, 0))), eq='barra', w=.17, esc=[('banco', .36, 1.18, .46)], cam='banco'),
 'Jefferson_Squats': kf((0, dict(pl=(.20, -.15, 0, 0, 30), pr=(.20, -.15, 0, 0, 30), p=(0, 9), t=3, n=3, hd=3, y=0, hl=('w', .02, -.30, .735), dl=(0, 0, -1), ul=(0, -1, 0), el=(.8, .6, 0), hr=('w', .02, .27, .735), dr=(0, 0, -1), ur=(0, -1, 0), er=(.8, .8, 0))), (1, dict(p=(.0, .53), t=(12, 13, 14, 14), hl=('w', .02, -.34, .32), hr=('w', .02, .31, .32))), eq='larga-y', cam='oly'),
 'Landmine_180s': kf((0, dict(ST, pie=P(.28, ya=18), p=(0, .88), y=(-18, -30, -42, -52), lat=0, hl=('w', -.36, -.34, 1.00), hr=('w', .42, -.27, .94), d=(0, -1, .1), ul=(-.9, .2, .5), ur=(-.9, .2, .5), e=(.6, .3, -.7))), (.5, dict(y=0, hl=('w', .03, -.56, 1.50), hr=('w', .03, -.50, 1.42))), (1, dict(y=(18, 30, 42, 52), hl=('w', .42, -.27, .94), hr=('w', -.36, -.34, 1.00))), eq='mina', piv=(0, -2.05, .05), pmi=(0, 0, 0), zmax=2.3, cam='detras'),
 'Landmine_Linear_Jammer': kf((0, dict(pie=P(.24, ya=16), p=(.06, .66), t=(20, 24, 25, 25), n=14, hd=4, alza=0, h=('c', .10, -.22, 1.33), d=(-.1, -.25, 1), u=(-.3, .9, .3), e=(.5, -.2, -1))), (.55, dict(p=(0, 9), t=8, pie=P(.24, a=10, ya=16))), (1, dict(p=(-.06, 9), t=12, pie=P(.24, a=24, ya=16), h=('c', .10, -.44, 1.66), d=(0, -.6, .8), alza=10)), eq='mina', piv=(0, -2.1, .05), cam='oly'), 'Single-Arm_Linear_Jammer': kf((0, dict(pl=(.16, .18, 0, 20, 6), pr=(.16, -.34, 0, 0, 6), p=(.02, .85), t=(10, 12, 12, 12), n=8, hd=2, hl=('c', .15, -.20, 1.36), dl=(-.1, -.25, 1), ul=(-.2, .9, .3), el=(.5, -.2, -1), zl=0, **CINT)), (1, dict(p=(-.06, .88), t=(14, 16, 16, 16), y=(0, -4, -8, -12), hl=('c', .10, -.50, 1.62), dl=(-.05, -.8, .7), zl=8)), eq='mina', una=True, piv=(.10, -2.15, .05), cierre=dict(l='puno', r='abierta'), cam='oly'),
 'Lying_High_Bench_Barbell_Curl': dict(post='prono', ang=2, zp=.86, dp=.70, acc='codo', eq='corta', gw=.19, w=.19, br=(0, -.05, -1), d0=(0, -.12, -1), d1=(0, -.80, .58), tipo=(2, 2), apoyo_pies=True, esc=[('c', (0, .90, .70), (.27, .60, .08), 'tapiz'), ('c', (0, 1.05, .33), (.06, .06, .66), 'tubo'), ('c', (0, 1.05, .02), (.44, .07, .04), 'tubo')], cam='lado'),
 'One-Arm_Side_Deadlift': kf((0, dict(pie=P(.13), p=(.14, .47), t=(38, 42, 44, 44), n=26, hd=12, hl=('w', .33, -.11, .262), dl=(0, 0, -1), ul=(0, -1, 0), el=(.5, 1, 0), **{**LIB, 'hr': ('s', .25, -.12, -.46), 'dr': (.35, -.2, -1)})), (1, dict(p=(0, 9), t=1, n=2, hd=2, hl=('w', .33, -.02, .785), hr=('s', .14, .02, -.56), dr=(.1, 0, -1))), eq='larga-y', una=True, cierre=dict(l='puno', r='floja'), cam='oly'),
 'Press_Sit-Up': kf((0, dict(p=(0, .0, PB), t=-90, n=-90, hd=-88, pie=(.15, -.58, .28, 0, 6), rod=(.1, -.5, 1), h=('s', .05, -.11, .09), d=(0, .1, 1), u=(-1, 0, 0), e=(.7, -.6, -.5), alza=0)), (1, dict(t=(-22, -8, 0, 6), n=6, hd=4, h=('s', .05, .0, .575), d=(0, .12, 1), e=(.8, -.2, -.6), alza=14)), eq='corta', w=.27, esc=[('banco', .36, 1.18, .46), ('r', (0, -.50, .44), .045, .5, 'tapiz'), ('c', (0, -.52, .22), (.05, .05, .40), 'tubo')], cam='lado'),
 'Rocking_Standing_Calf_Raise': kf((0, dict(pie=P(.14, -.125, .045, -17, 6), p=(-.005, 9), t=3, n=3, hd=2, **NU)), (.5, dict(pie=P(.14, -.13, 0, 0, 6))), (1, dict(pie=P(.14, -.13, 0, 36, 6), p=(-.05, 9))), eq='barra', w=.38, cam='perfil-atras'), 'Seated_Barbell_Twist': kf((0, dict(SEN4, pie=(.24, -.56, 0, 0, 14), y=(0, -14, -28, -42), hy=-4, **{**FR, 'fi': 186, 'e': (.5, -.5, -1)})), (1, dict(y=(0, 14, 28, 42), hy=4)), eq='barra', giro4=True, w=.40, esc=[('banco', .22, .80, .46)], cam='frente'),
 'Seated_Close-Grip_Concentration_Barbell_Curl': dict(post='sentado3', pz=.565, incl3=46, abre3=.30, acc='codo', eq='corta', gw=.07, w=.07, br=(-.16, -.02, -1), d0=(0, -.14, -1), d1=(0, -.66, .74), tipo=(2, 2), esc=[('banco', .18, .80, .46)], cam='antebrazo'),
 'Squat_with_Plate_Movers': sent(NU, z=.52, t=34, w=.38, pie=P(.27, ya=20), esc=[('disco-piso', (.27, -.05))]), 'Straight_Bar_Bench_Mid_Rows': dict(post='bisagra', incl=62, tarima=.46, acc='remo', eq='barra', w=.28, toca=1.10, esc=[('c', (0, .0, .42), (.60, 1.0, .08), 'tapiz'), ('c', (.24, .36, .19), (.06, .06, .38), 'tubo', 0, 'm'), ('c', (.24, -.36, .19), (.06, .06, .38), 'tubo', 0, 'm')], cam='atras-lado'),
 'Straight_Raises_on_Incline_Bench': dict(post='prono', ang=34, zp=.76, dp=.52, acc='arco', eq='corta', gw=.20, w=.20, d0=(0, -.05, -1), d1=(0, -1, .05), pul=((-1, 0, 0), (-1, 0, 0)), polo=((.6, .8, 0), (.8, 0, -.6)), r=(.97, .97), cam='lado'),
 'Weighted_Sissy_Squat': kf((0, dict(pie=P(.12, a=30, ya=4), p=(-.04, 9), t=2, n=2, hd=2, hl=('w', .34, -.30, 1.10), dl=(.2, -1, 0), ul=(0, 0, 1), el=(.5, .6, -1), hr=('c', .02, -.17, 1.30), dr=(-.9, .0, .4), ur=(0, 0, 1), er=(.8, -.3, -.8))), (1, dict(pie=P(.12, a=52, ya=4), p=(-.10, .58), t=-34, n=-20, hd=-14)), esc=[TORRE(.36, -.38, 1.5)], din=[dict(t='disco4', R=.17, en=('pec', 0, -.155, 1.30), eje=(0, 1, 0))], cierre=dict(l='puno', r='abierta'), cam='perfil'),
 'Wrist_Rotations_with_Straight_Bar': dict(post='de-pie', acc='muneca', eq='corta', w=.19, mu=(.19, -.28, 1.10), dir=(0, -1, 0), arr=(0, 0, 1), fle=(-30, 34), tipo=0, polo=(.2, 1, -.3), b=dict(g=(.2, 0, 1)), cam='antebrazo'),
}
