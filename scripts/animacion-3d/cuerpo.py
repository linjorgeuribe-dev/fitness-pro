"""Cuerpo 3D (datos CC0 de MakeHuman/MPFB), esqueleto, zonas musculares y utilidades de postura para Blender (bpy)."""
import bpy, json, gzip, math, os
import numpy as np
from mathutils import Vector as V, Matrix as M, Quaternion as Q
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'datos')
PV = os.environ.get('PV', '0') == '1'
SIDES = (('l', 1), ('r', -1))

def cargar():
    vs, groups, g = [], {}, None
    for l in open(f'{D}/3dobjs/base.obj', encoding='utf-8'):
        if l.startswith('v '): vs.append([float(x) for x in l.split()[1:4]])
        elif l.startswith('g '): g = l.split()[1]; groups.setdefault(g, [])
        elif l.startswith('f '): groups[g].append([int(t.split('/')[0]) - 1 for t in l.split()[1:]])
    v = np.array(vs)
    def target(name, w):
        for l in gzip.open(f'{D}/targets/macrodetails/{name}.target.gz', 'rt'):
            if l[0] == '#' or not l.strip(): continue
            i, x, y, z = l.split(); v[int(i)] += w * np.array([float(x), float(y), float(z)])
    target('caucasian-male-young', 1.0)
    target('universal-male-young-maxmuscle-averageweight', 1.0)
    target('proportions/male-young-maxmuscle-averageweight-idealproportions', .7)
    return np.stack([v[:, 0], -v[:, 2], v[:, 1]], 1) * .1, groups

def material(n, c, rough=.5, metal=0., attr=None):
    m = bpy.data.materials.new(n); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*c, 1); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    if attr:
        a = nt.nodes.new('ShaderNodeVertexColor'); a.layer_name = attr; g = nt.nodes.new('ShaderNodeNewGeometry'); r = nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = .455; r.color_ramp.elements[0].color = (.30, .30, .33, 1); r.color_ramp.elements[1].position = .53; r.color_ramp.elements[1].color = (1.12, 1.12, 1.12, 1)
        x = nt.nodes.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; x.inputs[0].default_value = 1; c = [i for i in x.inputs if i.type == 'RGBA']; nt.links.new(g.outputs['Pointiness'], r.inputs['Fac']); nt.links.new(a.outputs['Color'], c[0]); nt.links.new(r.outputs['Color'], c[1]); nt.links.new([o for o in x.outputs if o.type == 'RGBA'][0], b.inputs['Base Color'])
    return m

class Cuerpo:
    def __init__(s, primarios, secundarios):
        s.co, gr = cargar(); s.rig = json.load(open(f'{D}/rigs/standard/rig.game_engine.json'))
        joint = {g: s.co[sorted({i for f in fs for i in f})].mean(0) for g, fs in gr.items() if g.startswith('joint-')}
        s.piso = s.co[sorted({i for f in gr['body'] for i in f})][:, 2].min(); s.co[:, 2] -= s.piso
        for k in joint: joint[k] = joint[k] - np.array([0, 0, s.piso])
        pos = lambda e: V(joint[e['cube_name']]) if e['strategy'] == 'CUBE' else V((0, 0, 0))
        arm = bpy.data.armatures.new('rig'); s.arm = bpy.data.objects.new('rig', arm); bpy.context.collection.objects.link(s.arm)
        bpy.context.view_layer.objects.active = s.arm; bpy.ops.object.mode_set(mode='EDIT')
        for n, b in s.rig.items():
            e = arm.edit_bones.new(n); e.head = pos(b['head']); e.tail = pos(b['tail']); e.roll = b['roll']
            if (e.tail - e.head).length < 1e-4: e.tail = e.head + V((0, 0, .1))
        for n, b in s.rig.items():
            if b['parent']: arm.edit_bones[n].parent = arm.edit_bones[b['parent']]
        bpy.ops.object.mode_set(mode='OBJECT'); s.arm.hide_render = True
        s.H = {b.name: b.head_local.copy() for b in arm.bones}; s.T = {b.name: b.tail_local.copy() for b in arm.bones}; s.R0 = {b.name: b.matrix_local.to_3x3() for b in arm.bones}
        s.weights = json.load(open(f'{D}/rigs/standard/weights.game_engine.json'))['weights']
        s.body = s.malla('cuerpo', gr['body']); s.body.data.materials.append(material('piel', (.5, .5, .5), .46, attr='col')); s.pintar(primarios, secundarios)
        for e, m in (('helper-l-eye', 1), ('helper-r-eye', 1)):
            o = s.malla(e, gr[e]); o.data.materials.append(material(e, (.82, .82, .84), .25))
        # pantalón corto: a partir de la malla auxiliar de ropa
        cad, rod = s.H['thigh_l'].z, s.H['calf_l'].z; lo, hi = rod + (cad - rod) * .70, cad + .125
        fs = [f for f in gr['helper-tights'] if lo < np.mean([s.co[i][2] for i in f]) < hi and abs(s.co[f[0]][0]) < .3]
        ed = {}
        for f in fs:
            for a, b in zip(f, f[1:] + f[:1]): ed[frozenset((a, b))] = ed.get(frozenset((a, b)), 0) + 1
        for i in {i for e, k in ed.items() if k == 1 for i in e}: s.co[i][2] = hi if s.co[i][2] > (lo + hi) / 2 else lo
        # la piel que queda debajo de la tela no se dibuja, para que nunca asome al doblar la cadera
        g = s.body.vertex_groups.new(name='tapado'); g.add([v.index for v in s.body.data.vertices if lo + .022 < v.co.z < hi - .018 and abs(v.co.x) < .3], 1, 'REPLACE')
        m = s.body.modifiers.new('tapar', 'MASK'); m.vertex_group = 'tapado'; m.invert_vertex_group = True; s.body.modifiers.move(len(s.body.modifiers) - 1, 0)
        o = s.malla('short', fs, .006); o.data.materials.append(material('tela', (0, 0, 0), .8, attr='col')); s.tela(o, primarios, secundarios)
    def malla(s, name, faces, off=0.):
        idx = sorted({i for f in faces for i in f}); mp = {i: k for k, i in enumerate(idx)}
        me = bpy.data.meshes.new(name); me.from_pydata([tuple(s.co[i]) for i in idx], [], [[mp[i] for i in f] for f in faces]); me.update()
        me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o)
        for b, ws in s.weights.items():
            vg = o.vertex_groups.new(name=b)
            for i, w in ws:
                if i in mp: vg.add([mp[i]], w, 'REPLACE')
        if off:
            d = o.modifiers.new('sol', 'SOLIDIFY'); d.thickness = off * 1.6; d.offset = 1
        a = o.modifiers.new('arm', 'ARMATURE'); a.object = s.arm; a.use_deform_preserve_volume = PV
        sb = o.modifiers.new('sub', 'SUBSURF'); sb.levels = 1; sb.render_levels = 2; o['idx'] = idx
        return o
    def zonas(s):
        """Peso 0-1 de cada músculo por vértice, en la postura de reposo: región a lo largo del hueso × orientación de la superficie."""
        me = s.body.data; n = len(me.vertices); P = np.array([v.co for v in me.vertices]); N = np.array([v.normal for v in me.vertices]); idx = list(s.body['idx']); mp = {i: k for k, i in enumerate(idx)}
        W = {b: np.zeros(n) for b in s.weights}
        for b, ws in s.weights.items():
            for i, w in ws:
                if i in mp: W[b][mp[i]] = w
        st = lambda x, a, b: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
        band = lambda x, a, b, e=.08: st(x, a, a + e) * (1 - st(x, b - e, b))
        Z = {}
        add = lambda k, w: Z.__setitem__(k, np.maximum(Z.get(k, np.zeros(n)), w))
        for sd, sg in SIDES:
            def along(b):
                h, t = np.array(s.H[b + sd]), np.array(s.T[b + sd]); d = t - h; L = np.linalg.norm(d); return (P - h) @ d / L / L, d / L
            u, d = along('thigh_'); w = W['thigh_' + sd]; wt = st(w + W['calf_' + sd] * .6, .35, .7)
            lat = N[:, 0] * sg; fr = -N[:, 1]
            add('cuadriceps', wt * band(u + .07 * np.maximum(lat, 0), .1, .97, .14) * st(fr + .45 * np.maximum(lat, 0), .02, .4))
            add('isquios', wt * band(u, .2, 1.0, .1) * st(-fr, .15, .5))
            add('aductores', wt * band(u, .02, .55, .12) * st(-lat, .45, .8) * (fr > -.6))
            top = s.H['thigh_l'].z
            add('gluteos', st(-fr, -.05, .35) * band(P[:, 2], top - .115, top + .13, .05) * st(P[:, 0] * sg, .008, .03) * st(W['pelvis'] + w, .3, .7))
            u, d = along('calf_'); add('gemelos', st(W['calf_' + sd], .4, .8) * band(u, .06, .62, .13) * st(-fr + .2 * np.abs(lat), .0, .4))
            u, d = along('upperarm_'); fa = np.array(s.T['lowerarm_' + sd]) - np.array(s.H['lowerarm_' + sd]); fa = fa - d * (fa @ d); fa /= np.linalg.norm(fa); q = N @ fa; wa = st(W['upperarm_' + sd] + .5 * W['lowerarm_' + sd], .4, .8)
            add('biceps', wa * band(u + .10 * np.abs(1 - np.clip(q, 0, 1)), .30, 1.0, .17) * st(q, .1, .55)); add('triceps', wa * band(u, .18, 1.0, .2) * st(-q, -.05, .4))
            add('deltoides', st(W['upperarm_' + sd] + .7 * W['clavicle_' + sd], .35, .75) * band(u, -.22, .42, .16) * st(P[:, 0] * sg, .13, .165))
            add('deltoide_ant', Z['deltoides'] * st(fr, .05, .5) * (P[:, 0] * sg > 0))
            u, d = along('lowerarm_'); add('antebrazo', st(W['lowerarm_' + sd], .5, .85) * band(u, .04, .68, .16))
        shz = s.H['upperarm_l'].z; x = np.abs(P[:, 0]); fr = -N[:, 1]; tr = 1 - st(sum(W['upperarm_' + k] + W['lowerarm_' + k] for k in 'lr'), .45, .8)
        add('pecho', tr * st(fr, .08, .42) * band(P[:, 2] - 5.5 * np.maximum(.075 - x, 0) ** 2 * 1.2 - 4.5 * np.maximum(x - .11, 0) ** 2, shz - .185, shz + .02 , .03) * st(x, .004, .016) * (1 - st(x, .165, .2)))
        add('abdomen', st(fr, .2, .55) * band(P[:, 2], s.H['pelvis'].z - .01, shz - .19, .05) * (1 - st(x, .075, .105)))
        add('lumbar', st(-fr, .2, .5) * band(P[:, 2], s.H['pelvis'].z + .08, shz - .17, .06) * (1 - st(x, .065, .10)))
        add('dorsal', tr * st(-fr + .3 * np.abs(N[:, 0]), .15, .45) * band(P[:, 2], shz - .33, shz - .06, .06) * st(x, .03, .06))
        add('espalda_media', tr * st(-fr, .2, .5) * band(P[:, 2], shz - .22, shz + .0, .05) * (1 - st(x, .09, .13)))
        add('trapecio', tr * st(-fr + .8 * np.maximum(N[:, 2], 0), .15, .5) * band(P[:, 2] - .25 * np.maximum(.09 - x, 0), shz - .14, shz + .115, .05) * (1 - st(x, .10, .16)))
        for sd, sg in SIDES: add('abductores', st(N[:, 0] * sg, .45, .8) * band(P[:, 2], s.H['thigh_l'].z - .04, s.H['thigh_l'].z + .15, .05) * st(P[:, 0] * sg, .09, .13))
        return Z, P, N
    def pintar(s, prim, sec):
        Z, P, N = s.zonas(); n = len(P); base = np.tile(np.array([.33, .34, .365]), (n, 1))
        for ks, c in ((sec, (.95, .38, .05)), (prim, (.86, .035, .012))):
            for k in ks: w = Z[k][:, None]; base = base * (1 - w) + np.array(c) * w
        ca = s.body.data.color_attributes.new('col', 'FLOAT_COLOR', 'POINT'); ca.data.foreach_set('color', np.concatenate([base, np.ones((n, 1))], 1).ravel())
    def tela(s, o, prim, sec):
        from mathutils.kdtree import KDTree
        Z, P, N = s.zonas(); kd = KDTree(len(P)); [kd.insert(p, i) for i, p in enumerate(P)]; kd.balance()
        c = np.tile(np.array([.012, .013, .017]), (len(o.data.vertices), 1)); near = [kd.find(v.co)[1] for v in o.data.vertices]
        for ks, t in ((sec, (.6, .2, .02)), (prim, (.62, .03, .012))):
            for k in ks:
                if k in ('gluteos', 'abductores', 'cuadriceps', 'isquios', 'aductores'): w = Z[k][near][:, None] * .8; c = c * (1 - w) + np.array(t) * w
        a = o.data.color_attributes.new('col', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', np.concatenate([c, np.ones((len(c), 1))], 1).ravel())
    # ── postura ──
    def poner(s, b, head, rot):
        """rot = rotación de mundo aplicada sobre el reposo del hueso."""
        pb = s.arm.pose.bones[b]; m = (rot @ s.R0[b]).to_4x4(); m.translation = head; s.PM[b] = m
    def aplicar(s):
        """Matrices de mundo → locales, de padre a hijo, sin depender de actualizaciones intermedias."""
        bones = s.arm.data.bones; G = {}
        for b in bones:   # orden: padres primero
            pass
        def go(b, par):
            rest = b.matrix_local; prest = par.matrix_local if par else M.Identity(4); pg = G[par.name] if par else M.Identity(4)
            loc = pg @ prest.inverted() @ rest
            if b.name in s.PM: basis = loc.inverted() @ s.PM[b.name]
            elif b.name in s.LB: basis = s.LB[b.name]
            else: basis = M.Identity(4)
            G[b.name] = loc @ basis; s.arm.pose.bones[b.name].matrix_basis = basis
            for c in b.children: go(c, b)
        for b in bones:
            if not b.parent: go(b, None)
        s.G = G
    def nuevo(s): s.PM, s.LB = {}, {}

def _tronco(s, p, Rp, R1, R2, R3, Rn, Rh):
    s.nuevo(); s.poner('pelvis', p, Rp); at = p; prev, R = 'pelvis', Rp; s.P = {'pelvis': (p, Rp)}
    for b, r in (('spine_01', R1), ('spine_02', R2), ('spine_03', R3), ('neck_01', Rn), ('head', Rh)):
        at = at + R @ (s.H[b] - s.H[prev]); s.poner(b, at, r); s.P[b] = (at, r); prev, R = b, r
def _hombro(s, sd, Rc=None):
    a, R3 = s.P['spine_03']; h = a + R3 @ (s.H['clavicle_' + sd] - s.H['spine_03']); R = R3 @ Rc if Rc else R3
    s.poner('clavicle_' + sd, h, R); return h + R @ (s.H['upperarm_' + sd] - s.H['clavicle_' + sd])
def _pierna(s, sd, tob, Rf, polo, Rb=None):
    p, Rp = s.P['pelvis']; a = p + Rp @ (s.H['thigh_' + sd] - s.H['pelvis']); H = s.H; k0, t0 = H['calf_' + sd], H['foot_' + sd]
    l1, l2 = (k0 - H['thigh_' + sd]).length, (t0 - k0).length; k, t = ik(a, tob, l1, l2, polo); err = (t - tob).length
    u = (tob - a).normalized(); pp = (polo - u * polo.dot(u)).normalized(); h1 = u.cross(pp); h0 = -X if (Zv * -1).cross(-Y).dot(X) < 0 else X
    s.poner('thigh_' + sd, a, alinear(k0 - H['thigh_' + sd], h0, k - a, h1)); s.poner('calf_' + sd, k, alinear(t0 - k0, h0, t - k, h1))
    s.poner('foot_' + sd, t, Rf); s.poner('ball_' + sd, t + Rf @ (H['ball_' + sd] - t0), Rb or Rf); return k, err
AG, PG = .088, .030    # agarre: distancia de la muñeca al centro de la barra, a lo largo de los dedos y hacia la palma
def _mano0(s, sd):
    H = s.H; f = (H['middle_01_' + sd] - H['hand_' + sd]).normalized(); k = H['index_01_' + sd] - H['pinky_01_' + sd]; k = (k - f * k.dot(f)).normalized(); return f, k
def palma(sd, f, k): return f.cross(k) if sd == 'l' else k.cross(f)
def _brazo(s, sd, hom, agarre, f1, k1, polo, cierre=(62, 78, 48), dentro=None):
    """`agarre` = centro de la barra en la mano; f1 = hacia los dedos; k1 = hacia el pulgar."""
    H = s.H; f1 = f1.normalized(); k1 = (k1 - f1 * k1.dot(f1)).normalized(); f0, k0 = _mano0(s, sd); Rh = alinear(f0, k0, f1, k1); mu = agarre - f1 * AG - palma(sd, f1, k1) * PG
    e0, w0, u0 = H['lowerarm_' + sd], H['hand_' + sd], H['upperarm_' + sd]; l1, l2 = (e0 - u0).length, (w0 - e0).length
    e, w = ik(hom, mu, l1, l2, polo); err = (w - mu).length; u = (mu - hom).normalized(); pp = (polo - u * polo.dot(u)).normalized(); h1 = pp.cross(u); h0 = (e0 - u0).cross(w0 - e0).normalized()
    s.poner('upperarm_' + sd, hom, alinear(e0 - u0, h0, e - hom, h1)); Rf = alinear(w0 - e0, h0, w - e, h1); d = (w - e).normalized()
    a = Rf @ k0; b = Rh @ k0; a = (a - d * a.dot(d)).normalized(); b = (b - d * b.dot(d)).normalized(); th = math.atan2(a.cross(b).dot(d), a.dot(b))
    s.poner('lowerarm_' + sd, e, Q(d, th * .55).to_matrix() @ Rf); s.poner('hand_' + sd, w, Rh); s.giro = math.degrees(th)
    ax = f0.cross(palma(sd, f0, k0))
    for n in ('index', 'middle', 'ring', 'pinky'):
        for j, g in enumerate(cierre, 1):
            b = f'{n}_0{j}_{sd}'; s.LB[b] = (s.R0[b].inverted() @ rot(ax, g) @ s.R0[b]).to_4x4()
    for j, (ea, g) in enumerate(((f0, 42), (k0, 34), (k0, 45)), 1):
        b = f'thumb_0{j}_{sd}'; sg = 1 if sd == 'l' else -1; s.LB[b] = (s.R0[b].inverted() @ rot(ea, g * sg) @ s.R0[b]).to_4x4()
    return e, err
Cuerpo.tronco, Cuerpo.hombro, Cuerpo.pierna, Cuerpo.brazo = _tronco, _hombro, _pierna, _brazo

def marco(d, h):
    d = d.normalized(); h = (h - d * h.dot(d)).normalized(); return M((d, h, d.cross(h))).transposed()
def alinear(d0, h0, d1, h1): return marco(d1, h1) @ marco(d0, h0).transposed()
def ik(a, c, l1, l2, polo):
    """Codo o rodilla: devuelve la articulación media, doblada hacia `polo`."""
    d = c - a; L = min(d.length, (l1 + l2) * .9995); u = d.normalized(); p = (polo - u * polo.dot(u)).normalized()
    x = (l1 * l1 - l2 * l2 + L * L) / (2 * L); return a + u * x + p * math.sqrt(max(l1 * l1 - x * x, 0)), a + u * L
rot = lambda ax, deg: Q(ax, math.radians(deg)).to_matrix()
X, Y, Zv = V((1, 0, 0)), V((0, 1, 0)), V((0, 0, 1))
