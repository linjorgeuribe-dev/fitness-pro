"""Tanda 4: movimientos de varias fases (olímpicos, pesas rusas, giros, suspensión) por fotogramas clave.
e['kf'] = [(tiempo 0..1, {canales})]; lo que un fotograma no dice se hereda del anterior. El cuerpo mira a -Y; lado izquierdo = +X.
Canales: p (y, z) o (x, y, z) pelvis, z=9 = de pie al máximo · t, y, lat = flexión, giro y ladeo del tronco (pelvis, lumbar, dorsal, pecho) · n, hd, hy cabeza
pie|pl|pr = punta del pie (x, y, z, talón°, apertura°) o bien m/r|ml,rl,mr,rr = muslo y pierna en grados respecto de la pelvis · rod = hacia dónde va la rodilla
h|hl|hr = mano (modo, x, y, z): 's' desde el hombro, 'w' mundo, 'c' pecho, 'q' pelvis, 'k' cabeza · d dedos · u pulgar · e codo · g pesa rusa 0 colgando / 1 apoyada
barra = (y, z) · bw = pesos (barra dada, al frente, en la nuca, arriba) · fi = giro de las manos en la barra (0 abajo, 180 arriba) · alza = clavícula."""
from tanda3 import *
CAMARAS.update({'oly': (1.25, -1.35, .30), 'oly-lado': (1.6, -.75, .26), 'frontal-alta': (.4, -1.6, .55), 'suelo-pies': (.95, -1.35, .60), 'detras': (-.6, 1.5, .34), 'lado-der': (-1.35, -.9, .36), 'suelo-der': (-1.35, -.75, .55)})
tup = lambda v: tuple(v) if isinstance(v, (tuple, list)) else v
def pchip(T, Y):
    """Interpolación cúbica sin rebasar los valores clave."""
    n = len(T)
    if n == 1: return lambda x: Y[0]
    h = [T[i + 1] - T[i] for i in range(n - 1)]; d = [(Y[i + 1] - Y[i]) / h[i] for i in range(n - 1)]; m = [0.] * n
    for i in range(1, n - 1): m[i] = 0. if d[i - 1] * d[i] <= 0 else 3 * (h[i - 1] + h[i]) / ((2 * h[i] + h[i - 1]) / d[i - 1] + (h[i] + 2 * h[i - 1]) / d[i])
    m[0] = d[0] if n == 2 else d[0] * .6; m[-1] = d[-1] if n == 2 else d[-1] * .6
    def f(x):
        x = max(T[0], min(T[-1], x)); i = max(0, min(n - 2, next((j for j in range(n - 1) if x <= T[j + 1]), n - 2))); s = (x - T[i]) / h[i]; a, b = s * s * (3 - 2 * s), s * (1 - s) ** 2
        return Y[i] * (1 - a) + Y[i + 1] * a + h[i] * (b * m[i] - s * s * (1 - s) * m[i + 1])
    return f
class Ej4(Ej3):
    def __init__(s, c, prim, sec, **k):
        super().__init__(c, prim, sec, **k); e = s.k
        if e['eq'] == 'mina':   # barra anclada en una esquina
            o = vacio('mina'); q = cil(.014, 1.50, 'acero', .75, padre=o); cil(.025, .44, 'acero', 1.70, .003, o); disco(.17, .05, 1.56, o); cil(.034, .03, 'aro', 1.60, .004, o); s.obj['mi'] = o; s.mi2 = palo('acero', .014); P = V(e['piv']); caja((P.x, P.y, .03), (.18, .18, .06), 'caja', bisel=.012)
        if e['eq'] == 'discos': s.obj['dd'] = {sd: vacio('d') for sd in s.lados()}; [disco(.16, .045, 0, o) for o in s.obj['dd'].values()]
        if e['eq'] == 'volante': o = vacio('v'); disco(.19, .04, 0, o); s.obj['vo'] = o
        if e['eq'] == 'rusa-libre': s.obj['kl'] = pesa_rusa()
        if e['eq'] == 'larga-y': s.obj['by'] = barra()
        if e['eq'] == 'rodillo-m': o = vacio('r'); cil(.019, .46, 'aro', padre=o); s.obj['ro'] = o; s.cu4 = palo('cable', .006); q = vacio('q'); disco(.10, .05, 0, q); s.obj['rq'] = q
        if e['eq'] == 'toalla': s.toa = palo('banda', .018)
        if e['eq'] == 'ez2': s.obj['e2'] = {sd: barra(medio=.13, manga=.10, R=.11, r=.0135) for sd in 'lr'}
        if e.get('cadenas'): s.cad4 = {sd: [eslabon() for _ in range(40)] for sd in s.lados()}
        if 'kf' in e: s.prep()
    def montar(s):
        e = s.k
        if e['post'] == 'kf':
            if e['eq'] == 'smith': hr = 2.3; s.riel = [caja((g * .74, 0, hr / 2), (.05, .05, hr), 'tubo', bisel=.008) for g in (1, -1)] + [caja((g * .74, 0, .02), (.07, .8, .04), 'tubo', bisel=.008) for g in (1, -1)]; fuera(*s.riel)
            if e.get('polea'): s.poner_poleas()
            p = e['post']; e['post'] = 'fk'; q = e.pop('polea', None); super().montar(); e['post'] = p
            if q: e['polea'] = q
        else: super().montar()
        for q in e.get('esc4', ()):
            t = q[0]
            if t == 'esfera': bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=40, radius=q[2], location=q[1]); o = bpy.context.object; bpy.ops.object.shade_smooth(); o.data.materials.append(mat('pelota')); s.esf = o; o.scale = q[3] if len(q) > 3 else (1, 1, 1)
            if t == 'declinado':
                a, pel = q[1], V(q[2]); R = rot(X, -90 - a); n = R @ V((0, 1, 0)); up = R @ Zv; k = pel + up * .30 + n * (s.atras(.96) + .03); caja(k, (.29, .08, 1.12), 'tapiz', R, .025); caja(k + n * .06, (.06, .05, 1.0), 'tubo', R, .008)
                for y, h in ((-.12, pel.z - .18), (.70, pel.z - .18 - .84 * math.sin(math.radians(a)))): caja((0, y, h / 2), (.06, .06, h), 'tubo', bisel=.008); caja((0, y, .02), (.46, .07, .04), 'tubo', bisel=.008)
                caja((0, .3, .05), (.06, .85, .05), 'tubo', bisel=.008)
                if len(q) > 3: [setattr(cil(.045, .5, 'tapiz'), 'location', w) for w in q[3]]
            if t == 'caja-giro': caja(q[1], q[2], q[3], rot(Zv, q[4]), .01)
            if t == 'disco-piso': o = vacio('dp'); disco(.19, .035, 0, o); o.rotation_euler = (0, math.pi / 2, 0); o.location = (*q[1], .018)
            if t in ('mancuerna-v', 'mancuerna-x'): o = mancuerna(); o.location = q[1]; o.rotation_euler = (0, math.pi / 2 if t[-1] == 'v' else 0, 0)
            if t == 'pared': o = caja((0, q[1], 1.1), (1.9, .05, 2.2), 'caja', bisel=.004); fuera(o)
    # ── preparación de los fotogramas ──
    def prep(s):
        e, c = s.k, s.c; L = []; prev = {}
        for T, d in e['kf']:
            d = dict(d)
            for a, b in (('pie', ('pl', 'pr')), ('h', ('hl', 'hr')), ('d', ('dl', 'dr')), ('u', ('ul', 'ur')), ('e', ('el', 'er')), ('g', ('gl', 'gr')), ('m', ('ml', 'mr')), ('r', ('rl', 'rr')), ('rod', ('kl', 'kr')), ('pt', ('ptl', 'ptr')), ('ab', ('abl', 'abr')), ('alza', ('zl', 'zr'))):
                if a in d: v = d.pop(a); [d.setdefault(x, v) for x in b]
            q = {**prev, **d}; [q.pop(x, None) for x in ('pb', 'eqy') if x not in d]; L.append((T, q)); prev = q
        for T, q in L:
            for a in ('t', 'y', 'lat'): v = q.get(a, 0); q[a] = tup(v) if isinstance(v, (tuple, list)) else (v,) * 4
            q.setdefault('n', q['t'][3] * .75); q.setdefault('hd', q['n'] * .6); q.setdefault('hy', 0); q.setdefault('zl', 0); q.setdefault('zr', 0); q.setdefault('gl', 0); q.setdefault('gr', 0); q.setdefault('bw', (1, 0, 0, 0)); q.setdefault('fi', 0); q.setdefault('baja4', 0)
            p = q.setdefault('p', (0, .85)); q['p'] = tuple(p) if len(p) == 3 else (0, *p)
        s.L = L
        for T, q in L:
            if q.get('ln') is not None: s.linea(q)
            q.pop('ln', None); hm, ar = q.pop('hom', None), q.pop('arod', None)
            if hm: s.tronco4(q); a, R3 = c.P['spine_03']; w = a + R3 @ (V((0, *c.H['upperarm_l'].yz)) - c.H['spine_03']); q['p'] = (q['p'][0], q['p'][1] + hm[0] - w.y, q['p'][2] + hm[1] - w.z)
            if ar: R = s.tronco4(q)[0]; w = V(q['p']) + R @ (V((0, *c.H['thigh_l'].yz)) - V((0, *c.H['pelvis'].yz))) + R @ rot(X, q['ml']) @ V((0, 0, -.4315)); q['p'] = (q['p'][0], q['p'][1] + ar[0] - w.y, q['p'][2] + ar[1] - w.z)
            if q['p'][2] >= 9: q['p'] = (*q['p'][:2], s.maxz(q))
            if q.pop('pb', None): s.pel_de_barra(q)
            y0 = q.pop('eqy', None)
            if y0 is not None:
                for _ in range(4): s.tronco4(q); b = s.punto_barra(q); q['p'] = (q['p'][0], q['p'][1] + y0 - b.y, q['p'][2]); q['p'] = (*q['p'][:2], min(q['p'][2], s.maxz(q)))
        s.modo = {}
        for sd in 'lr':
            K = 'h' + sd
            if K not in L[0][1]: continue
            ms = {q[K][0] for _, q in L}
            if len(ms) == 1: s.modo[sd] = ms.pop(); [q.__setitem__(K, q[K][1:]) for _, q in L]; continue
            s.modo[sd] = 's'
            for _, q in L:
                s.tronco4(q); h = s.homb(sd, q['z' + sd]); g, f, k, po = s.resolver(sd, q[K][0], q[K][1:], q, h); sg = sg_[sd]; q[K] = tuple(esp(g - h, sg)); q['d' + sd] = tuple(esp(f, sg)); q['u' + sd] = tuple(esp(k, sg)); q['e' + sd] = tuple(esp(po, sg))
        for sd in s.modo:
            if s.modo[sd] == 's': [q.__setitem__('L' + sd, V(q['h' + sd]).length) for _, q in L]
        for sd in 'lr':   # rodillas sin dirección en algún extremo: usan la del vecino
            b = [q['k' + sd] for _, q in L if 'k' + sd in q]; b and [q.setdefault('k' + sd, b[0]) for _, q in L]
            b = [q['p' + sd] for _, q in L if 'p' + sd in q]; b and [q.setdefault('p' + sd, b[0]) for _, q in L]
        cl = sorted({k for _, q in L for k in q}); s.C = {}; T = [t for t, _ in L]
        for k in cl:
            Y = [q.get(k) for _, q in L]; assert all(v is not None for v in Y), (k, 'falta en el primer fotograma')
            s.C[k] = [pchip(T, [v[i] for v in Y]) for i in range(len(Y[0]))] if isinstance(Y[0], tuple) else pchip(T, Y)
    def est4(s, u): return {k: tuple(f(u) for f in v) if isinstance(v, list) else v(u) for k, v in s.C.items()}
    def linea(s, q):
        """Cuerpo recto apoyado en las puntas: ln = (altura del hombro, y de la punta, altura de la punta)."""
        H = s.c.H; hz, yb, zb = q.pop('ln')[:3]; a = 66; Rf = rot(X, a); A = V((0, yb, H['ball_l'].z + zb)) - Rf @ (V((0, *H['ball_l'].yz)) - V((0, *H['foot_l'].yz))); d0 = H['upperarm_l'] - H['foot_l']; L = math.hypot(d0.y, d0.z); be = math.degrees(math.atan2(d0.y, d0.z)); al = math.degrees(math.asin(max(-1, min(1, (hz - A.z) / L)))); R = rot(X, 90 - al + be); p = A - R @ (V((0, *H['foot_l'].yz)) - H['pelvis']); q['t'] = (90 - al + be,) * 4; q['p'] = (q['p'][0], p.y, p.z); q['n'] = 90 - al - 8; q['hd'] = 90 - al - 20
        if s.k.get('fkp'): return
        x = q.get('pl', (.10,))[0], q.get('pr', (.10,))[0]; q['pl'], q['pr'] = (x[0], yb, zb, a, 0), (x[1], yb, zb, a, 0); q['kl'] = q['kr'] = (0, -.3, -1)
    def rots(s, q):
        R = [rot(X, a) @ rot(Y, l) @ rot(Zv, y) for l, a, y in zip(q['lat'], q['t'], q['y'])]; l, y = q['lat'][3], q['y'][3]; return R, rot(X, q['n']) @ rot(Y, l * .85) @ rot(Zv, y * .9 + q['hy'] * .4), rot(X, q['hd']) @ rot(Y, l * .7) @ rot(Zv, y * .8 + q['hy'])
    def tronco4(s, q): R, Rn, Rh = s.rots(q); s.c.tronco(V(q['p']), *R, Rn, Rh); return R
    def tobillo(s, sd, v): sg = sg_[sd]; x, y, z, a, ya = v; return s.pie_en(sd, V((sg * x, y, z + s.c.H['ball_l'].z)), a, ya)
    def maxz(s, q):
        if 'pl' not in q and 'pr' not in q: return q['p'][2]
        R = s.rots(q)[0][0]; H = s.c.H; L = (H['calf_l'] - H['thigh_l']).length + (H['foot_l'] - H['calf_l']).length; L *= .9975; z = 9
        for sd in 'lr':
            if 'p' + sd not in q: continue
            t = s.tobillo(sd, q['p' + sd])[0]; o = R @ (H['thigh_' + sd] - H['pelvis']); z = min(z, t.z + math.sqrt(max(L * L - (t.x - q['p'][0] - o.x) ** 2 - (t.y - q['p'][1] - o.y) ** 2, .01)) - o.z)
        return z
    def pel_de_barra(s, q):
        H = s.c.H; w = s.k['w']; La = math.sqrt(.590 ** 2 - (w - .2) ** 2); by, bz = q['barra']; s.tronco4(q); h = (s.homb('l', q['zl']) + s.homb('r', q['zr'])) / 2; sy = by - .035 if q['t'][3] > 20 else by + .06; sz = bz + math.sqrt(La ** 2 - (sy - by) ** 2); q['p'] = (q['p'][0], q['p'][1] + sy - h.y, q['p'][2] + sz - h.z)
    def punto_barra(s, q):
        H = s.c.H; a, R = s.c.P['spine_03']; w = s.k['w']; h = (s.homb('l', q['zl']) + s.homb('r', q['zr'])) / 2; W = q['bw']; g = V((q['p'][0], *q.get('barra', (0, 0)))); fr = a + R @ (V((0, -s.frente(1.40) - .012, 1.452)) - H['spine_03']); nu = a + R @ (V((0, s.atras(1.44) + .016, 1.44)) - H['spine_03']); hx = abs(s.hs['l'].x - s.hs['r'].x) / 2; ar = h + V((0, .015, math.sqrt(max(.590 ** 2 - (w - hx) ** 2, .05)) - .004 - q['baja4'])); return g * W[0] + fr * W[1] + nu * W[2] + ar * W[3]
    def resolver(s, sd, modo, v, q, h):
        """Convierte la mano al mundo: agarre, dedos, pulgar y codo."""
        P, H = s.c.P, s.c.H; sg = sg_[sd]; E = lambda k: esp(V(k), sg); g, f, k, po = E(v), E(q['d' + sd]), E(q['u' + sd]), E(q['e' + sd])
        if modo == 's': return h + g, f, k, po
        if modo == 'w': return V((v[0] * sg, v[1], v[2])), f, k, po
        b = {'c': 'spine_03', 'q': 'pelvis', 'k': 'head'}[modo]; a, R = P[b]; Rc = P['spine_03'][1] if modo == 'k' else R; return a + R @ (g - (H[b] if modo != 'k' else V((0, 0, 0)))), R @ f, R @ k, Rc @ po
    def a_kf(s, U):
        e, c = s.k, s.c; H = c.H; u = U['l'] if 'l' in s.lados() else U['r']; q = s.est4(u); err = []; L1, L2 = .4315, .4439; q['p'] = (*q['p'][:2], min(q['p'][2], s.maxz(q))); R = s.tronco4(q); p = V(q['p'])
        for sd, sg in sg_.items():
            a = p + R[0] @ (H['thigh_' + sd] - H['pelvis'])
            if 'p' + sd in q:
                v = q['p' + sd]; tb, Rf, Rb = s.tobillo(sd, v); ya = math.radians(v[4] + 4); po = V(q['k' + sd]) if 'k' + sd in q else V((math.tan(ya), -1, .1)); k, er = c.pierna(sd, tb, Rf, V((sg * po.x, po.y, po.z)), Rb)
            else:
                m, r, ab, pt = q['m' + sd], q['r' + sd], q.get('ab' + sd, 4), q.get('pt' + sd, 0); d1 = R[0] @ rot(X, m) @ rot(Y, -sg * ab) @ V((0, 0, -1)); d2 = R[0] @ rot(X, r) @ rot(Y, -sg * q.get('aj' + sd, ab)) @ V((0, 0, -1)); kn = a + d1 * L1; tb = kn + d2 * L2; fw = R[0] @ rot(X, (m + r) / 2) @ V((0, -1, 0)); Rf = R[0] @ rot(X, r + pt); k, er = c.pierna(sd, tb, Rf, (kn - (a + tb) / 2) * 10 + fw * .05)
            s.J[sd] = (a, k, tb, Rf); err.append(er)
        s.hs = {'l': None, 'r': None}; [s.homb(sd, q['z' + sd]) for sd in 'lr']; ci = {'pinza': (20, 30, 20), 'dedos': (40, 60, 30), 'puno': (62, 78, 48), 'abierta': (14, 18, 12), 'plana': (1, 2, 1), 'floja': (30, 38, 24)}; cz = e.get('cierre', 'puno')
        if 'barra' in q or max(q['bw'][1:]) > .5:
            b = s.punto_barra(q); w = e['w']; gi = math.radians(q['y'][3] if e.get('giro4') else 0); eje = V((math.cos(gi), math.sin(gi), 0))
            # brazos rectos: si la barra queda fuera de alcance, sube hasta donde llegan
            for _ in range(3):
                for sd, sg in sg_.items():
                    v = b + eje * (sg * w) - s.hs[sd]; dh2 = .5925 ** 2 - v.x ** 2 - v.y ** 2
                    if v.length > .5925 and dh2 > 0: b.z += (-math.sqrt(dh2) if v.z < 0 else math.sqrt(dh2)) - v.z
            s.K['barra'] = b; s.eje = eje; a = math.radians(q['fi']); f = V((0, -math.sin(a), -math.cos(a)))
            for sd, sg in sg_.items():
                po = V(q['e' + sd]); k = eje * (-sg * (1 if not e.get('supino') else -1)); err.append(s.pm(sd, b + eje * (sg * w), f, k, V((sg * po.x, po.y, po.z)), ci[cz] if isinstance(cz, str) else ci[cz[sd]]))
            return err
        for sd in 'lr':
            h = s.hs[sd]; v = V(q['h' + sd]); v = v.normalized() * q['L' + sd] if s.modo[sd] == 's' and v.length > .03 else v; g, f, k, po = s.resolver(sd, s.modo[sd], tuple(v), q, h); f.normalize(); k2 = (k - f * k.dot(f)).normalized(); w = g - f * AG - palma(sd, f, k2) * PG - h; mx = sum(s.largo()) * .996
            if w.length > mx and not e.get('exacto'): g = g - w * (1 - mx / w.length)
            err.append(s.pm(sd, g, f, k, po, ci[cz] if isinstance(cz, str) else ci[cz[sd]]))
        s.G4 = {'l': q['gl'], 'r': q['gr']}; s.PA = q.get('pa', 0); s.KB = q.get('kbp')
        if e.get('pies4'): s.K['barra'] = sum((s.J[sd][2] + s.J[sd][3] @ (H['ball_' + sd] - H['foot_' + sd] + V((0, .05, -.035))) for sd in 'lr'), V((0, 0, 0))) / 2; s.eje = X
        return err
    def equipo(s):
        e, K, eq = s.k, s.K, s.k['eq']; kf = e['acc'] == 'kf'
        if kf and eq == 'rusas':
            e['eq'] = '-'; super().equipo(); e['eq'] = eq
            for sd in s.lados():
                g, f, k, p = K[sd]; o = s.obj[sd]; a = math.radians(118 * s.G4[sd]); ar = -f * math.cos(a) + p * math.sin(a)
                if s.PA > 0: z = V((0, -.9, .45)).normalized(); ar = (ar * (1 - s.PA) + z * s.PA).normalized(); g = g * (1 - s.PA) + (g + p * .105 + ar * .137) * s.PA
                orientar(o, g, k, ar)
        else: super().equipo()
        med = (K['l'][0] + K['r'][0]) / 2 if 'l' in K and 'r' in K else None
        if kf and 'b' in s.obj and hasattr(s, 'eje'): orientar(s.obj['b'], K['barra'], s.eje)
        if kf and 'k1' in s.obj:
            a = -(K['l'][1] + (K['r'][1] if not e['una'] else K['l'][1])); g = med if not e['una'] else K['l'][0]
            if s.PA > 0: z = V((0, -.35, .94)); a = (a.normalized() * (1 - s.PA) + z * s.PA).normalized(); g = g + (V((0, -.01, .05)) + a * .137) * s.PA
            orientar(s.obj['k1'], g, (K['l'][0] - K['r'][0]) if not e['una'] and not e.get('asa-k') else K['l'][2], a)
        if 'mi' in s.obj: P = V(e['piv']); g = (med if not e['una'] else K['l'][0]) + V(e.get('pmi', (0, 0, 0))); d = (g - P); orientar(s.obj['mi'], P + d.normalized() * (d.length - 1.86), d); tender(s.mi2, P, P + d.normalized() * max(d.length - 1.80, .05))
        if 'dd' in s.obj:
            for sd, o in s.obj['dd'].items(): g, f, k, p = K[sd]; orientar(o, g + f * .15, p)
        if 'vo' in s.obj: d = K['l'][0] - K['r'][0]; orientar(s.obj['vo'], med, V(e['plano4']) if e.get('plano4') else s.c.P['spine_03'][1] @ V((0, 1, 0)))
        if 'ro' in s.obj: orientar(s.obj['ro'], med, X); q = med + V((0, 0, -lerp(.75, .22, s.u4))); tender(s.cu4, med, q); orientar(s.obj['rq'], q + V((0, 0, -.10)), Y)
        if 'kl' in s.obj: orientar(s.obj['kl'], V(s.KB), X, Zv)
        if 'by' in s.obj: g = med if not e['una'] else K['l'][0]; orientar(s.obj['by'], g, Y)
        if hasattr(s, 'toa'): tender(s.toa, K['l'][0], K['r'][0])
        if 'e2' in s.obj: [orientar(o, K[sd][0], V((0, 1, 0))) for sd, o in s.obj['e2'].items()]
        if hasattr(s, 'cad4'):
            for sd, L in s.cad4.items():
                q = K[sd][0]
                for i, o in enumerate(L): z = q.z - .05 - i * .034; o.hide_render = z < .024; o.location = (q.x, q.y, z); o.rotation_euler = (math.pi / 2, 0, (i % 2) * math.pi / 2)
        if e.get('asas4'):   # asas sueltas en cada mano (correas, anillas, trineo)
            if not hasattr(s, 'as4'): s.as4 = {sd: manija(.13) for sd in s.lados()}
            [orientar(o, K[sd][0], K[sd][2]) for sd, o in s.as4.items()]
        if hasattr(s, 'esf') and e.get('esf'):   # pelota que rueda con los pies
            m, dy = e['esf']; t = (s.J['l'][2] + s.J['r'][2]) / 2; s.esf.location.y = t.y + dy; s.esf.rotation_euler.x = t.y / .3
        if not hasattr(s, 'ap4'): s.ap4 = 1; s.poner_apoyo()
        if e.get('pines') and not hasattr(s, 'pin'): s.pin = 1; s.poner_pines()
    def poner_apoyo(s):
        """Bancos que se ajustan al cuerpo ya colocado: 'apoyo' bajo el pecho y 'respaldo' tras el costado."""
        for q in s.k.get('esc4', ()):
            a, R = s.c.P['pelvis']
            if q[0] == 'apoyo':
                R = rot(X, q[1]); n = R @ V((0, -1, 0)); c0 = a + R @ V((0, -(s.frente(1.15) + .04), .27)); caja(c0, (.27, .08, .78), 'tapiz', R, .025); caja(c0 + n * .065, (.06, .05, .66), 'tubo', R, .008)
                for k_ in (-.24, .24): b = c0 + n * .08 + R @ V((0, 0, k_)); caja((0, b.y, b.z / 2), (.06, .06, b.z), 'tubo', bisel=.008); caja((0, b.y, .02), (.44, .07, .04), 'tubo', bisel=.008)
            if q[0] == 'respaldo':
                R = rot(X, -90 + q[1]); up = R @ Zv; n = R @ Y; c0 = a + up * .30 + n * .215; caja(c0, (.30, .08, .84), 'tapiz', R, .025); b = c0 + n * .05 + up * .1; caja((0, b.y, b.z / 2), (.06, .06, b.z), 'tubo', bisel=.008); caja((0, b.y, .02), (.46, .30, .04), 'tubo', bisel=.008); caja((0, a.y - .04, a.z - .215), (.34, .34, .08), 'tapiz', bisel=.025); caja((0, a.y - .04, (a.z - .25) / 2), (.07, .07, a.z - .25), 'tubo', bisel=.008)
    def a_escapula(s, U):
        """Brazos rectos; solo se mueve el omóplato: adelante (protracción) o atrás (retracción)."""
        e = s.k; err = s.cuerpo(0); l1, l2 = s.largo(); L = (l1 + l2) * .99; atras = e.get('modo4') == 'atras'
        for sd in 'lr':
            sg = sg_[sd]; u = U[sd]; g_ = lerp(-10, 16, u) if not atras else lerp(-10, 18, u); s.hs[sd] = s.c.hombro(sd, rot(Zv, sg * g_ * (-1 if not atras else 1))); h = s.hs[sd]; d = s.ajuste_x(V((sg * .03, 0, 1 if not atras else -1)).normalized(), h, sg, L); k = V((-sg, 0, 0)) if e.get('tipo', 0) == 0 else V((0, -1, 0)); mu = h + d * L; po = V((sg * .5, -1, 0)) if not atras else V((sg * .3, 1, 0)); cod, w = ik(h, mu, l1, l2, po); err.append(s.poner_mano(sd, mu, w - cod, k, po))
        return err
    def a_zottman(s, U):
        """Ciclo completo: sube con la palma arriba, gira y baja con la palma abajo."""
        t = U['l']; v = suave(min(1, t / .40)) if t < .40 else 1 if t < .58 else 1 - suave(min(1, (t - .58) / .36)); s.z3 = 2 if t < .40 else lerp(2, 0, suave(min(1, (t - .40) / .16))) if t < .94 else lerp(0, 2, suave((t - .94) / .06)); return s.a_predicador({'l': v, 'r': v})
    def a_protrae(s, U): return s.a_escapula(U)
    def poner_pines(s):
        """Soportes o cadenas donde la barra descansa en la posición baja."""
        e = s.k; s.pose(s.c, 1); q = V(s.K['barra'])
        for g in (1, -1):
            x = g * .50
            if e['pines'] == 'cadena':
                [setattr(o, 'location', (x, q.y, q.z + .03 + i * .034)) or setattr(o, 'rotation_euler', (math.pi / 2, 0, (i % 2) * math.pi / 2)) or fuera(o) for i in range(46) for o in [eslabon()]]; fuera(caja((x, q.y, 2.55), (.07, 1.0, .07), 'tubo', bisel=.008))
            else: caja((x, q.y, q.z - .045), (.06, .50, .05), 'tubo', bisel=.008)
            fuera(*[caja((x, q.y + d, 1.05 if e['pines'] != 'cadena' else 1.27), (.06, .06, 2.1 if e['pines'] != 'cadena' else 2.54), 'tubo', bisel=.008) for d in (-.5 + .25 * (e['pines'] != 'cadena'),)])
    def pose(s, c, uL, uR=None): s.u4 = uL; return super().pose(c, uL, uR)
    def pto(s, q):
        if q[0] == 'cab': a, R = s.c.P['head']; return a + R @ V(q[1:])
        if q[0] == 'pec': a, R = s.c.P['spine_03']; return a + R @ (V(q[1:]) - s.c.H['spine_03'])
        return super().pto(q)
    def mover(s, d):
        t = d['t']
        if t == 'disco4': q = s.pto(d['en']); b = {'cab': 'head', 'pec': 'spine_03', 'pel': 'pelvis'}[d['en'][0]]; orientar(d['o'], q, s.c.P[b][1] @ V(d['eje']))
        elif t == 'peso-cuerda': a = s.pto(d['de']); q = a + V((0, 0, -d['l'])); tender(d['p'], a, q); orientar(d['o'], q + V((0, 0, -.10)), Y)
        elif t == 'respaldo4': a, R = s.c.P['spine_03']; q = a + R @ (V((0, s.atras(1.25) + .045, 1.20)) - s.c.H['spine_03']); d['o'].matrix_world = M.Translation(q) @ R.to_4x4(); [setattr(o, 'matrix_world', M.Translation(a + R @ (V((g * .17, .0, 1.535)) - s.c.H['spine_03'])) @ R.to_4x4()) for o, g in zip(d['h'], (1, -1))]; [tender(o, a + R @ (V((g * .17, .05, 1.54)) - s.c.H['spine_03']), a + R @ (V((g * .17, s.atras(1.25) + .05, 1.50)) - s.c.H['spine_03'])) for o, g in zip(d['p'], (1, -1))]
        elif t == 'barra-codo': q = (s.c.PM['lowerarm_l'].translation + s.c.PM['lowerarm_r'].translation) / 2; f = s.K['l'][1]; orientar(d['o'], V((0, q.y, q.z)) + s.c.P['spine_03'][1] @ V((0, -.02, .062)), X)
        elif t == 'barra-frente': a, R = s.c.P['spine_03']; q = a + R @ (V((0, -s.frente(1.40) - .012, 1.455)) - s.c.H['spine_03']); orientar(d['o'], V((0, q.y, q.z)), X)
        elif t == 'soga':
            m_ = d.get('mano'); a = V(d['de'])
            if m_: tender(d['o'], a, s.K[m_][0] + V((0, 0, -.16)))
            else: q = (s.K['l'][0] + s.K['r'][0]) / 2; lo = min(s.K['l'][0].z, s.K['r'][0].z); tender(d['o'], a, q); tender(d['o2'], q, V((q.x, q.y - .02, max(lo - .45, .05))))
        elif t == 'arnes': a, R = s.c.P['head']; q = a + R @ V((0, -.02, .15)); g = [a + R @ V((x, .0, .05)) for x in (.085, -.085)]; b = a + R @ V((0, -.11, -.02)) + V((0, -.03, -.10)); [tender(o, x, b) for o, x in zip(d['p'], g)]; tender(d['p2'], b, b + V((0, 0, -d['l'] + .12))); orientar(d['o'], b + V((0, 0, -d['l'] + .02)), Y)
        else: super().mover(d)
    def crear(s, d):
        t = d['t']; o = dict(d)
        if t == 'disco4': o['o'] = vacio('d'); disco(d.get('R', .15), .04, 0, o['o']); return o
        if t == 'peso-cuerda': o['o'] = vacio('d'); disco(.16, .05, 0, o['o']); o['p'] = palo('cable', .008); return o
        if t in ('barra-codo', 'barra-frente'): o['o'] = barra(); return o
        if t == 'soga': o['o'] = palo(d.get('mat', 'madera'), .016); o['o2'] = palo(d.get('mat', 'madera'), .016); fuera(o['o']); o['o2'].hide_render = bool(d.get('mano')); return o
        if t == 'arnes': o['o'] = vacio('d'); disco(d['R'], .05, 0, o['o']); o['p'] = [palo('cable', .009) for _ in 'lr']; o['p2'] = palo('cable', .006); return o
        if t == 'respaldo4': o['o'] = caja((0, 0, 0), (.34, .07, .80), 'tapiz', bisel=.025); o['h'] = [caja((0, 0, 0), (.10, .16, .07), 'tapiz', bisel=.02) for _ in 'lr']; o['p'] = [palo('tubo', .02) for _ in 'lr']; return o
        return super().crear(d)
