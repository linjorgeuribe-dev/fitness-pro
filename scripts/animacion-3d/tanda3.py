"""Tanda 3: abdomen, máquinas, puente, pantorrilla, antebrazo, predicador y casos sueltos.
Postura 'fk': el cuerpo se define con ángulos (grados, en el mundo) en dos o tres momentos A, (M), B y se interpola.
Torso: 0 = erguido, 90 = boca abajo, -90 = boca arriba. Pierna: 0 = hacia abajo, -90 = al frente, 90 = atrás, ±180 = arriba."""
from tanda2 import *
CAMARAS.update({'suelo': (1.45, -.60, .50), 'suelo-alto': (1.35, -.55, .85), 'perfil': (1.6, -.35, .30), 'perfil-atras': (1.5, .60, .34), 'prensa': (1.5, -.15, .34), 'colgado-frente': (1.35, -1.1, .10), 'antebrazo': (1.15, -1.35, .75)})
def mez(a, b, u):
    if isinstance(a, (tuple, list)): return tuple(mez(x, y, u) for x, y in zip(a, b))
    return a + (b - a) * u
HUE = {'nuca': 'head', 'pecho': 'spine_03', 'pelvis': 'pelvis'}
class Ej3(Ej2):
    def __init__(s, c, prim, sec, **k):
        k = dict(k); s.J = {}; s.hue = c.H; super().__init__(c, prim, sec, **k); e = s.k
        if e['eq'] == 'balon': bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=32, radius=.115); o = bpy.context.object; bpy.ops.object.shade_smooth(); o.data.materials.append(mat('goma')); s.obj['q'] = o
        if e['eq'] == 'rueda': o = vacio('rueda'); disco(.10, .045, 0, o); cil(.013, .34, 'acero', padre=o); s.obj['b2'] = o
        if e['eq'] == 'rusa1': s.obj['k1'] = pesa_rusa()
        if e['eq'] in ('palanca', 'anillas', 'correas'): s.pas = {sd: manija(.13) for sd in 'lr' if sd in s.lados()}
        if e['eq'] == 'manija-doble': s.pas2 = manija(2 * e['w'] + .12)
        s.din = [s.crear(d) for d in e.get('din', ())]
    # ── escenario declarativo ──
    def montar(s):
        e = s.k
        if e['post'] in ('sentado3', 'hincado'): s.pel = V((0, .02, 0))
        if e['post'] in ('fk', 'sentado3', 'hincado'):
            if e.get('polea'): s.poner_poleas()
        else: super().montar()
        for q in e.get('esc', ()):
            t = q[0]; xs = (1, -1) if q[-1] == 'm' else (1,); q = q[:-1] if q[-1] == 'm' else q
            for g in xs:
                if t == 'c': _, p, d, m, a = (*q, 0)[:5]; o = caja((g * p[0], p[1], p[2]), d, m, rot(X, a), .025 if m == 'tapiz' else .008); fuera(o) if m == 'tubo' and d[2] > 1.1 else None
                elif t == 'r': _, p, r, l, m = q; o = cil(r, l, m, 0, .01); o.location = (g * p[0], p[1], p[2])
                elif t == 't': _, a, b, r = q; tender(palo('tubo', r), V((g * a[0], a[1], a[2])), V((g * b[0], b[1], b[2])))
                elif t == 'banco': _, y, l, h = q; caja((0, y, h - .04), (.29, l, .08), 'tapiz', bisel=.025); caja((0, y, h - .1), (.06, l - .12, .05), 'tubo', bisel=.008); [(caja((0, y + k * (l / 2 - .14), (h - .1) / 2), (.06, .06, h - .1), 'tubo', bisel=.008), caja((0, y + k * (l / 2 - .14), .02), (.44, .07, .04), 'tubo', bisel=.008)) for k in (1, -1)]
                elif t == 'silla': _, y, h = q; caja((0, y, h - .04), (.36, .40, .08), 'tapiz', bisel=.025); caja((0, y, (h - .08) / 2), (.07, .07, h - .08), 'tubo', bisel=.008); caja((0, y, .02), (.46, .46, .04), 'tubo', bisel=.008)
                elif t == 'poste': _, p, h = q; o = caja((g * p[0], p[1], h / 2), (.06, .06, h), 'tubo', bisel=.008); b = caja((g * p[0], p[1], .02), (.30, .30, .04), 'tubo', bisel=.008); fuera(o, b)
                elif t == 'marco': _, y, h, w = q; fuera(*[caja((k * w, y, h / 2), (.06, .06, h), 'tubo', bisel=.008) for k in (1, -1)], *[caja((k * w, y, .02), (.07, .7, .04), 'tubo', bisel=.008) for k in (1, -1)]); o = cil(.016, 2 * w, 'acero'); o.location = (0, y, h - .03)
                elif t == 'paralelas': _, w, z, y0, y1 = q; [(tender(palo('acero', .018), V((k * w, y0, z)), V((k * w, y1, z))), [tender(palo('tubo', .022), V((k * w, y, z)), V((k * w, y, 0))) for y in (y0 + .03, y1 - .03)], caja((k * w, (y0 + y1) / 2, .02), (.07, y1 - y0 + .1, .04), 'tubo', bisel=.008)) for k in (1, -1)]
    def crear(s, d):
        t = d['t']; o = dict(d)
        if t == 'rodillo': o['o'] = cil(d.get('rad', .045), d.get('l', .42), 'tapiz', 0, .012); o['p'] = [palo('tubo', .018) for _ in range(2 if d.get('dos') else 1)]
        elif t == 'hombreras': o['o'] = [caja((0, 0, 0), (.10, .20, .07), 'tapiz', bisel=.02) for _ in 'lr']; o['p'] = [palo('tubo', .022) for _ in 'lr']
        elif t == 'trineo': o['o'] = caja((0, 0, 0), (.56, .42, .04), 'caja', bisel=.008); o['q'] = [cil(.14, .12, 'goma', 0, .008) for _ in 'lr']; o['e'] = cil(.02, .96, 'acero'); o['s'] = [palo('tubo', .02) for _ in 'lr']
        elif t == 'asa': o['p'] = [palo('tubo', .021) for _ in s.lados()]
        elif t == 'cojin': o['o'] = caja((0, 0, 0), d['d'], 'tapiz', bisel=.025); o['p'] = [palo('tubo', .02) for _ in (1, 2)] if 'piv' in d else []
        elif t == 'rodillera': o['o'] = [caja((0, 0, 0), (.06, .20, .16), 'tapiz', bisel=.02) for _ in 'lr']; o['p'] = [palo('tubo', .02) for _ in 'lr']
        elif t == 'disco': o['o'] = vacio('d'); disco(.19, .04, 0, o['o'])
        elif t == 'pesa-muslo': o['o'] = mancuerna()
        elif t == 'barra-cuerpo': o['o'] = barra()
        elif t == 'banda': o['o'] = [palo('banda', .010) for _ in range(len(d['pts']))]
        elif t == 'cable': o['o'] = [palo('cable', .005) for _ in range(len(d['pts']))]
        return o
    # ── cuerpo ──
    def est(s, u):
        e = s.k; A, B, Mi = e['A'], e['B'], e.get('M'); r = {}
        for k in A:
            a, b = A[k], B.get(k, A[k])
            if Mi and k in Mi: r[k] = mez(a, Mi[k], u * 2) if u < .5 else mez(Mi[k], b, u * 2 - 1)
            else: r[k] = mez(a, b, u)
        return r
    def cuerpo(s, u, U=None):
        c, e, H = s.c, s.k, s.c.H; p3 = e['post']
        if p3 in ('sentado3', 'hincado'):
            err = []; a = e.get('incl3', 34); R = rot(X, a); z = e.get('pz', .335); s.pel = V((0, .02 if p3 == 'sentado3' else 0, z)); c.tronco(s.pel, rot(X, a * .55), rot(X, a * .85), R, R, rot(X, a * .8), rot(X, a * .85))
            for sd, sg in sg_.items():
                if p3 == 'sentado3': x = e.get('abre3', .19); k, er = c.pierna(sd, V((sg * x, -.43, H['foot_l'].z)), rot(Zv, sg * (8 + (x - .19) * 120)), V((sg * (.05 + (x - .19) * 2), -.6, 1)))
                else: k, er = c.pierna(sd, V((sg * .13, .115, .088)), rot(X, 168), V((sg * .05, -1, -.35)))
                err.append(er)
            s.hs = {sd: None for sd in 'lr'}; return err
        if p3 != 'fk': return super().cuerpo(u)
        U = U or {'l': u, 'r': u}; q = s.est(u); lt = q.get('lat', (0, 0, 0, 0)); t = q['t']; t = t if isinstance(t, tuple) else (t,) * 4; n = q.get('n', t[3] * .92); h = q.get('h', n * .95)
        R = [rot(Y, l) @ rot(X, a) for l, a in zip(lt, t)]; ld = lt[3]; Rn, Rh = rot(Y, ld) @ rot(X, n), rot(Y, ld * .8) @ rot(X, h); p = V(q.get('p', (0, 0, 0))); put = lambda: c.tronco(p, *R, Rn, Rh); put(); an = e.get('anc'); L1, L2 = .4315, .4439
        def dirs(sd):
            v = s.est(U[sd]); sg = sg_[sd]; m, r = v.get('m' + sd, v.get('m', 0)), v.get('r' + sd, v.get('r', 0)); ab = v.get('ab', 6); abr = v.get('abr', ab); return v, m, r, ab, rot(X, m) @ rot(Y, -sg * ab) @ V((0, 0, -1)), rot(X, r) @ rot(Y, -sg * abr) @ V((0, 0, -1))
        cad = lambda sd: p + R[0] @ (H['thigh_' + sd] - H['pelvis'])
        if an == 'hombro': a, R3 = c.P['spine_03']; m = a + R3 @ (V((0, H['upperarm_l'].y, H['upperarm_l'].z)) - H['spine_03']); f = V((0, *q['hom'])) ; p = p + V((0, f.y - m.y, f.z - m.z)); put()
        elif an in ('rodilla', 'tobillo'):
            sd = e.get('apoya', 'l'); v, m, r, ab, d1, d2 = dirs(sd); k = cad(sd) + d1 * L1 + (d2 * L2 if an == 'tobillo' else V((0, 0, 0))); f = V((0, *q['fijo'])); p = p + V((0, f.y - k.y, f.z - k.z)); put()
        err = []
        for sd, sg in sg_.items():
            v, m, r, ab, d1, d2 = dirs(sd); a = cad(sd); pie = v.get('pie' + sd, v.get('pie'))
            if pie:   # objetivo del pie: x, y, z del tobillo, ángulo y apertura
                x, y, z, ang, ya = (*pie, 0, 0, 0)[:5]; tb = V((sg * x, y, z)); Rf = rot(Zv, sg * ya) @ rot(X, ang); Rb = None
                if v.get('bola') is not None: tb, Rf, Rb = s.pie_en(sd, V((sg * x, y, z)), ang, ya)
                po = V(v.get('polo', (.12, -1, .1))); po = V((sg * po.x, po.y, po.z)); k, er = c.pierna(sd, tb, Rf, po, Rb)
            else:
                kn = a + d1 * L1; tb = kn + d2 * L2; md = kn - (a + tb) / 2; fw = rot(X, (m + r) / 2) @ V((0, -1, 0)); po = md * 10 + fw * .05; Rf = rot(X, r + v.get('pt' + sd, v.get('pt', 0))) if not v.get('ab') or abs(ab) < 8 else rot(X, r) @ rot(Y, -sg * v.get('abr', ab)) @ rot(X, v.get('pt' + sd, v.get('pt', 0))); Rb = None
                if v.get('dedos') is not None: Rb = rot(X, v['dedos'])
                k, er = c.pierna(sd, tb, Rf, po, Rb)
            s.J[sd] = (a, k, tb, Rf); err.append(er)
        s.hs = {sd: None for sd in 'lr'}; return err
    # ── brazos ──
    def pm(s, sd, g, f, k, polo, cierre=(62, 78, 48)):
        f = f.normalized(); k = (k - f * k.dot(f)).normalized(); _, er = s.c.brazo(sd, s.hs[sd], g, f, k, polo, cierre); s.K[sd] = (g, f, k, palma(sd, f, k)); return er
    def a_fk(s, U):
        e = s.k; tr = [U[x] for x in s.lados()]; u = max(tr); err = s.cuerpo(u if not e.get('quieto') else 0, {sd: (U[sd] if sd in s.lados() or not e.get('una') else 0) for sd in 'lr'}); return err + s.brazos(U)
    def brazos(s, U):
        e, c = s.k, s.c; H = c.H; err = []; bz = e.get('b', dict(m='carga')); 
        if bz['m'] == 'carga' and 'bl' not in e: return s.carga(c.P['spine_03'][1])
        for sd in 'lr':
            b = e.get('b' + sd, bz); sg = sg_[sd]; u = U[sd] if (sd in s.lados() or e['una']) else 0; u = max(U.values()) if e['una'] else u; md = b['m']; h = s.homb(sd, mez(*b.get('alza', (0, 0)), u)); par = lambda k, d=None: (lambda v: V(mez(v[0], v[1], u)) if isinstance(v[0], (tuple, list)) else V(v))(b.get(k, d)); es = lambda v: V((sg * v.x, v.y, v.z))
            ab_ = (62, 78, 48) if b.get('puno', True) else (14, 18, 12) if not b.get('plano') else (1, 2, 1)
            if md == 'nuca': a, R = c.P['head']; a3, R3 = c.P['spine_03']; g = a + R @ V((sg * .078, .01, .085)); err.append(s.pm(sd, g, R @ V((-sg * .35, .55, .55)), R @ V((0, .7, -.7)), R3 @ V((sg, -.35, .1)), (18, 24, 16)))
            elif md == 'cruz': a, R = c.P['spine_03']; z = 1.345 + .03 * sg; g = a + R @ (V((-sg * .115, -s.frente(z) - .012 - (.022 if sg > 0 else 0), z)) - H['spine_03']); err.append(s.pm(sd, g, R @ V((-sg * .92, .12, .38)), R @ V((sg * .3, 0, 1)), R @ V((sg * .7, -.5, -1)), (10, 14, 10)))
            elif md == 'pt': err.append(s.pm(sd, es(par('g')), es(par('f')), es(par('k')), es(par('polo')), ab_))
            elif md == 'rel': a, R = c.P[b['h']]; g = a + R @ (es(par('g')) - H[b['h']]); err.append(s.pm(sd, g, R @ es(par('f')), R @ es(par('k')), R @ es(par('polo')), ab_))
            elif md in ('dir', 'dirT'):
                Q3 = c.P['spine_03'][1] if md == 'dirT' else M.Identity(3); l1, l2 = s.largo(); via = b.get('via'); d = giro(b['d'][0], b['d'][1], u) if not via else giro(b['d'][0], via, u * 2) if u < .5 else giro(via, b['d'][1], u * 2 - 1); d = Q3 @ es(d); r = mez(*b.get('r', (.985, .985)), u); mu = h + d * (l1 + l2) * r; k = Q3 @ es(giro(b['k'][0], b['k'][1], u)); po = Q3 @ es(par('polo', (.4, .6, -.6))); cod, w = ik(h, mu, l1, l2, po); f = (w - cod).normalized(); kk = (k - f * k.dot(f)).normalized(); err.append(s.pm(sd, mu + f * AG + palma(sd, f, kk) * PG, f, kk, po, ab_))
            elif md == 'codo':
                l1, l2 = s.largo(); br = es(giro(*b['br'], u) if isinstance(b['br'][0], tuple) else V(b['br']).normalized()); mu = h + br * l1; d = es(giro(b['d'][0], b['d'][1], u)); k = es(giro(b['k'][0], b['k'][1], u)); w = mu + d * l2; g = w + d * AG + palma(sd, d, (k - d * k.dot(d)).normalized()) * PG; po = mu - (h + w) / 2; err.append(s.pm(sd, g, d, k, po if po.length > .02 else es(V(b.get('pc', (0, 1, -.1)))), ab_))
            elif md == 'rodar':   # las manos avanzan sobre la rueda o la barra a altura fija
                z = b['z']; w0 = b['w']; La = .588; dy = math.sqrt(max(La ** 2 - (h.z - z) ** 2 - (w0 - abs(h.x)) ** 2, .0004)); g = V((sg * w0, h.y - dy, z)); d = (g - h).normalized(); err.append(s.pm(sd, g, V((0, d.y, d.z)), V((-sg, 0, 0)), V((sg * .5, .3, -.6))))
            elif md == 'cadera': err.append(s.cadera(sd))
            elif md == 'muslo': a, k_, t_, _ = s.J[sd]; f = (k_ - a).normalized(); g = a.lerp(k_, b.get('q', .72)) + V((0, 0, b.get('sz', .085))) ; err.append(s.pm(sd, g, f + V((-sg * .15, 0, -.05)), V((-sg, 0, 0)), V((sg, .5, .2)), (10, 14, 10)))
        return err
    # ── muñeca ──
    def a_muneca(s, U):
        """Antebrazo apoyado y muñeca como bisagra. mu = muñeca (x, y, z); tipo 2 = palma arriba, 0 = palma abajo."""
        e = s.k; err = s.cuerpo(0)
        for sd in 'lr':
            sg = sg_[sd]; h = s.homb(sd)
            if sd not in s.lados(): bz = e['b']; e_ = dict(e); g = V(bz['g']); err.append(s.pm(sd, V((sg * g.x, g.y, g.z)), V((-sg * .3, -1, -.1)), V((-sg, 0, 0)), V((sg, .4, .1)), (10, 14, 10))); continue
            a = math.radians(mez(*e['fle'], U[sd])); q = V(e['mu']); w = V((sg * q.x, q.y, q.z)); f0 = V(e.get('dir', (0, -1, 0))); up = V(e.get('arr', (0, 0, 1))); f = f0 * math.cos(a) + up * math.sin(a); k = V((sg * (1 if e['tipo'] == 2 else -1), 0, 0)); g = w + f * AG + palma(sd, f, k) * PG; po = V(e.get('polo', (.1, .8, -.6))); err.append(s.pm(sd, g, f, k, V((sg * po.x, po.y, po.z))))
        return err
    # ── predicador: el cojín se coloca bajo el brazo ya calculado ──
    def poner_cojin(s, lados):
        e = s.k; s.cuerpo(0); l1, l2 = s.largo(); hs = [s.homb(sd, e.get('hom', 0)) for sd in lados]; br = V(e['br']).normalized(); br = V((0, br.y, br.z)).normalized(); h = sum(hs, V((0, 0, 0))) / len(hs); an = math.degrees(math.atan2(-br.y, -br.z)); R = rot(X, -an); n = R @ V((0, -1, 0)) * -1; q = h + br * (l1 * .80) + n * (-1 if n.z > 0 else 1) * .088; w = .56 if len(lados) == 2 else .30; caja(q, (w, .07, .34), 'tapiz', R, .025); y = q.y - .02; caja((q.x, y, (q.z - .08) / 2), (.07, .07, q.z - .08), 'tubo', bisel=.008); caja((q.x, y, .02), (.46, .40, .04), 'tubo', bisel=.008)
        if e.get('silla'): caja((0, (y + s.pel.y) / 2, .03), (.07, abs(y - s.pel.y), .05), 'tubo', bisel=.008)
    def a_predicador(s, U):
        if not hasattr(s, 'coj'): s.coj = True; s.poner_cojin(s.lados())
        return s.a_codo(U)
    # ── piernas con carga ──
    def a_talon(s, U):
        """Elevación de talones de pie: la punta queda fija y el cuerpo sube."""
        e, c = s.k, s.c; H = c.H; u = U['l']; a = mez(*e['tal'], u); zb = e.get('sube3', 0) + .008; x = .13; t, Rf, Rb = s.pie_en('l', V((x, -.147, zb)), a, 4); L = .8745; fi = e.get('incl', 2); R = rot(X, fi); dz = math.sqrt(L * L - (t.y - .0) ** 2 - .02 ** 2) if abs(t.y) < .5 else L; p = V((0, e.get('yp', -.055), t.z + dz + .004)); p.z = s.tope(p.z, p.y, R, (('l', t),)); c.tronco(p, R, R, R, R, rot(X, fi * .5), M.Identity(3)); err = []
        for sd, sg in sg_.items(): t, Rf, Rb = s.pie_en(sd, V((sg * x, -.147, zb)), a, 4); k, er = c.pierna(sd, t, Rf, V((sg * .08, -1, 0)), Rb); s.J[sd] = (None, k, t, Rf); err.append(er)
        s.hs = {sd: None for sd in 'lr'}; return err + (s.carga(R) if e.get('b') is None else s.brazos(U))
    def a_impulso(s, U):
        """Impulso de piernas y press por encima de la cabeza con pesas rusas."""
        e = s.k; u = max(U[x] for x in s.lados()); v = 1 - suave(min(1, u / .52)); w = suave(max(0, (u - .40) / .60)); eq = e['eq']; e['eq'] = 'nada'; err = s.a_sentadilla({'l': v, 'r': v})[::2]; e['eq'] = eq; s.K = {}; R = s.c.P['spine_03'][1]
        for sd, sg in sg_.items():
            h = s.homb(sd, 15 * w if sd in s.lados() else 0)
            if sd not in s.lados(): err.append(s.cadera(sd)); continue
            a = h + R @ V((0, -.145, 0)); a.x = sg * .15; b = V((sg * .18, h.y + .0, h.z + .572)); g = a.lerp(b, w); g.x += sg * .08 * math.sin(math.pi * w); err.append(s.mano(sd, g, V((-sg * .15 * (1 - w), .15 * w, 1)), mez(1.0, .25, w), V((sg * .5, -.35, -1))))
        return err
    def a_sumo(s, U):
        """Piernas abiertas con una sola carga al centro; con `jala` termina con los codos arriba."""
        e = s.k; u = U['l']; v = 1 - suave(min(1, u / .6)) if e.get('jala') else u; w = suave(max(0, (u - .42) / .58)) if e.get('jala') else 0; eq = e['eq']; e['eq'] = 'nada'; err = s.a_sentadilla({'l': v, 'r': v})[::2]; e['eq'] = eq; s.K = {}; gw = e['w']
        for sd, sg in sg_.items():
            h = s.homb(sd, 8 * w); z0 = h.z - math.sqrt(.588 ** 2 - (abs(h.x) - gw) ** 2 - .06 ** 2); g = V((sg * gw, mez(h.y - .06, h.y - .16, w), mez(z0, h.z - .07, w))); err.append(s.mano(sd, g, V((-sg * .3 * w, -.05, -1)), e.get('tipo', 0), V((sg * 1, mez(.8, .05, w), mez(0, .8, w)))))
        return err
    # ── equipo ──
    def equipo(s):
        e, K, eq = s.k, s.K, s.k['eq']; 
        if e['una'] and eq in ('smith', 'barra', 'corta') and 'l' in K and not K.get('barra'): q = K['l'][0]; K['barra'] = V((0, q.y, q.z)) if eq == 'smith' else q
        super().equipo(); med = lambda: (K['l'][0] + K['r'][0]) / 2
        if 'q' in s.obj: s.obj['q'].location = med()
        if 'b2' in s.obj: orientar(s.obj['b2'], med(), X)
        if 'k1' in s.obj: g = med() if not e['una'] else K['l'][0]; orientar(s.obj['k1'], g, X if not e['una'] else K['l'][2], Zv)
        if hasattr(s, 'pas'):
            for sd, o in s.pas.items(): orientar(o, K[sd][0], K[sd][2])
        if hasattr(s, 'pas2'): orientar(s.pas2, med(), X)
        for d in s.din: s.mover(d)
    def pto(s, q):
        """Punto de amarre: fijo ('w', x, y, z) o pegado al cuerpo ('tob'|'mano', lado, dx, dy, dz) / ('pel', x, y, z en reposo)."""
        if q[0] == 'w': return V(q[1:])
        if q[0] == 'tob': return s.J[q[1]][2] + V(q[2:])
        if q[0] == 'mano': return s.K[q[1]][0] + V(q[2:] or (0, 0, 0))
        a, R = s.c.P['pelvis']; return a + R @ V(q[1:])
    def mover(s, d):
        t = d['t']; K = s.K; P = s.c.P; H = s.c.H
        def hombro(sd): a, R = P['spine_03']; return a + R @ (H['upperarm_' + sd] - H['spine_03'])
        if t == 'rodillo':
            L = d.get('lados', 'lr'); q = sum((s.J[sd][2 if d.get('en', 'tobillo') == 'tobillo' else 1] + (s.J[sd][3] @ rot(X, d.get('gir', 0)) if d.get('en', 'tobillo') == 'tobillo' else M.Identity(3)) @ V(d['off']) for sd in L), V((0, 0, 0))) / len(L); d['o'].location = q
            for o, g in zip(d['p'], (1, -1)):
                pv = d.get('piv', 'rodilla'); x = d.get('xl', .27) * g; a = V((x, *pv)) if pv != 'rodilla' else V((x, *(sum((s.J[sd][1] for sd in L), V((0, 0, 0))) / len(L)).yz)); tender(o, a, V((x, q.y, q.z)))
            if len(L) == 1 or True: d['o'].location.x = q.x if len(L) == 1 else 0
        elif t == 'hombreras':
            for o, p_, sd in zip(d['o'], d['p'], 'lr'):
                sg = sg_[sd]; a = s.hs[sd] or hombro(sd); q = a + V((-sg * .055, .03, .105)); o.location = q; tender(p_, q + V((0, .08, .02)), V((sg * .15, *d['piv'])))
        elif t == 'trineo':
            a = d['ang']; R = rot(X, a); n = R @ Zv; pt = d.get('en') == 'bola'; J = [s.J[sd] for sd in 'lr']; q = (J[0][2] + J[1][2]) / 2; q = q - n * .095 + R @ V((0, -.05, 0))
            if pt: b = sum((s.J[sd][2] + s.J[sd][3] @ (H['ball_' + sd] - H['foot_' + sd]) for sd in 'lr'), V((0, 0, 0))) / 2; q = b - n * .032 + R @ V((0, -.10, 0))
            q.x = 0; d['o'].matrix_world = M.Translation(q) @ R.to_4x4(); w = q - n * .13 + R @ V((0, .25, 0)); d['e'].location = w; [setattr(o, 'location', (g * .43, w.y, w.z)) for o, g in zip(d['q'], (1, -1))]; [tender(o, V((g * .22, w.y, w.z)), q - n * .02 + V((g * .22, 0, 0))) for o, g in zip(d['s'], (1, -1))]
        elif t == 'asa':
            for o, sd in zip(d['p'], s.lados()): sg = sg_[sd]; pv = V(d['piv']); g = K[sd][0]; tender(o, V((sg * pv.x if pv.x else g.x, pv.y, pv.z)), g + (K[sd][2] * d.get('dk', .065)))
        elif t == 'cojin':
            a, R = P[d['h']]; q = a + R @ (V(d['off']) - H[d['h']]); d['o'].matrix_world = M.Translation(q) @ R.to_4x4(); [tender(o, V((g * .20, *d['piv'])), q + R @ V((g * .20, -.02, 0))) for o, g in zip(d['p'], (1, -1))]
        elif t == 'rodillera':
            for o, p_, sd in zip(d['o'], d['p'], 'lr'):
                sg = sg_[sd]; a, k, _, _ = s.J[sd]; v = (k - a).normalized(); n = V((v.y, -v.x, 0)).normalized(); n = n if n.x * sg > 0 else -n; n = n * d['cara']; q = a.lerp(k, .86) + n * .088; yaw = math.degrees(math.atan2(v.y, v.x)) + 90; o.matrix_world = M.Translation(q) @ rot(Zv, yaw).to_4x4(); tender(p_, V((sg * .10, a.y + .02, d['z'])), V((q.x, q.y, d['z']))) 
        elif t == 'disco':
            if d['en'] == 'muslos': a, k = (s.J['l'][0] + s.J['r'][0]) / 2, (s.J['l'][1] + s.J['r'][1]) / 2; v = (k - a).normalized(); n = V((0, -v.z, v.y)); n = n if n.z > 0 else -n; orientar(d['o'], a.lerp(k, .45) + n * .10, n)
            elif d['en'] == 'manos': orientar(d['o'], (K['l'][0] + K['r'][0]) / 2, X)
        elif t == 'pesa-muslo': k = s.J['l'][1]; orientar(d['o'], k + V((0, .05, .16)), Zv)
        elif t == 'barra-cuerpo':
            if d['en'] == 'cadera': a, R = P['pelvis']; q = a + R @ V((0, -.135, .0)); orientar(d['o'], V((0, q.y, q.z)), X)
            else: q = (s.J['l'][1] + s.J['r'][1]) / 2; orientar(d['o'], V((0, q.y + .06, q.z + .088)), X)
        elif t in ('banda', 'cable'):
            [tender(o, s.pto(a), s.pto(b)) for o, (a, b) in zip(d['o'], d['pts'])]
