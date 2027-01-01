"""Uso: blender -b -P render.py -- <producir|hoja|medir> [desde] [hasta]
producir: renderiza los videos que falten (se puede cerrar y volver a correr: continúa donde se quedó)."""
import sys, time, os, json, glob, shutil
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import bpy
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
import cuerpo, movimientos, catalogo
from movimientos import *
from tanda2 import Ej2
from tanda3 import Ej3
from tanda4 import Ej4
ARG = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
def gpu():
    try:
        import addon_utils; addon_utils.enable('cycles'); pr = bpy.context.preferences.addons['cycles'].preferences
        for t in ('ONEAPI', 'OPTIX', 'CUDA', 'HIP', 'METAL'):
            try: pr.compute_device_type = t
            except TypeError: continue
            pr.refresh_devices(); ds = [d for d in pr.devices if d.type == t]
            if ds:
                for d in pr.devices: d.use = d.type == t
                return ds[0].name
    except Exception as x: print('GPU no disponible:', x)
def escena(v, r, muestras):
    bpy.ops.wm.read_factory_settings(use_empty=True); movimientos._M.clear(); s = bpy.context.scene; c = Cuerpo(v['p'], v['s']); k = dict(v['k']); e = {1: Ej, 2: Ej2, 3: Ej3, 4: Ej4}[k.pop('t', 1)](c, v['p'], v['s'], **k)
    bpy.ops.mesh.primitive_plane_add(size=60); piso = bpy.context.object; piso.is_shadow_catcher = True
    s.world = bpy.data.worlds.new('w'); bg = s.world.node_tree.nodes['Background']; bg.inputs[0].default_value = (.020, .023, .029, 1); bg.inputs[1].default_value = 1.2
    d = V(CAMARAS[k.get('cam') or 'frente']); esp = -1 if d.y > 0 else 1
    def luz(l, p, z, a=(0, 0, .9), col=(1, 1, 1)):
        l = V((l[0], l[1] * esp, l[2])); bpy.ops.object.light_add(type='AREA', location=l); o = bpy.context.object; o.data.energy = p; o.data.size = z; o.data.color = col; o.rotation_euler = (V(a) - o.location).to_track_quat('-Z', 'Y').to_euler()
    luz((-2.2, -2.2, 3.7), 230, .8); luz((3.8, -2.4, 1.8), 48, 2.0, col=(.85, .92, 1)); luz((-2.8, 2.4, 2.6), 200, .9, col=(.8, .9, 1)); luz((2.6, 2.6, 2.6), 190, .9)
    s.render.engine = 'CYCLES'; G = gpu(); s.cycles.device = 'GPU' if G else 'CPU'; s.cycles.samples = muestras; s.cycles.use_denoising = True; s.cycles.max_bounces = 4; s.render.use_persistent_data = True; s.render.film_transparent = True
    s.view_settings.view_transform = 'AgX'; s.view_settings.look = 'AgX - Medium High Contrast'; s.render.resolution_x = s.render.resolution_y = r; s.render.image_settings.file_format = 'PNG'; s.render.image_settings.color_mode = 'RGBA'
    # encuadre automático: todo el cuerpo y el equipo dentro del cuadro en todo el recorrido
    fijos = [o for o in s.objects if o.type in ('MESH', 'CURVE') and o != piso and o.name not in ('cuerpo', 'short') and not o.name.startswith('helper')]; pts = []
    for u in (0, .5, 1):
        e.pose(c, u); c.aplicar(); bpy.context.view_layer.update(); pts += [c.G[b].translation for b in c.G] + [c.G['head'].translation + c.G['head'].to_3x3() @ Vector((0, .2, 0))]
        pts += [o.matrix_world @ Vector(q) for o in fijos if not o.name.startswith('Torus') and 'riel' not in o and 'fuera' not in o for q in o.bound_box]
    pts = [V(p) for p in pts if -.05 < p.z < k.get('zmax', 2.25)]; mn = [min(p[i] for p in pts) for i in range(3)]; mx = [max(p[i] for p in pts) for i in range(3)]; cen = V([(a + b) / 2 for a, b in zip(mn, mx)])
    bpy.ops.object.camera_add(); cam = bpy.context.object; s.camera = cam; cam.data.lens = 60; dist = 5.2
    for _ in range(4):
        cam.location = cen + d.normalized() * dist; cam.rotation_euler = (cen - cam.location).to_track_quat('-Z', 'Y').to_euler(); bpy.context.view_layer.update(); q = [world_to_camera_view(s, cam, p) for p in pts]
        x0, x1, y0, y1 = min(a.x for a in q), max(a.x for a in q), min(a.y for a in q), max(a.y for a in q); m = max(x1 - x0, y1 - y0); Rm = cam.matrix_world.to_3x3(); esc = dist * 36 / cam.data.lens; cen = cen + Rm @ V((((x0 + x1) / 2 - .5) * esc, ((y0 + y1) / 2 - .5) * esc, 0)); cam.data.lens *= .88 / m
    return s, c, e, G
CUADROS, FPS = int(os.environ.get("CUADROS", 34)), 25
def pasos(v):
    """Lista de (uIzq, uDer) a renderizar y orden de reproducción (dos repeticiones ≈ 6 s)."""
    n = CUADROS; U = [.5 - .5 * math.cos(math.pi * i / (n - 1)) for i in range(n)]; ida = [0] * 4 + list(range(n)) + [n - 1] * 4 + list(range(n - 1, -1, -1))
    if v['k'].get('ciclo'): N = n * 2; return [(i / (N - 1), i / (N - 1)) for i in range(N)], (list(range(N)) + [0] * 8) * 2   # un recorrido completo que vuelve al inicio, dos veces
    if v['k'].get('lento'): N = n * 2; W = [.5 - .5 * math.cos(math.pi * i / (N - 1)) for i in range(N)]; W = [(w + i / (N - 1)) / 2 for i, w in enumerate(W)]; return [(u, u) for u in W], [0] * 6 + list(range(N)) + [N - 1] * 11 + list(range(N - 1, -1, -1))[:67]
    if v['k'].get('alt'): m = [i + n for i in ida]; return [(u, 0) for u in U] + [(0, u) for u in U], ida + m
    return [(u, u) for u in U], ida * 2
def unir(orden, carpeta, salida, r):
    s = bpy.data.scenes.new('union'); bpy.context.window.scene = s if bpy.context.window else s; s.sequence_editor_create(); sq = s.sequence_editor; S = sq.strips
    s.render.resolution_x = s.render.resolution_y = r; s.render.fps = FPS; s.frame_start = 1; s.frame_end = len(orden); s.view_settings.view_transform = 'Standard'
    f = S.new_effect(name='fondo', type='COLOR', channel=1, frame_start=1, length=len(orden)); f.color = (.0110, .0144, .0203) if False else (28 / 255, 32 / 255, 39 / 255)
    im = S.new_image(name='i', filepath=f'{carpeta}/{orden[0]:03d}.png', channel=2, frame_start=1)
    for i in orden[1:]: im.elements.append(f'{i:03d}.png')
    im.frame_final_duration = len(orden); im.blend_type = 'ALPHA_OVER'
    g = s.render.image_settings
    if hasattr(g, 'media_type'): g.media_type = 'VIDEO'
    g.file_format = 'FFMPEG'; q = s.render.ffmpeg; q.format = 'MPEG4'; q.codec = 'H264'; q.constant_rate_factor = 'HIGH'; q.ffmpeg_preset = 'GOOD'; q.gopsize = 25; q.audio_codec = 'NONE'; s.render.filepath = salida; s.render.use_file_extension = False
    bpy.ops.render.render(animation=True, scene=s.name)
def despierta():
    """Evita que Windows suspenda el equipo mientras se producen los videos (la pantalla sí puede apagarse)."""
    try:
        import ctypes; ctypes.windll.kernel32.SetThreadExecutionState(0x80000000 | 0x00000001)
    except Exception: pass
def main():
    despierta()
    vs, om = catalogo.cargar(); modo = ARG[0]
    if modo == 'hoja':
        sel = [i for i in range(int(ARG[1]), min(int(ARG[2]), len(vs)))]; os.makedirs(f'{AQUI}/hoja', exist_ok=True); vis = set()
        for i in sel:
            v = vs[i]; s, c, e, G = escena(v, 260, 6); P, _ = pasos(v); er = 0
            for j, u in enumerate([float(x) for x in os.environ.get('HU', '0,.5,1').split(',')]):
                er = max(er, max(abs(x) for x in e.pose(c, u, 0 if v['k'].get('alt') else None))); c.aplicar(); s.render.filepath = f'{AQUI}/hoja/{i:03d}_{j}.png'; bpy.ops.render.render(write_still=True)
            print('HOJA', i, v['ids'][0], 'err', round(er, 3), flush=True)
        return
    ini, fin = (int(ARG[1]), int(ARG[2])) if len(ARG) > 2 else (0, len(vs)); os.makedirs(f'{AQUI}/videos', exist_ok=True); r = 720; t00 = time.time(); hechos = 0; tot = [i for i in range(ini, min(fin, len(vs))) if not os.path.exists(f"{AQUI}/videos/{vs[i]['ids'][0]}.mp4")]
    json.dump({x: v['ids'][0] for v in vs for x in v['ids']}, open(f'{AQUI}/videos/indice.json', 'w'), indent=0); print(f'Faltan {len(tot)} videos de {len(vs)}.', flush=True)
    for i in tot:
        v = vs[i]; nom = v['ids'][0]; tmp = f'{AQUI}/temporal/{nom}'; os.makedirs(tmp, exist_ok=True); t0 = time.time(); s, c, e, G = escena(v, r, 40); P, orden = pasos(v)
        for j, (a, b) in enumerate(P):
            f = f'{tmp}/{j:03d}.png'
            if os.path.exists(f) and os.path.getsize(f) > 5000: continue
            e.pose(c, a, b); c.aplicar(); s.render.filepath = f; bpy.ops.render.render(write_still=True)
        unir(orden, tmp, f'{AQUI}/videos/{nom}.parcial.mp4', r); os.replace(f'{AQUI}/videos/{nom}.parcial.mp4', f'{AQUI}/videos/{nom}.mp4'); shutil.rmtree(tmp, ignore_errors=True); hechos += 1; m = (time.time() - t00) / hechos
        print(f'>>> {hechos} de {len(tot)}  {nom}  {time.time() - t0:.0f} s  faltan aprox. {m * (len(tot) - hechos) / 60:.0f} min  [{G or "CPU"}]', flush=True)
    print('===== TERMINADO =====', len(glob.glob(f'{AQUI}/videos/*.mp4')), 'videos en', f'{AQUI}/videos', flush=True)
main()
