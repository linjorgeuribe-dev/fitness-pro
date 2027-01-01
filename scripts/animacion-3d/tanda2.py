"""Tanda 2: poleas, dominadas, elevaciones, aperturas, zancadas, encogimientos y afines. Amplía las posturas y acciones de movimientos.py.
Direcciones y posiciones se dan para el lado izquierdo (+X) y se reflejan; el cuerpo mira hacia -Y."""
from movimientos import *
from movimientos import CAMARAS
CAMARAS.update({'frente-alta': (1, -1.5, .5), 'colgado': (1.0, 1.4, .12), 'lado-frente': (1.5, -1.0, .32), 'frontal': (.5, -1.6, .34), 'zancada': (1.5, -.95, .30), 'atras-lado': (1.4, 1.0, .34)})
def giro(a, b, u):
    """Interpolación por arco entre dos direcciones."""
    a, b = V(a).normalized(), V(b).normalized(); w = math.acos(max(-1, min(1, a.dot(b))))
    return a.lerp(b, u) if w < 1e-3 else (a * math.sin((1 - u) * w) + b * math.sin(u * w)) / math.sin(w)
esp = lambda v, sg: V((v[0] * sg, v[1], v[2]))
def curva(pts, r, m, padre=None):
    cu = bpy.data.curves.new('tubo', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 6; sp = cu.splines.new('POLY'); sp.points.add(len(pts) - 1)
    for p, q in zip(sp.points, pts): p.co = (*q, 1)
    o = bpy.data.objects.new('tubo', cu); bpy.context.collection.objects.link(o); cu.materials.append(mat(m)); o.parent = padre; return o

def fuera(*os):
    for o in os: o['fuera'] = 1   # estructura que puede salirse del cuadro: no achica a la persona
class Ej2(Ej):
    def __init__(s, c, prim, sec, **k):
        k = dict(k); s.torres = k.pop('torres', True); s.lat = k.pop('lat', None); super().__init__(c, prim, sec, **k); e = s.k
        if s.lat:   # barra larga de jalón, con las puntas inclinadas
            for o in s.asas[0].children: bpy.data.objects.remove(o)
            curva([(-.60, 0, -.09), (-.42, 0, 0), (.42, 0, 0), (.60, 0, -.09)], .0135, 'aro', s.asas[0])
        if e['eq'] == 'disco-f': o = vacio('disco'); disco(.2, .04, 0, o); s.obj['df'] = o
        if e['eq'] == 'vbar': s.asas = []; s.obj['v'] = o = vacio('v'); [setattr(cil(.0135, .13, 'aro', padre=o), 'location', (0, g * .065, 0)) for g in (1, -1)]; curva([(-.05, .065, 0), (0, 0, .11), (-.05, -.065, 0)], .008, 'aro', o)
        if e['eq'] == 'liga-manos': s.lm = palo('banda', .009)
        if e.get('lastre'): o = vacio('lastre'); disco(.16, .04, 0, o); s.obj['w'] = o; s.lc = palo('cable', .008)
    # ── escenario ──
    def montar(s):
        p, e = s.k['post'], s.k; pol = e.get('polea')
        if p == 'colgado':
            z = e['zb']; fuera(*[caja((g * .72, .0, z / 2 + .03), (.06, .06, z + .06), 'tubo', bisel=.008) for g in (1, -1)], *[caja((g * .72, 0, .02), (.07, .9, .04), 'tubo', bisel=.008) for g in (1, -1)]); setattr(cil(.016, 1.44, 'acero'), 'location', (0, 0, z))
            if e.get('liga'): s.liga = [palo('banda', .011) for _ in range(2)]
        elif p == 'jalon':
            t = .48; s.pel = V((0, .10, t + .105)); caja((0, .10, t - .04), (.34, .36, .08), 'tapiz', bisel=.025); caja((0, .10, .21), (.07, .07, .40), 'tubo', bisel=.008); caja((0, .10, .02), (.5, .10, .04), 'tubo', bisel=.008); caja((0, -.28, .02), (.07, .76, .04), 'tubo', bisel=.008)
            setattr(cil(.055, .56, 'tapiz'), 'location', (0, -.20, t + .185)); caja((0, -.36, .33), (.05, .05, .62), 'tubo', bisel=.008); caja((0, -.28, .655), (.05, .2, .05), 'tubo', bisel=.008)
        elif p == 'remo-sent':
            t = .34; u4 = e.get('sube4', 0); u4 and caja((0, .26, t + u4 / 2), (.32, .42, u4), 'caja', bisel=.012); s.pel = V((0, .30, t + .105 + u4)); caja((0, .22, t - .04), (.32, .62, .08), 'tapiz', bisel=.025); caja((0, -.32, .17), (.07, 1.5, .06), 'tubo', bisel=.008); [caja((0, y, .1), (.4, .07, .2), 'tubo', bisel=.008) for y in (.42,)]
            [caja((g * .15, -.645, .33), (.15, .03, .30), 'caja', rot(X, -14), .01) for g in (1, -1)]; caja((0, -.68, .20), (.42, .05, .05), 'tubo', bisel=.008)
        elif p == 'prono':
            th = e.get('ang', 15); s.R = rot(X, 90 - th); s.pel = V((0, .36, e.get('zp', .66))); n = s.R @ V((0, -1, 0)); q = s.pel + s.R @ V((0, -(s.frente(1.15) + .035), .27)); s.pad = q; caja(q, (.27, .08, .78), 'tapiz', s.R, .025); caja(q + n * .065, (.06, .05, .66), 'tubo', s.R, .008)
            for k_ in (-.24, .24): b = q + n * .08 + s.R @ V((0, 0, k_)); caja((0, b.y, b.z / 2), (.06, .06, b.z), 'tubo', bisel=.008); caja((0, b.y, .02), (.44, .07, .04), 'tubo', bisel=.008)
        elif p == 'bisagra-sent':
            t = .46; s.pel = V((0, .10, t + .105)); caja((0, .20, t - .04), (.30, .50, .08), 'tapiz', bisel=.025); caja((0, .20, .20), (.06, .06, .36), 'tubo', bisel=.008); caja((0, .20, .02), (.44, .40, .04), 'tubo', bisel=.008)
        else: s._montar1()
        if pol: s.poner_poleas()
        if e.get('banca'): y, h = e['banca']; caja((0, y, h - .04), (.62, .30, .08), 'tapiz', bisel=.025); [caja((g * .24, y, (h - .08) / 2), (.05, .22, h - .08), 'tubo', bisel=.008) for g in (1, -1)]
        if e.get('escalon'): y, h = e['escalon']; caja((0, y, h / 2), (.62, .42, h), 'caja', bisel=.015)
        if e.get('sube'): caja((0, -.06, e['sube'] / 2), (.62, .46, e['sube']), 'caja', bisel=.012)
        if e.get('frente'):   # banco inclinado donde descansa la frente
            s.cuerpo(0); q, R = s.c.P['head']; q = q + R @ V((0, -.135, .09)); Rb = rot(X, 58); caja(q + Rb @ V((0, -.02, .10)), (.28, .08, .56), 'tapiz', Rb, .025); caja((0, q.y - .06, q.z / 2 - .03), (.06, .06, q.z - .10), 'tubo', bisel=.008); caja((0, q.y - .06, .02), (.46, .30, .04), 'tubo', bisel=.008)
        if e.get('correa'): s.cor = [palo('cable', .008) for _ in range(2)]; fuera(*s.cor)
    def _montar1(s):
        pol = s.k.pop('polea', None); Ej.montar(s); fuera(*getattr(s, 'riel', []))
        if pol: s.k['polea'] = pol
    def poner_poleas(s):
        e = s.k; bn = e['eq'] == 'banda'; s.pol = [V(q) for q in e['polea']]; s.cab = [palo('banda' if bn else 'cable', .009 if bn else .005) for _ in s.pol]; fuera(*s.cab); vistos = []
        for q in s.pol:
            if q.z < .3 and bn: continue
            if q.z < .3 and not e.get('torre_baja'): caja((q.x, q.y, .05), (.12, .16, .10), 'caja', bisel=.012); setattr(cil(.032, .03, 'aro', 0, .004), 'location', q); continue
            aw = V((q.x, q.y - (.1 if e['post'] in ('jalon', 'remo-sent') else 0), 0)); aw = (aw if aw.length > .05 else V((0, -1, 0))).normalized(); b = q + aw * (.10 if not bn else .035); al = max(q.z + .10, .5)
            if e['post'] == 'jalon': b = V((q.x, -.62, 0)); al = q.z + .08
            if any((V((b.x, b.y, 0)) - v).length < .05 for v in vistos): continue
            vistos.append(V((b.x, b.y, 0))); fuera(caja((b.x, b.y, al / 2), (.07, .07, al), 'tubo', bisel=.008), caja((b.x, b.y, .02), (.34, .34, .04), 'tubo', bisel=.008)); L = math.hypot(b.x - q.x, b.y - q.y)
            if not bn:
                rz = rot(Zv, math.degrees(math.atan2(aw.y, aw.x))); fuera(caja(((b.x + q.x) / 2, (b.y + q.y) / 2, q.z + .045), (L + .05, .045, .045), 'tubo', rz, .008)); o = cil(.034, .024, 'aro', 0, .004); fuera(o); o.matrix_world = M.Translation(q) @ (rz @ rot(Zv, 90)).to_4x4() @ rot(Y, 90).to_4x4()
    # ── posturas ──
    def pie_en(s, sd, bola, a, ab=0):
        """Tobillo que deja la punta del pie en `bola` con el talón levantado `a` grados."""
        H = s.c.H; Rf = rot(Zv, sg_[sd] * ab) @ rot(X, a); return bola - Rf @ (H['ball_' + sd] - H['foot_' + sd]), Rf, rot(Zv, sg_[sd] * ab) @ rot(X, a * .12)
    def cuerpo(s, u):
        c, p, e = s.c, s.k['post'], s.k; I = M.Identity(3); err = []; H = c.H
        if p == 'jalon':
            L = rot(X, -lerp(e.get('lean0', 4), e.get('lean', 14), u)); c.tronco(s.pel, rot(X, -4), L, L, L, rot(X, -3), rot(X, e.get('cabeza', -6)))
            for sd, g in sg_.items(): err.append(c.pierna(sd, V((g * .16, -.27, H['foot_l'].z)), rot(Zv, g * 10), V((g * .15, -.6, 1)))[1])
        elif p == 'remo-sent':
            L = rot(X, lerp(e.get('lean0', 12), -5, u)); c.tronco(s.pel, rot(X, -4), L, L, L, rot(X, 2), I)
            for sd, g in sg_.items(): err.append(c.pierna(sd, V((g * .15, -.545, .30)), rot(X, -76), V((g * .15, -.1, 1)))[1])
        elif p == 'prono':
            R = s.R; th = e.get('ang', 15); c.tronco(s.pel, R, R, R, R, rot(X, 90 - th - 10), rot(X, 90 - th - 22))
            if e.get('apoyo_pies'): return_ = [err.append(c.pierna(sd, s.pel + V((g * .13, .865, -.045)), rot(X, 160), V((0, -.1, -1)))[1]) for sd, g in sg_.items()]
            else:
             for sd, g in sg_.items(): t, Rf, Rb = s.pie_en(sd, V((g * .17, s.pel.y + e.get('dp', .60), .02)), 58, 4); err.append(c.pierna(sd, t, Rf, V((g * .2, -.5, -1)), Rb)[1])
        elif p == 'bisagra-sent':
            R = rot(X, e.get('incl', 72)); c.tronco(s.pel, rot(X, 34), R, R, R, rot(X, e.get('incl', 72) * .85), rot(X, e.get('incl', 72) * .75))
            for sd, g in sg_.items(): err.append(c.pierna(sd, V((g * .11, -.34, H['foot_l'].z)), rot(Zv, g * 4), V((g * .05, -.6, 1)))[1])
        elif p == 'zanc-fija':   # un pie adelante, para cruces de polea
            L = rot(X, e.get('incl', 12)); c.tronco(H['pelvis'] + V((0, -.04, -.035)), rot(X, 4), L, L, L, rot(X, 4), rot(X, e.get('cabeza', 4))); err.append(c.pierna('l', V((.12, -.24, H['foot_l'].z)), rot(Zv, 6), V((.1, -1, 0)))[1]); t, Rf, Rb = s.pie_en('r', V((-.13, .20, .02)), 22, 10); err.append(c.pierna('r', t, Rf, V((-.1, -1, 0)), Rb)[1])
        elif p == 'arrodillado':
            L = rot(X, e.get('incl', 0)); c.tronco(V((0, 0, .515)), L, L, L, L, I, rot(X, 3)); [err.append(c.pierna(sd, V((g * .13, .42, .085)), rot(X, 168), V((0, -1, -.6)))[1]) for sd, g in sg_.items()]
        else: return super().cuerpo(u)
        s.hs = {sd: None for sd in 'lr'}; return err
    # ── brazo por dirección ──
    def largo(s): H = s.c.H; return (H['lowerarm_l'] - H['upperarm_l']).length, (H['hand_l'] - H['lowerarm_l']).length
    def poner_mano(s, sd, mu, f, k, polo):
        f = f.normalized(); k = (k - f * k.dot(f)).normalized(); g = mu + f * AG + palma(sd, f, k) * PG; _, er = s.c.brazo(sd, s.hs[sd], g, f, k, polo); s.K[sd] = (g, f, k, palma(sd, f, k)); return er
    def ajuste_x(s, d, h, sg, L):
        gw = s.k.get('gw')
        if gw is None: return d
        dx = max(-.85, min(.85, (sg * gw - h.x) / L)); r = math.hypot(d.y, d.z) or 1; q = math.sqrt(1 - dx * dx) / r; return V((dx, d.y * q, d.z * q))
    def a_arco(s, U):
        """Brazo casi recto que gira en el hombro de d0 a d1. k = pulgar, polo = hacia dónde apunta el codo."""
        e = s.k; err = s.cuerpo(0); l1, l2 = s.largo(); L = l1 + l2
        for sd in 'lr':
            sg = sg_[sd]; u = U[sd]; az = e.get('alza', (0, 0)); h = s.homb(sd, lerp(*az, u) if sd in s.lados() else 0)
            if sd not in s.lados(): err.append(s.apoyo(sd)); continue
            rr = e.get('r', (.985, .985)); Lw = L * lerp(*rr, u); via = e.get('via'); a, b = e['d0'], e['d1']; d = giro(a, b, u) if not via else (giro(a, via, u * 2) if u < .5 else giro(via, b, u * 2 - 1)); d = s.ajuste_x(esp(d, sg), h, sg, Lw)
            po = esp(giro(e['polo'][0], e['polo'][1], u), sg); k = esp(giro(e['pul'][0], e['pul'][1], u), sg); mu = h + d * Lw; cod, w = ik(h, mu, l1, l2, po); k = k if not e.get('palma3') else (V(e['palma3']).cross(w - cod) if sg > 0 else (w - cod).cross(V(e['palma3']))); err.append(s.poner_mano(sd, mu, w - cod, k, po))
        return err
    def a_codo(s, U):
        """Brazo fijo (br) y antebrazo que gira en el codo de d0 a d1. tipo de agarre fijo o interpolado, o pulgar explícito."""
        e = s.k; err = s.cuerpo(0); l1, l2 = s.largo()
        for sd in 'lr':
            sg = sg_[sd]; u = U[sd]; h = s.homb(sd, e.get('hom', 0))
            if sd not in s.lados(): err.append(s.apoyo(sd)); continue
            b2 = e.get('br1', e['br']); br = esp(giro(e['br'], b2, u), sg); mu = h + br * l1; d = s.ajuste_x(esp(giro(e['d0'], e['d1'], u), sg), mu, sg, l2); f = V((0, d.y, d.z)).normalized() if e.get('gw') is not None else d
            if 'pul' in e: k = esp(giro(e['pul'][0], e['pul'][1], u), sg)
            else: ti = lerp(*e['tipo'], suave(min(1, u * 1.7))) if not e.get('tipo3') else s.z3; a = math.radians(90 * ti); k = -X * sg * math.cos(a) + f.cross(X) * math.sin(a)
            err.append(s.poner_mano(sd, mu + d * l2, f, k, mu - (h + (mu + d * l2)) / 2 if (mu - (h + (mu + d * l2)) / 2).length > .02 else esp(e.get('pc', (.1, 1, -.1)), sg)))
        return err
    def a_lin(s, U):
        """Tirón: la mano va de g0 a g1 (relativas al hombro; x absoluta) y el codo se dobla hacia polo."""
        e = s.k; err = s.cuerpo(U['l'] if 'l' in s.lados() else U['r'])
        for sd in 'lr':
            sg = sg_[sd]; u = U[sd]; h = s.homb(sd, lerp(*e.get('alza', (0, 0)), u) if sd in s.lados() else 0)
            if sd not in s.lados(): err.append(s.apoyo(sd)); continue
            a, b = V(e['g0']), V(e['g1']); ex = e.get('ex', (1, 1, 1)); q = V([lerp(a[i], b[i], u ** ex[i]) for i in range(3)]); m = e.get('panza', 0) * math.sin(math.pi * u); q.y += m; g = V((sg * q.x, h.y + q.y, h.z + q.z)); tz = e['tipo']; tz = tz if isinstance(tz, (list, tuple)) else (tz, tz); ti = lerp(*tz, u) if len(tz) == 2 else tz[0 if sd == 'l' else 1]
            if e.get('mixto'): ti = (0, 2)[sd == 'r']
            err.append(s.mano(sd, g, esp(giro(e['f0'], e['f1'], u), sg), ti, esp(giro(e['polo'][0], e['polo'][1], u), sg)))
        return err
    def apoyo(s, sd):
        """Mano que no trabaja, según la postura."""
        e = s.k; p = e['post']; sg = sg_[sd]; h = s.hs[sd]
        if p in ('jalon', 'remo-sent'): return s.mano(sd, V((sg * .14, s.pel.y - .30, s.pel.z + (.12 if p == 'jalon' else .13))), V((-sg * .2, -1, -.12)), 0, V((sg, .5, .2)), False)
        if p == 'bisagra-sent': return s.mano(sd, V((sg * .14, s.pel.y - .36, s.pel.z + .07)), V((-sg * .35, -1, -.25)), 0, V((sg, .3, .3)), False)
        if p == 'banco': return s.libre(sd, 'abdomen')
        if p == 'bisagra': return s.mano(sd, V((sg * .15, -.03, .60)), V((-sg * .15, -.45, -1)), 0, V((sg * .8, .6, 0)), False)
        return s.libre(sd)
    def a_encogida(s, U):
        e = s.k; err = s.cuerpo(0); l1, l2 = s.largo(); L = (l1 + l2) * .99
        for sd in 'lr':
            sg = sg_[sd]; h = s.homb(sd, lerp(-4, 20, U[sd])); d = s.ajuste_x(V((sg * e.get('sx', .1), e.get('dy', -.12), -1)).normalized(), h, sg, L); k = V((-sg, 0, 0)) if e['tipo'] == 0 else V((0, -1, 0)); mu = h + d * L; cod, w = ik(h, mu, l1, l2, V((sg * .3, 1, 0))); err.append(s.poner_mano(sd, mu, w - cod, k, V((sg * .3, 1, 0))))
        return err
    def a_dominada(s, U):
        e, c = s.k, s.c; u = U['l']; H = c.H; zb = e['zb']; w0 = e['w']; ar = e.get('arr', (.13, -.155)); hx = H['upperarm_l'].x; lean = lerp(*e.get('lean', (0, 14)), u); R = rot(X, -lean); alza = lerp(17, -2, u); rel = s.rel_hombro(alza); La = .592
        alto0 = math.sqrt(La ** 2 - (w0 - (hx - .01)) ** 2); zag = zb - (.11 if e['eq'] == 'vbar' else 0); dyh = lerp(.015, ar[0], u ** .85); dz = lerp(-alto0 + .004, ar[1], u)
        off = R @ (rel - H['pelvis']); p = V((0, dyh, zag + dz)) - V((0, off.y, off.z)); c.tronco(p, rot(X, -lean * .6), R, R, R, rot(X, -lean + (18 if e.get('nuca') else 4)), rot(X, -lerp(6, e.get('cab', 10), u) + (18 if e.get('nuca') else 0))); err = []
        for sd, sg in sg_.items():
            t = p + V((sg * .075, .30, -.70)) if not e.get('recto') else p + V((sg * .08, .06, -.86)); err.append(c.pierna(sd, t, rot(X, 62 if not e.get('recto') else 40), V((sg * .12, -1, 0)))[1]); h = s.homb(sd, alza); ti = e['tipo'] if not e.get('mixto') else (0 if sd == 'l' else 2); err.append(s.mano(sd, V((sg * w0, 0, zag)), V((0, .12, 1)), ti, V((sg * e.get('abre', .8), -.25 if not e.get('nuca') else .1, -1))))
        s.K['p'] = p; return err
    def rel_hombro(s, alza): H = s.c.H; return H['clavicle_l'] + rot(Y, -alza) @ (H['upperarm_l'] - H['clavicle_l'])
    # ── piernas ──
    def carga(s, R):
        """Brazos según el equipo en ejercicios de pierna: barra en la espalda o al frente, mancuernas, pesas rusas o sin peso."""
        e, c = s.k, s.c; eq = e['eq']; H = c.H; a, _ = c.P['spine_03']; err = []; b = a + R @ (V((0, s.atras(1.44) + .016, 1.44)) - H['spine_03']); fr = a + R @ (V((0, -s.frente(1.40) - .012, 1.452)) - H['spine_03'])
        for sd, sg in sg_.items():
            fren = e.get('frontal'); h = s.homb(sd, 6 if eq in ('barra', 'smith') else 0)
            if fren == 'cruz': s.K['barra'] = fr; g = fr + V((sg * -.10, 0, .0)) + R @ V((0, -.005, .028)); er = s.mano(sd, g, R @ V((-sg * .9, .35, .08)), 0, R @ V((sg * .45, -1, .25)), False); s.K[sd] = (fr, V((0, 0, 1)), X, V((0, -1, 0)))
            elif fren == 'cargada': s.K['barra'] = fr; er = s.mano(sd, fr + V((sg * .27, 0, 0)), R @ V((sg * .12, .75, .62)), 0, R @ V((sg * .12, -1, -.05)))
            elif fren == 'copa': g = h + R @ V((-sg * .135, -.265, -.075)); g.x = sg * .062; er = s.mano(sd, g, R @ V((0, -.25, 1)), 1, R @ V((sg * .35, -.2, -1)))
            elif eq == 'rusas': g = h + R @ V((0, -.145, .0)); g.x = sg * .13; er = s.mano(sd, g, R @ V((-sg * .15, .0, 1)), 1.0, R @ V((sg * .35, -.35, -1)))
            elif eq in ('barra', 'smith'): s.K['barra'] = b; er = s.mano(sd, b + V((sg * .40, 0, 0)), R @ V((0, .35, 1)), 0, R @ V((sg * .45, .38, -1)))
            elif eq == 'mancuernas': er = s.mano(sd, h + V((sg * .10, 0, -.58)), V((0, 0, -1)), 1, V((sg * .2, 1, 0)))
            elif eq == 'banda': er = s.mano(sd, h + R @ V((sg * .03, -.10, .03)), R @ V((0, .2, 1)), 0, R @ V((sg * .5, -.2, -1)))
            else: er = s.cadera(sd)
            err.append(er)
        return err
    def tope(s, z, yp, R, pies):
        """Baja la pelvis lo necesario para que ninguna pierna quede estirada de más."""
        H = s.c.H; L = ((H['calf_l'] - H['thigh_l']).length + (H['foot_l'] - H['calf_l']).length) * .997
        for sd, t in pies: o = R @ (H['thigh_' + sd] - H['pelvis']); z = min(z, t.z + math.sqrt(max(L * L - (t.x - o.x) ** 2 - (t.y - yp - o.y) ** 2, .01)) - o.z)
        return z
    def cadera(s, sd): sg = sg_[sd]; a, R = s.c.P['pelvis']; return s.mano(sd, a + R @ V((sg * .175, -.055, .075)), R @ V((-sg * .55, -.55, -.62)), 1.25, V((sg, .75, 0)), False)
    def a_frontal(s, U):
        eq = s.k['eq']; s.k['eq'] = 'nada'; H = s.c.H; er = s.a_sentadilla(U)[::2]; s.k['eq'] = eq; s.K = {}; a, R = s.c.P['spine_03']; return er + s.carga(R)
    def a_zancada(s, U):
        """Paso adelante o atrás y bajada. El lado activo es el que da el paso; en 'fija' los pies no se mueven."""
        e, c = s.k, s.c; H = c.H; ac = 'l' if U['l'] >= U['r'] else 'r'; u = U[ac]; modo = e.get('modo', 'adelante'); T = e.get('sube', 0); z0 = H['foot_l'].z + T; st = .11; t = suave(min(1, u / .62)); b = suave(max(0, (u - .30) / .70)); paso = .86; I = M.Identity(3)
        otro = 'r' if ac == 'l' else 'l'
        if modo == 'adelante': del_, tra = ac, otro; yf, yr = lerp(0, -paso * .52, t), lerp(.0, .0, t); s_ = -paso * .30 * t; yd = lerp(0, -.80, t); ytr = -.0; lev_d, lev_t = .13 * math.sin(math.pi * t), 0; tal = lerp(0, 46, suave(t)); yp = lerp(.02, -.37, t * .55 + b * .45)
        elif modo == 'atras': del_, tra = otro, ac; yd = 0; ytr = lerp(0, .80, t); lev_d, lev_t = 0, .10 * math.sin(math.pi * t); tal = lerp(0, 46, suave(min(1, t * 1.6))); yp = lerp(.02, .43, t * .5 + b * .5)
        else: del_, tra = 'l', 'r'; yd, ytr = -.40, .40; lev_d = lev_t = 0; tal = 46; b = u; yp = lerp(.0, .02, u)
        zt = s.alto_max(st, .06) - .012 + T; zf = lerp(zt - (.12 if modo == 'fija' else 0), .545 + T, b); fi = lerp(2, e.get('incl', 9), b); R = rot(X, fi); bd = H['ball_l'] - H['foot_l']; err = []
        g = sg_[del_]; td = V((g * st, yd, z0 + lev_d)); g2 = sg_[tra]; bola = V((g2 * st, ytr + bd.y, H['ball_l'].z + lev_t + (T if not (modo == 'atras' and T) else lerp(T, 0, suave(min(1, t * 1.3)))))); tt, Rf, Rb = s.pie_en(tra, bola, tal, 4 if modo != 'fija' else 2)
        Rp = rot(X, fi * .6); zf = s.tope(zf, yp, Rp, ((del_, td), (tra, tt))); c.tronco(V((0, yp, zf)), Rp, R, R, R, rot(X, fi * .5), I)
        err.append(c.pierna(del_, td, rot(Zv, g * 4), V((g * .06, -1, .05)))[1]); err.append(c.pierna(tra, tt, Rf, V((g2 * .04, -1, -.15)), Rb)[1]); return err + s.carga(R)
    def a_bulgara(s, U):
        e, c = s.k, s.c; H = c.H; u = U['l']; I = M.Identity(3); yb, hb = e['banca'] if e.get('banca') else (.66, .50); fi = lerp(5, 14, u); R = rot(X, fi); zf = lerp(.86, .545, u); yp = lerp(-.03, .06, u); smith = e['eq'] == 'smith'; c.tronco(V((0, yp, zf)), rot(X, fi * .7), R, R, R, rot(X, fi * .5), I); err = [c.pierna('l', V((.11, -.32, H['foot_l'].z)), rot(Zv, 4), V((.06, -1, .05)))[1]]
        t = V((-.11, yb - .02, hb + .075)); err.append(c.pierna('r', t, rot(X, 160), V((-.03, -1, -.6)))[1]); s.K['pt'] = t; return err + s.carga(R)
    def a_subida(s, U):
        """Subida al cajón: el pie activo ya está arriba; el cuerpo sube y el otro pie llega al cajón (o la rodilla sigue hasta el pecho)."""
        e, c = s.k, s.c; H = c.H; ac = 'l' if U['l'] >= U['r'] else 'r'; ot = 'r' if ac == 'l' else 'l'; u = U[ac]; y0, hc = e['escalon']; yc = y0 + .02; z0 = H['foot_l'].z; I = M.Identity(3); zt = s.alto_max(.11, .05) - .012; fi = 4 + 20 * math.sin(math.pi * min(1, u * .75 + .22)) * (1 - u) + 2; R = rot(X, fi); Rq = rot(X, fi * .7); p = V((0, lerp(-.02, yc + .015, suave(min(1, u * 1.15))), lerp(zt - .035, zt + hc, u ** 1.15)))
        g = sg_[ac]; ta = V((g * .11, yc, z0 + hc)); g = sg_[ot]; v = suave(max(0, min(1, (u - .18) / .80))); fin = V((g * .11, yc, z0 + hc)) if not e.get('rodilla') else V((g * .10, yc - .30, hc + .60)); ini = V((g * .11, .06, z0)); t = ini.lerp(fin, v); t.z += .13 * math.sin(math.pi * v) if not e.get('rodilla') else 0; t.y += .16 * math.sin(math.pi * v); Rf = rot(Zv, g * 4) @ rot(X, 40 * math.sin(math.pi * min(1, v * 1.0)) + (16 * v if e.get('rodilla') else 0)); p.z = s.tope(p.z, p.y, Rq, ((ac, ta), (ot, t))); c.tronco(p, Rq, R, R, R, rot(X, fi * .5), I); err = [c.pierna(ac, ta, rot(Zv, sg_[ac] * 4), V((sg_[ac] * .06, -1, .05)))[1]]; err.append(c.pierna(ot, t, Rf, V((g * .05, -1, .1)))[1]); return err + s.carga(R)
    def a_bisagra(s, U):
        """Bisagra de cadera: rumano, piernas rígidas y buenos días."""
        e, c = s.k, s.c; H = c.H; u = U['l']; fi = lerp(3, e.get('fin', 74), u); R = rot(X, fi); x = e.get('pie', .13); zt = s.alto_max(x, .05) - .014; p = V((0, lerp(.02, e.get('atras', .20), u), lerp(zt, zt - e.get('baja', .075), u))); c.tronco(p, rot(X, fi * .95), R, R, R, rot(X, fi * .8), rot(X, fi * .62)); err = []
        for sd, sg in sg_.items(): err.append(c.pierna(sd, V((sg * x, .03, H['foot_l'].z)), rot(Zv, sg * 7), V((sg * .13, -1, 0)))[1])
        if e.get('espalda'): return err + s.carga(R)
        for sd, sg in sg_.items():
            h = s.homb(sd); w = e['w']; yb = lerp(-.150, e.get('ybar', -.115), u); yb = yb if e['eq'] != 'mancuernas' else yb - .03; dy = yb - h.y; La = .592; g = V((sg * w, yb, h.z - math.sqrt(max(La * La - dy * dy - (w - abs(h.x)) ** 2, .1)))); err.append(s.mano(sd, g, V((0, (g - h).normalized().y, -1)), e.get('tipo', 0), V((sg * .4, 1, .2))))
        return err
    # ── equipo ──
    def equipo(s):
        e, K, eq = s.k, s.K, s.k['eq']; pol = e.get('polea')
        super().equipo() if not (eq == 'rusas' and e.get('frontal') == 'copa') else None
        if eq == 'rusas' and e.get('frontal') == 'copa': o = s.obj['l']; s.obj['r'].hide_render = True; [setattr(q, 'hide_render', True) for q in s.obj['r'].children]; g = (K['l'][0] + K['r'][0]) / 2; orientar(o, g + K['l'][1] * .055, X, K['l'][1])
        if 'df' in s.obj: g = (K['l'][0] + K['r'][0]) / 2; h = (s.hs['l'] + s.hs['r']) / 2; orientar(s.obj['df'], g, (g - h))
        if 'v' in s.obj: s.obj['v'].location = (0, 0, e['zb'] - .11) if e['acc'] == 'dominada' else (K['l'][0] + K['r'][0]) / 2; s.obj['v'].rotation_euler = (0, 0, 0)
        if e['acc'] == 'dominada':
            if 'w' in s.obj: a, R = s.c.P['pelvis']; q = a + V((0, -.16, -.34)); orientar(s.obj['w'], q, Y); tender(s.lc, a + V((0, -.12, .03)), q + V((0, 0, .10)))
            if hasattr(s, 'liga'):
                f = s.c.PM['calf_l'].translation; f = V((0, f.y - .0, f.z - .02)); [tender(o, V((g * .035, 0, e['zb'])), V((f.x + g * .05, f.y + .02, f.z - .03))) for o, g in zip(s.liga, (1, -1))]
        if hasattr(s, 'lm'): tender(s.lm, K['l'][0], K['r'][0])
        if hasattr(s, 'cor'): t = K['pt']; [tender(o, V((t.x, t.y + .02, 2.1)), V((t.x + g * .05, t.y, t.z - .03))) for o, g in zip(s.cor, (1, -1))]
        if s.lat: o = s.asas[0]; q = (K['l'][0] + K['r'][0]) / 2; orientar(o, q, X, V((0, 0, 1)))
        if e.get('cruza'): [tender(o, a, K[sd][0]) for o, a, sd in zip(s.cab, s.pol[::-1], s.lados())]
