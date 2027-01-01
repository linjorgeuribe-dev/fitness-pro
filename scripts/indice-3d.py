"""Actualiza src/anim/videos.json: qué video 3D (public/media/3d) le toca a cada ejercicio. Uso: python3 scripts/indice-3d.py"""
import json, os, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, f'{R}/scripts/animacion-3d')
import catalogo
v, _ = catalogo.cargar(); d = {i: x['ids'][0] for x in v for i in x['ids'] if os.path.exists(f"{R}/public/media/3d/{x['ids'][0]}.mp4")}
REVISADAS = {1, 2, 3}   # tandas que ya aprobó un entrenador
json.dump(sorted(i for x in v if x['k'].get('t', 1) not in REVISADAS for i in x['ids'] if i in d), open(f'{R}/src/anim/pendientes.json', 'w'), indent=0)
json.dump(dict(sorted(d.items())), open(f'{R}/src/anim/videos.json', 'w'), indent=0); print(len(d), 'ejercicios con video')
