"""Patrones de movimiento 3D: postura del cuerpo + acción de los brazos + equipo. Todo en metros; el cuerpo mira hacia -Y."""
from cuerpo import *
lerp = lambda a, b, u: a + (b - a) * u
suave = lambda x: x * x * (3 - 2 * x)
sg_ = {'l': 1, 'r': -1}
_M = {}
def mat(n):
    D_ = {'pelota': ((.12, .20, .30), .45), 'acero': ((.55, .56, .6), .22, 1.), 'goma': ((.018, .019, .022), .55), 'cara': ((.032, .034, .04), .5), 'aro': ((.3, .31, .34), .3, 1.), 'tapiz': ((.022, .024, .03), .72), 'tubo': ((.2, .21, .24), .35, .8), 'cable': ((.10, .10, .115), .5), 'banda': ((.05, .22, .42), .5), 'caja': ((.05, .054, .064), .6), 'madera': ((.20, .12, .06), .6)}
    if n not in _M: _M[n] = material(n, *D_[n])
    return _M[n]
def vacio(n): e = bpy.data.objects.new(n, None); bpy.context.collection.objects.link(e); return e
def cil(r, l, m, x=0, bisel=0, padre=None):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=l, vertices=64, location=(x, 0, 0), rotation=(0, math.pi / 2, 0)); o = bpy.context.object; bpy.ops.object.shade_auto_smooth(); o.data.materials.append(mat(m))
    if bisel: b = o.modifiers.new('b', 'BEVEL'); b.width = bisel; b.segments = 3; o.modifiers.move(1, 0)
    if padre: o.parent = padre
    return o
def disco(R, t, x, e): cil(R, t, 'goma', x, .008, e); cil(R * .8, t * 1.03, 'cara', x, .002, e); cil(R * .3, t * 1.1, 'aro', x, .003, e)
def barra(medio=.62, manga=.24, R=.225, r=.014, ez=False):
    e = vacio('barra'); e['ext'] = medio + manga
    if ez:
        pts = [(-medio, 0), (-.25, 0), (-.17, -.035), (-.09, .012), (.09, .012), (.17, -.035), (.25, 0), (medio, 0)]; cu = bpy.data.curves.new('ez', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 6; sp = cu.splines.new('POLY'); sp.points.add(len(pts) - 1)
        for p, (x, z) in zip(sp.points, pts): p.co = (x, z, 0, 1)
        o = bpy.data.objects.new('ez', cu); bpy.context.collection.objects.link(o); cu.materials.append(mat('acero')); o.parent = e
    else: cil(r, 2 * medio, 'acero', padre=e)
    for g in (1, -1):
        cil(.025, manga, 'acero', g * (medio + manga / 2), .003, e); cil(.036, .025, 'acero', g * medio, .004, e); disco(R, .05, g * (medio + .045), e); cil(.034, .03, 'aro', g * (medio + .092), .004, e)
    return e
def mancuerna(R=.062, L=.075):
    e = vacio('mancuerna'); cil(.0145, .15, 'acero', padre=e)
    for g in (1, -1): cil(R, L, 'goma', g * (.066 + L / 2), .009, e); cil(R * .55, L * 1.03, 'cara', g * (.066 + L / 2), .003, e)
    return e
def pesa_rusa():
    e = vacio('rusa'); bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=32, radius=.092, location=(0, 0, -.145)); o = bpy.context.object; bpy.ops.object.shade_smooth(); o.data.materials.append(mat('goma')); o.parent = e; o.scale = (1, 1, .95)
    cu = bpy.data.curves.new('asa', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = .0155; cu.bevel_resolution = 6; sp = cu.splines.new('BEZIER'); P = [(-.062, -.10), (-.068, -.03), (-.04, 0), (.04, 0), (.068, -.03), (.062, -.10)]; sp.bezier_points.add(len(P) - 1)
    for b, (x, z) in zip(sp.bezier_points, P): b.co = (x, 0, z); b.handle_left_type = b.handle_right_type = 'AUTO'
    a = bpy.data.objects.new('asa', cu); bpy.context.collection.objects.link(a); cu.materials.append(mat('acero')); a.parent = e; return e
def caja(c, d, m, R=None, bisel=.02):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 0)); o = bpy.context.object; o.scale = d; bpy.ops.object.transform_apply(location=False, scale=True); o.data.materials.append(mat(m)); b = o.modifiers.new('b', 'BEVEL'); b.width = min(bisel, min(d) * .45); b.segments = 5; bpy.ops.object.shade_auto_smooth()
    o.matrix_world = M.Translation(V(c)) @ (R or M.Identity(3)).to_4x4(); return o
def manija(l): e = vacio('manija'); cil(.0135, l, 'aro', padre=e); return e
def eslabon():
    bpy.ops.mesh.primitive_torus_add(major_radius=.024, minor_radius=.0075, major_segments=20, minor_segments=8); o = bpy.context.object; bpy.ops.object.shade_smooth(); o.data.materials.append(mat('acero')); return o
def palo(m, r): o = cil(r, 1, m); o['palo'] = 1; return o
def tender(o, a, b):
    d = b - a; o.matrix_world = M.Translation((a + b) / 2) @ d.to_track_quat('Z', 'Y').to_matrix().to_4x4() @ M.Diagonal((1, 1, max(d.length, .001), 1))
def orientar(o, p, eje, arriba=None):
    """Coloca el objeto (eje largo = X local) con su Z local lo más cerca posible de `arriba`."""
    x = eje.normalized(); z = arriba or Zv; z = z - x * z.dot(x); z = z.normalized() if z.length > 1e-3 else x.orthogonal().normalized(); o.matrix_world = M.Translation(p) @ M((x, z.cross(x), z)).transposed().to_4x4()

class Ej:
    """cfg: post (postura), acc (acción), eq (equipo) y parámetros. pose(c, u) o pose(c, uIzq, uDer) para los alternados."""
    def __init__(s, c, prim, sec, **k):
        s.k = dict(w=.4, g=0, codo=None, una=False, alt=False, extra=None, cam=None); s.k.update(k); s.c = c; s.obj = {}; s.lin = []; s.hs = {'l': None, 'r': None}; eq = s.k['eq']; e = s.k
        P = np.array([v.co for v in c.body.data.vertices]); s.frente = lambda z: -P[(np.abs(P[:, 2] - z) < .03) & (np.abs(P[:, 0]) < .1), 1].min(); s.atras = lambda z: P[(np.abs(P[:, 2] - z) < .03) & (np.abs(P[:, 0]) < .1), 1].max()
        if eq in ('barra', 'ez', 'corta', 'smith'):
            s.obj['b'] = barra(ez=eq == 'ez', **({} if eq in ('barra', 'smith') else dict(medio=.40, manga=.17, R=.13, r=.0135)))
        if eq == 'larga':
            o = vacio('larga'); q = cil(.014, 1.45, 'acero', .725, padre=o); cil(.025, .45, 'acero', 1.66, .003, o); disco(.17, .05, 1.60, o); disco(.17, .05, 1.66, o); cil(.034, .03, 'aro', 1.71, .004, o); caja((0, 1.18, .03), (.16, .12, .06), 'caja', bisel=.012); s.obj['g'] = o
        if eq == 'hexagonal':
            o = vacio('hex'); P6 = [(.58, 0), (.33, .34), (-.33, .34), (-.58, 0), (-.33, -.34), (.33, -.34), (.58, 0)]; cu = bpy.data.curves.new('hex', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = .015; cu.bevel_resolution = 5; sp = cu.splines.new('POLY'); sp.points.add(6)
            for q, (x, y) in zip(sp.points, P6): q.co = (x, y, 0, 1)
            a = bpy.data.objects.new('hex', cu); bpy.context.collection.objects.link(a); cu.materials.append(mat('acero')); a.parent = o
            for g in (1, -1): cil(.025, .22, 'acero', g * .69, .003, o); disco(.225, .05, g * .66, o); b = cil(.0155, .68, 'acero', 0); b.rotation_euler = (math.pi / 2, 0, 0); b.location = (g * .33, 0, 0); b.parent = o
            s.obj['h'] = o
        s.act = ('r',) if e['una'] == 'r' else ('l',) if e['una'] else ('l', 'r')
        for sd in 'lr':
            if sd not in s.act: continue
            if eq == 'mancuernas': s.obj[sd] = mancuerna()
            if eq == 'rusas': s.obj[sd] = pesa_rusa()
        if eq == 'mancuerna2': s.obj['m'] = mancuerna(.075, .085)
        if eq == 'disco': o = vacio('disco'); disco(.2, .04, 0, o); s.obj['d'] = o
        if eq == 'polea': s.asas = [manija(.13 if e['una'] or len(e['polea']) > 1 else 2 * e['w'] + .14) for _ in e['polea']]
        s.montar()
    # ── posturas ──
    def montar(s):
        p, e = s.k['post'], s.k; t = .46
        if p == 'banco':
            th = e.get('ang', 0); s.R = rot(X, -90 + th); s.R2 = s.R
            if th == 0:
                caja((0, .36, t - .04), (.29, 1.18, .08), 'tapiz', bisel=.025); caja((0, .36, t - .1), (.06, 1.05, .05), 'tubo', bisel=.008)
                for y in (-.08, .78): caja((0, y, .18), (.06, .06, .34), 'tubo', bisel=.008); caja((0, y, .02), (.46, .07, .04), 'tubo', bisel=.008)
                s.pel = V((0, 0, t + s.atras(.96) - .012)); s.R = rot(X, -88); s.R2 = rot(X, -93)
            elif th > 0:
                s.pel = V((0, 0, t + .115)); n = s.R @ V((0, 1, 0)); up = s.R @ Zv; q = s.pel + up * .30 + n * (s.atras(1.3) + .045); caja(q, (.29, .08, .86), 'tapiz', s.R, .025); caja((0, -.06, t - .04), (.32, .36, .08), 'tapiz', bisel=.025)
                caja((0, -.05, .2), (.06, .06, .36), 'tubo', bisel=.008); caja((0, .34, .23), (.06, .06, .48), 'tubo', rot(X, -14), .008)
                for y in (-.12, .44): caja((0, y, .02), (.46, .07, .04), 'tubo', bisel=.008)
                caja((0, .16, .06), (.06, .56, .05), 'tubo', bisel=.008)
            else:
                s.pel = V((0, 0, .70)); n = s.R @ V((0, 1, 0)); up = s.R @ Zv; q = s.pel + up * .30 + n * (s.atras(.96) + .03); caja(q, (.29, .08, 1.12), 'tapiz', s.R, .025); caja(q + n * .06, (.06, .05, 1.0), 'tubo', s.R, .008)
                for y, h in ((-.12, .52), (.72, .28)): caja((0, y, h / 2), (.06, .06, h), 'tubo', bisel=.008); caja((0, y, .02), (.46, .07, .04), 'tubo', bisel=.008)
                caja((0, .3, .05), (.06, .85, .05), 'tubo', bisel=.008); s.rod = [cil(.045, .5, 'tapiz'), cil(.045, .5, 'tapiz')]
        elif p == 'pie': pass
        elif p == 'piso': s.R = rot(X, -90); s.R2 = s.R; s.pel = V((0, 0, s.atras(.96) - .008))
        elif p == 'sentado':
            s.pel = V((0, 0, t + .105)); caja((0, -.03, t - .04), (.34, .40, .08), 'tapiz', bisel=.025); caja((0, -.03, .21), (.06, .06, .38), 'tubo', bisel=.008); caja((0, .1, .02), (.46, .07, .04), 'tubo', bisel=.008); caja((0, -.17, .02), (.46, .07, .04), 'tubo', bisel=.008); caja((0, -.03, .02), (.06, .3, .04), 'tubo', bisel=.008)
            if e.get('respaldo'): caja((0, s.atras(1.25) + .05 - c0y(s), t + .42), (.29, .07, .66), 'tapiz', rot(X, -3), .025); caja((0, .17, t - .06), (.05, .22, .05), 'tubo', bisel=.008)
        elif p == 'rodilla-banco': caja((.13, -.10, t - .04), (.29, 1.2, .08), 'tapiz', bisel=.025); [(caja((.13, y, .2), (.06, .06, .36), 'tubo', bisel=.008), caja((.13, y, .02), (.44, .07, .04), 'tubo', bisel=.008)) for y in (-.52, .34)]
        elif p == 'plancha':
            if e.get('manos', 0): caja((0, e['yb'], e['manos'] - .04), (1.0, .32, .08), 'tapiz', bisel=.025); [caja((x, e['yb'], (e['manos'] - .08) / 2), (.05, .24, e['manos'] - .08), 'tubo', bisel=.008) for x in (-.4, .4)]
            if e.get('pies', 0): caja((0, 1.06, e['pies'] - .04), (.7, .34, .08), 'tapiz', bisel=.025); [caja((x, 1.06, (e['pies'] - .08) / 2), (.05, .26, e['pies'] - .08), 'tubo', bisel=.008) for x in (-.28, .28)]
        if e.get('cajon'): h = e['cajon']; caja((0, e.get('ycajon', .36), h / 2), (.46, .36, h), 'caja', bisel=.015)
        if e.get('tarima'): caja((0, -.06, e['tarima'] / 2), (1.0, .52, e['tarima']), 'caja', bisel=.012)
        x = e['extra']
        if x in ('banda-piso', 'banda-techo'): s.lin += [(palo('banda', .009), sd) for sd in 'lr']
        if x == 'cadena': s.cad = {sd: [eslabon() for i in range(48)] for sd in 'lr'}
        if e['eq'] == 'smith': hr = 1.6 if p == 'banco' else 2.12; s.riel = [caja((g * .74, 0, hr / 2), (.05, .05, hr), 'tubo', bisel=.008) for g in (1, -1)] + [caja((g * .74, 0, .02), (.07, .8, .04), 'tubo', bisel=.008) for g in (1, -1)]
        if e.get('polea'): s.pol = [V(q) for q in e['polea']]; s.cab = [palo('cable' if e['eq'] != 'banda' else 'banda', .005 if e['eq'] != 'banda' else .009) for _ in s.pol]; [(caja((q.x, q.y, .05), (.12, .16, .10), 'caja', bisel=.012), setattr(cil(.032, .03, 'aro', 0, .004), 'location', q)) for q in s.pol if q.z < .3 and e['eq'] != 'banda']
    def cuerpo(s, u):
        c, p, e = s.c, s.k['post'], s.k; I = M.Identity(3); err = []
        def pies(x, y, ab, polo, z=None, Rf=None):
            for sd, g in sg_.items(): err.append(c.pierna(sd, V((g * x, y, (c.H['foot_l'].z if z is None else z))), Rf or rot(Zv, g * ab), V((g * polo[0], polo[1], polo[2])))[1])
        if p == 'de-pie':
            f = e.get('flex', 0); L = rot(X, e.get('incl', 0)); c.tronco(c.H['pelvis'] + V((0, .04 * f, -.006 - .07 * f)), L, L, L, L, I, rot(X, e.get('cabeza', 4))); pies(.17, -.02, 12, (.25, -1, 0))
        elif p == 'sentado': c.tronco(s.pel, I, I, I, I, I, rot(X, e.get('cabeza', 3))); pies(.20, -.43, 12, (.25, -.6, 1))
        elif p == 'banco' and e.get('ang', 0) >= 0: c.tronco(s.pel, s.R, s.R, s.R2, s.R2, rot(X, -88 + e.get('ang', 0)), rot(X, -86 + e.get('ang', 0) * 1.0)); pies(.30, -.42, 14, (.35, -.6, 1))
        elif p == 'banco':
            c.tronco(s.pel, s.R, s.R, s.R, s.R, s.R, s.R); pies(.13, -.47, 5, (.2, -.7, 1), z=.36)
            for o, q in zip(s.rod, ((0, -.47 - .085, .44), (0, -.36, .60))): o.location = q
        elif p == 'piso': c.tronco(s.pel, s.R, s.R, s.R, s.R, s.R, s.R); pies(.17, -.50, 10, (.2, -.4, 1))
        elif p == 'bisagra':
            R = rot(X, e.get('incl', 62)); c.tronco(V((0, .23, .845 + e.get('tarima', 0))), R, R, R, R, rot(X, e.get('incl', 62) * .72), rot(X, e.get('incl', 62) * .5)); pies(e.get('pie', .17), -.02, 10, (.25, -1, 0), z=c.H['foot_l'].z + e.get('tarima', 0))
        elif p == 'rodilla-banco':
            R = rot(X, 80); c.tronco(V((.03, .22, .935)), R, R, R, R, rot(X, 66), rot(X, 50)); err.append(c.pierna('r', V((-.24, .20, c.H['foot_l'].z)), rot(Zv, -10), V((-.2, -1, 0)))[1]); err.append(c.pierna('l', V((.13, .60, .535)), rot(X, 168), V((0, -.6, -1)))[1])
        s.hs = {sd: None for sd in 'lr'}; return err
    # ── manos ──
    def mano(s, sd, g, f, tipo, polo, puno=True):
        """tipo 0 = prono, 1 = neutro, 2 = supino (admite valores intermedios)."""
        f = f.normalized(); a = math.radians(90 * tipo); sg = sg_[sd]; k = -X * sg * math.cos(a) + f.cross(X) * math.sin(a); _, er = s.c.brazo(sd, s.hs[sd], g, f, k, polo, (62, 78, 48) if puno else (1, 2, 1) if s.k['post'] == 'plancha' else (6, 8, 6)); s.K[sd] = (g, f, k, palma(sd, f, k)); return er
    def libre(s, sd, donde='cadera'):
        """Brazo que no trabaja: mano apoyada en la cadera o colgando."""
        sg = sg_[sd]; a, R = s.c.P['pelvis'];
        if donde == 'cadera' and s.k['post'] in ('de-pie', 'sentado'): g = a + V((sg * .175, -.055, .075)); return s.mano(sd, g, V((-sg * .55, -.55, -.62)), 1.25, V((sg, .75, 0)), False)
        h = s.hs[sd]; q = a + R @ V((sg * .13, -.13, .10)); return s.mano(sd, q, (R @ V((-sg * .8, 0, -.45))), 0, V((sg, 0, 0)) + (R @ V((0, .4, 0))), False)
    def alto_max(s, x, dy=.05):
        H = s.c.H; L = (H['calf_l'] - H['thigh_l']).length + (H['foot_l'] - H['calf_l']).length; return H['foot_l'].z + math.sqrt((L * .998) ** 2 - (x - H['thigh_l'].x) ** 2 - dy ** 2) + .004
    def homb(s, sd, alza=0): s.hs[sd] = s.c.hombro(sd, rot(Y, -sg_[sd] * alza)); return s.hs[sd]
    # ── acciones ──
    def pose(s, c, uL, uR=None):
        e = s.k; uR = uL if uR is None else uR; U = {'l': uL, 'r': uR}; s.K = {}; err = getattr(s, 'a_' + e['acc'])(U); s.equipo(); return [round(x, 3) for x in err]
    def lados(s): return s.act
    def a_press(s, U):
        e, c = s.k, s.c; err = s.cuerpo(0); a, R = c.P['spine_03']; zb = e.get('toca', 1.275); q = a + R @ (V((0, -s.frente(zb), zb)) - c.H['spine_03']); eq = e['eq']; doble = eq in ('mancuernas', 'rusas'); [s.homb(sd) for sd in 'lr']; hz, hy = s.hs['l'].z, s.hs['l'].y
        for sd in 'lr':
            sg = sg_[sd]
            if sd not in s.lados(): err.append(s.libre(sd, 'abdomen')); continue
            w = 1 - U[sd]; w0 = e['w']; pol = V((sg * .8, -.62, -.55)) if e['codo'] is None else V((sg * e['codo'][0], e['codo'][1], e['codo'][2]))
            if doble:
                bajo = V((sg * (.33 if e['g'] < .5 else .315), q.y - .0, max(hz + .045, .405 if s.k['post'] == 'piso' else 0))); alto = V((sg * .15, hy - .01, hz + .575))
            else:
                d = max(w0 - .2, 0); reach = math.sqrt(max(.594 ** 2 - d * d, .1)); bajo = V((sg * w0, q.y, q.z + .016 + e.get('tope', 0))); alto = V((sg * w0, hy - .015, hz + reach))
                if s.k['post'] == 'piso': bajo.z = max(bajo.z, .405)
                if eq == 'smith': bajo.y = alto.y = (q.y + hy) / 2 - .02
            g = V((bajo.x + (alto.x - bajo.x) * w, bajo.y + (alto.y - bajo.y) * w ** .8, bajo.z + (alto.z - bajo.z) * w)); err.append(s.mano(sd, g, V((0, .3 if e['g'] != 1 else .12, 1)), e['g'], pol))
        return err
    def a_militar(s, U):
        e, c = s.k, s.c; err = s.cuerpo(0); doble = e['eq'] in ('mancuernas', 'rusas', 'polea', 'banda')
        for sd in 'lr':
            sg = sg_[sd]; u = U[sd]; h = s.homb(sd, 16 * u if sd in s.lados() else 0); h0 = c.P['spine_03'][0] + c.P['spine_03'][1] @ (c.H['upperarm_' + sd] - c.H['spine_03'])
            if sd not in s.lados(): err.append(s.libre(sd)); continue
            g_ = e['g']; pol = V((sg * .5, -.35, -1))
            if e.get('nuca'): bajo, alto = V((sg * .40, h0.y + .125, h0.z + .10)), V((sg * .40, h0.y + .02, h.z + .545)); y = lerp(bajo.y, alto.y, u ** 1.6); pol = V((sg * .7, .1, -1))
            elif doble:
                x0 = {1: .27}.get(g_, .34); bajo, alto = V((sg * x0, h0.y - .05, h0.z + .06)), V((sg * .17, h0.y, h.z + .575)); y = lerp(bajo.y, alto.y, u)
                if e.get('arnold'): bajo = V((sg * .15, h0.y - .20, h0.z + .02)); g_ = lerp(2, 0, suave(min(1, u * 1.25))); y = lerp(bajo.y, alto.y, suave(min(1, u * 1.3))); pol = V((sg * lerp(.1, .7, u), -.5, -1)); 
                elif e['eq'] == 'rusas': bajo = V((sg * .20, h0.y - .13, h0.z + .0)); y = lerp(bajo.y, alto.y, u ** .8); g_ = lerp(1.2, .3, u)
            else:
                bajo, alto = V((sg * e['w'], h0.y - .165, h0.z + .035)), V((sg * e['w'], h0.y - .0, h.z + math.sqrt(.594 ** 2 - max(e['w'] - .2, 0) ** 2) - .012)); y = lerp(bajo.y, alto.y, u ** 2.6)
            if e['eq'] == 'smith': y = h0.y - .15
            x = lerp(bajo.x, alto.x, u) + (sg * .10 * math.sin(math.pi * u) if e.get('arnold') or e['eq'] == 'rusas' else 0); err.append(s.mano(sd, V((x, y, lerp(bajo.z, alto.z, u))), V((0, .22 if g_ < .7 else .08, 1)), g_, pol))
        return err
    def a_curl(s, U):
        e, c = s.k, s.c; err = s.cuerpo(0); l1 = (c.H['lowerarm_l'] - c.H['upperarm_l']).length; l2 = (c.H['hand_l'] - c.H['lowerarm_l']).length; bar = e['eq'] in ('barra', 'corta', 'ez', 'polea', 'disco') and not e['una']
        for sd in 'lr':
            sg = sg_[sd]; u = U[sd]; h = s.homb(sd, -5)
            if sd not in s.lados(): err.append(s.libre(sd)); continue
            an = math.radians(lerp(21 if bar else 9, 134 if e['g'] > .6 else 122, u)); d = V((0, -math.sin(an), -math.cos(an))); gw = e['w']; bx = (gw - .203) * .9 if bar else .06
            br = V((sg * max(min(bx, .28), -.18 if bar else 0), lerp(-.07 if bar else -.0, -.15 if bar else -.10, u ** 1.5), -1)).normalized(); mu = h + br * l1
            yaw = e.get('giro', 0) * (math.sin(an) if an < math.pi / 2 else 1)
            if bar: dx = max(-.8, min(.8, (sg * gw - mu.x) / l2)); d = V((dx, d.y * math.sqrt(1 - dx * dx), d.z * math.sqrt(1 - dx * dx)))
            elif yaw: d = rot(Zv, sg * yaw) @ d
            tipo = e['g'] if not e.get('supina') else lerp(1, 2, suave(min(1, u * 1.8))); f = rot(X, -8 if tipo > .6 else 4) @ V((0 if bar else d.x, d.y, d.z)); a = math.radians(90 * tipo); k = -X * sg * math.cos(a) + f.normalized().cross(X) * math.sin(a)
            g = mu + d * l2 + f.normalized() * AG + palma(sd, f.normalized(), k) * PG; err.append(s.mano(sd, g, f, tipo, V((sg * .1, 1, -.1))))
        return err
    def a_remo(s, U):
        e, c = s.k, s.c; err = s.cuerpo(0); a, R = c.P['spine_03']; zb = e.get('toca', 1.12); eq = e['eq']
        for sd in 'lr':
            sg = sg_[sd]; u = U[sd]; h = s.homb(sd); trab = sd in s.lados()
            if e['post'] == 'rodilla-banco' and sd == 'l': err.append(s.mano(sd, V((h.x - .02, h.y - .05, .46)), V((0, -1, 0)), 0, V((sg * .4, 1, .2)), False)); continue
            if not trab and not (e['post'] == 'rodilla-banco'): err.append(s.libre(sd, 'muslo')); continue
            q = a + R @ (V((0, -s.frente(zb) - .028, zb)) - c.H['spine_03']); w0 = e['w'] if eq not in ('mancuernas', 'rusas') else .25
            if e['post'] == 'rodilla-banco': w0 = .23
            x0 = c.P['pelvis'][0].x + sg * w0 if e['post'] == 'rodilla-banco' else sg * w0; d = abs(x0 - h.x); L = .59; bajo = V((x0, h.y + (.02 if eq != 'larga' else .0), h.z - math.sqrt(L * L - d * d))); alto = V((x0, q.y, q.z))
            if eq in ('mancuernas', 'rusas'): alto = V((x0, a.y + (R @ V((0, 0, zb - c.H['spine_03'].z))).y, h.z - .10)) ; alto.y = max(alto.y, h.y + .16)
            if eq == 'larga': off = {'l': -.045, 'r': .045}[sd] if not e.get('asa') else 0; bajo.y += off; alto = V((x0, bajo.y + .05, bajo.z + .30))
            g = V((lerp(bajo.x, alto.x, u), lerp(bajo.y, alto.y, u ** 1.2), lerp(bajo.z, alto.z, u))); fd = V((0, lerp(0, .35, u) if eq != 'larga' else 0, -1)); err.append(s.mano(sd, g, fd, e['g'], (R @ V((0, 1, 0))) + V((sg * e.get('abre', .35), .25, 0))))
        return err
    def a_triceps(s, U):
        """Hombro fijo y codo como bisagra: press francés (acostado) y extensión sobre la cabeza (de pie o sentado)."""
        e, c = s.k, s.c; err = s.cuerpo(0); l1 = (c.H['lowerarm_l'] - c.H['upperarm_l']).length; l2 = (c.H['hand_l'] - c.H['lowerarm_l']).length; pie = e['post'] in ('de-pie', 'sentado'); par = e['eq'] in ('barra', 'corta', 'ez', 'cuerda', 'mancuerna2', 'polea') and not e['una']
        for sd in 'lr':
            sg = sg_[sd]; u = U[sd]
            if sd not in s.lados(): s.homb(sd); err.append(s.libre(sd, 'cadera' if pie else 'abdomen')); continue
            h = s.homb(sd, 22 if pie else 4); b = math.radians(lerp(6, e.get('hasta', 118 if not pie else 128), u)); gw = e['w'] if par else .2; br = V((sg * (gw - .2) * (.55 if par else 0) - (sg * .10 if pie else 0), .10 if not pie else -.06 - .10 * u, 1)).normalized(); mu = h + br * l1; d = V((0, math.sin(b), math.cos(b)))
            if par: dx = max(-.7, min(.7, (sg * gw - mu.x) / l2)); q = math.sqrt(1 - dx * dx); d = V((dx, d.y * q, d.z * q))
            f = rot(X, 6) @ V((0, d.y, d.z)).normalized(); a = math.radians(90 * e['g']); k = -X * sg * math.cos(a) + f.cross(X) * math.sin(a); g = mu + d * l2 + f * AG + palma(sd, f, k) * PG; err.append(s.mano(sd, g, f, e['g'], V((sg * .05, -1, .1)) if pie else V((sg * .05, -1, .25))))
        return err
    def a_sentadilla(s, U):
        e, c = s.k, s.c; u = U['l']; I = M.Identity(3); eq = e['eq']; bar = eq in ('barra', 'smith'); prof = e.get('prof', .505); fi = lerp(4 if bar else 2, e.get('incl', 41 if bar else 34), u); R = rot(X, fi); z = lerp(min(.930, s.alto_max(e.get('pie', .225), .05 + abs(e.get('adel', 0)) * .75)), prof, u); bar0 = V((0, s.atras(1.44) + .016, 1.44)); med = -.075
        ref = bar0 if bar else V((0, .0, 1.30)); y = med + (.02 if not bar else 0) - (R @ (ref - c.H['pelvis'])).y
        if eq == 'smith': y = lerp(0, y, .8) - .0
        c.tronco(V((0, y, z)), rot(X, fi + 6 * u), R, R, R, rot(X, fi * .62), rot(X, fi * .35)); err = []; a, _ = c.P['spine_03']; b = a + R @ (bar0 - c.H['spine_03']); st = e.get('pie', .225); ab = e.get('punta', 18)
        for sd, sg in sg_.items():
            zst = c.H['foot_l'].z; err.append(c.pierna(sd, V((sg * st, -.02 + (e.get('adel', 0)), zst)), rot(Zv, sg * ab), V((sg * math.tan(math.radians(ab + 5)), -1, .12)))[1]); h = s.homb(sd, 6 if bar else 0)
            if bar: s.K['barra'] = b; er = s.mano(sd, b + V((sg * .40, 0, 0)), R @ V((0, .35, 1)), 0, R @ V((sg * .45, .38, -1)))
            elif eq == 'mancuernas': er = s.mano(sd, h + V((sg * .14, 0, -.575)), V((0, 0, -1)), 1, V((sg * .2, 1, 0)))
            elif eq == 'banda': er = s.mano(sd, h + R @ V((sg * .03, -.10, .03)), R @ V((0, .2, 1)), 0, R @ V((sg * .5, -.2, -1)))
            else: t = suave(min(1, u * 1.4)); an = math.radians(lerp(8, 88, t)); er = s.mano(sd, h + V((0, -math.sin(an), -math.cos(an))) * .585, V((0, -math.sin(an), -math.cos(an))), 0, V((sg * .3, .4, -1)), False)
            err.append(er)
        return err
    def a_peso_muerto(s, U):
        e, c = s.k, s.c; u = U['l']; H = c.H; T = e.get('tarima', 0); f0 = e.get('incl', 60); fi = lerp(f0, 0, suave(u) * .35 + u * .65); R = rot(X, fi); w = e['w']; hx = H['upperarm_l'].x; neutro = e['g'] == 1; La = math.sqrt(.592 ** 2 - (w - hx) ** 2); z0 = e.get('ini', .225); yb = lerp(-.125, -.150, u) if not neutro else -.03
        dh = R @ (H['upperarm_l'] - H['pelvis']); zt = min(H['pelvis'].z - .012, s.alto_max(e.get('pie', .15), .06)) + T + (H['upperarm_l'] - H['pelvis']).z - math.sqrt(La * La - .10 ** 2); bz = lerp(z0, zt, u); sy = lerp(yb - .035, -.02, u ** 1.5) if not neutro else lerp(-.06, -.02, u); sz = bz + math.sqrt(La * La - min((sy - yb) ** 2, .04)); p = V((0, sy - dh.y, sz - dh.z)); c.tronco(p, R, R, R, R, rot(X, fi * .7), rot(X, fi * .45)); err = []; st = e.get('pie', .15); ab = e.get('punta', 8); s.K['bz'] = V((0, yb, bz))
        for sd, sg in sg_.items():
            err.append(c.pierna(sd, V((sg * st, .03, H['foot_l'].z + T)), rot(Zv, sg * ab), V((sg * math.tan(math.radians(ab + 6)), -1, .1)))[1]); s.homb(sd); err.append(s.mano(sd, V((sg * w, yb, bz)), V((0, .0, -1)), e['g'], V((sg * .4, 1, 0))))
        return err
    def a_lagartija(s, U):
        e, c = s.k, s.c; u = U['l']; H = c.H; hm, hp = e.get('manos', 0), e.get('pies', 0); A = V((0, 1.06, .150 + hp)); d0 = H['upperarm_l'] - H['foot_l']; L = math.hypot(d0.y, d0.z); be = math.degrees(math.atan2(d0.y, d0.z)); w = e['w']; La = .565
        sube = hm + .03 + math.sqrt(La ** 2 - (w - H['upperarm_l'].x) ** 2) - .055 - (.035 if hp or e['g'] == 2 else 0); baja = hm + (.215 if hp else .175); hz = lerp(sube, baja, u); al = math.degrees(math.asin(max(-1, min(1, (hz - A.z) / L)))); R = rot(X, 90 - al + be); al0 = math.asin(max(-1, min(1, (baja - A.z) / L)))
        p = A - R @ (V((0, H['foot_l'].y, H['foot_l'].z)) - H['pelvis']); c.tronco(p, R, R, R, R, rot(X, 90 - al - (18 if hp else 8)), rot(X, 90 - al - (34 if hp else 20))); err = []; yh = e['yb'] if hm else A.y - L * math.cos(al0) + .055; s.K['yh'] = V((0, A.y - L * math.cos(al0), 0))
        for sd, sg in sg_.items():
            err.append(c.pierna(sd, A + V((sg * .10, 0, 0)), rot(X, 72 - al * .5), V((0, -.2, -1)), rot(X, 8))[1]); s.homb(sd); inv = e['g'] == 2; err.append(s.mano(sd, V((sg * w, yh, hm + .014)), V((-sg * .12, -1, 0)) if not inv else V((sg * .15, 1, 0)), 0 if not inv else 2, V((sg * e.get('abre', .8), .8, .35)), False))
        return err
    # ── equipo ──
    def equipo(s):
        e, K, eq = s.k, s.K, s.k['eq']; med = lambda: (K['l'][0] + K['r'][0]) / 2; ext = .66
        if 'b' in s.obj:
            q = K.get('barra') or med(); f = K['l'][1]; orientar(s.obj['b'], q, X, f if eq == 'ez' else None); s.B = q
            if eq == 'smith': [setattr(o, 'location', (o.location.x, q.y if i < 2 else q.y, o.location.z)) for i, o in enumerate(s.riel)]
        if eq == 'mancuernas': [orientar(s.obj[sd], K[sd][0], K[sd][2]) for sd in s.lados()]
        if eq == 'rusas':
            for sd in s.lados(): g, f, k, p = K[sd]; orientar(s.obj[sd], g, k, Zv if f.z < -.3 else (p * .85 + f * .5) * 1)
        if eq == 'mancuerna2': q = med(); f = K['l'][1]; s.obj['m'].matrix_world = M.Translation(q + f * .035) @ f.to_track_quat('X', 'Y').to_matrix().to_4x4()
        if eq == 'larga': g = (sum((K[sd][0] for sd in s.lados()), V((0, 0, 0))) / len(s.lados())); g = V((0, g.y, g.z - (.03 if e.get('asa') else 0))); a = V((0, 1.18, .05)); orientar(s.obj['g'], a, g - a)
        if eq == 'hexagonal': s.obj['h'].location = K['bz']
        if eq == 'disco': orientar(s.obj['d'], med() + K['l'][1] * .0, X)
        if e.get('polea'):
            pts = [med()] if len(s.pol) == 1 and not e['una'] else [K[sd][0] for sd in s.lados()]
            for o, a, b in zip(s.cab, s.pol, pts): tender(o, a, b)
            for o, q, sd in zip(getattr(s, 'asas', []), pts, s.lados()): orientar(o, q, X if len(pts) == 1 and not e['una'] else K[sd][2])
            if eq == 'cuerda' and not e['una']:
                if not hasattr(s, 'cu'): s.cu = [palo('cable', .011) for _ in 'lr']
                n = pts[0] + (s.pol[0] - pts[0]).normalized() * .10; tender(s.cab[0], s.pol[0], n); [tender(o, n, K[sd][0] + K[sd][2] * .06) for o, sd in zip(s.cu, 'lr')]
        x = e['extra']
        if x:
            B = s.B
            for o, sd in s.lin: q = B + X * sg_[sd] * (.575 if eq in ('barra', 'smith') else .37); tender(o, V((q.x, q.y, .02 if x == 'banda-piso' else 2.35)), q)
            if x == 'cadena':
                for sd, L in s.cad.items():
                    q = B + X * sg_[sd] * .575
                    for i, o in enumerate(L): z = q.z - .03 - i * .034; o.hide_render = z < .024; o.location = (q.x, q.y, z); o.rotation_euler = (math.pi / 2, 0, (i % 2) * math.pi / 2)
def c0y(s): return s.c.H['pelvis'].y
CAMARAS = {'frente': (1, -1.42, .34), 'atras': (1.0, 1.32, .36), 'banco': (1, -1.42, .72), 'atras-der': (-1.0, 1.32, .5), 'lado': (1.35, -.75, .42), 'lado-atras': (1.35, .75, .42), 'plancha': (1.25, -.85, .5)}
