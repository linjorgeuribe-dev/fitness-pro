#!/usr/bin/env python3
"""Reglas del catálogo: solo trabajo muscular. Retira cardio, estiramientos, pliometría, strongman y lo que consiste en
caminar, correr, saltar o equilibrarse. Se aplica sobre public/data/ y puede repetirse sin efectos extra.
Los retirados quedan en `retired` (nombre, equipo y músculos) para que rutinas e historial viejos sigan leyéndose."""
import json, os, shutil
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CATEGORIAS = {'cardio', 'stretching', 'plyometrics', 'strongman'}
SUELTOS = {'Wind_Sprints', 'Battling_Ropes', 'Rope_Climb', 'Balance_Board', 'Downward_Facing_Balance', 'Spider_Crawl', 'Bodyweight_Walking_Lunge', 'Barbell_Walking_Lunge', 'Freehand_Jump_Squat', 'Weighted_Jump_Squat',
           'Kneeling_Jump_Squat', 'Lunge_Sprint', 'Plyo_Kettlebell_Pushups', 'One-Arm_Medicine_Ball_Slam', 'Monster_Walk', 'Sled_Overhead_Backward_Walk'}
fuera = lambda x: x['c'] in CATEGORIAS or x['id'] in SUELTOS
def aplicar():
    p = f'{R}/public/data/exercises.json'; d = json.load(open(p, encoding='utf-8')); q = f'{R}/public/data/instructions.json'; ins = json.load(open(q, encoding='utf-8')); ids = {x['id'] for x in d['items']} | {x['id'] for x in d.get('retired', [])}
    assert not SUELTOS - ids, SUELTOS - ids
    ya = {x['id']: x for x in d.get('retired', [])}; ya.update({x['id']: {**x, 'ret': 1} for x in d['items'] if fuera(x)}); d['items'] = [x for x in d['items'] if not fuera(x)]; d['retired'] = list(ya.values())
    d['meta'].update(count=len(d['items']), translated=sum(x['tr'] for x in d['items']), retired=len(ya))
    for i in ya: ins.pop(i, None); shutil.rmtree(f'{R}/public/media/ex/{i}', ignore_errors=True)
    json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':')); json.dump(ins, open(q, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':')); print(d['meta'])
if __name__ == '__main__': aplicar()
