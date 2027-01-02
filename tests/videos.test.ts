import { describe, expect, it } from 'vitest'
import { existsSync, readdirSync, readFileSync } from 'node:fs'
import VIDEOS from '../src/anim/videos.json'
import CLAVES from '../src/anim/claves.json'
import PENDIENTES from '../src/anim/pendientes.json'
import { clave, revisado, videoUrl } from '../src/anim/ExerciseVideo'
import type { Exercise } from '../src/lib/types'

const data = JSON.parse(readFileSync('public/data/exercises.json', 'utf8')) as { items: Exercise[]; retired: Exercise[] }
const instr = JSON.parse(readFileSync('public/data/instructions.json', 'utf8')) as Record<string, string[]>
const ids = new Set(data.items.map((x) => x.id))

describe('videos 3D', () => {
  it('cada video indicado existe, es de un ejercicio vigente y no sobra ninguno', () => {
    for (const [id, v] of Object.entries(VIDEOS)) { expect(ids.has(id), id).toBe(true); expect(existsSync(`public/media/3d/${v}.mp4`), v).toBe(true) }
    const usados = new Set(Object.values(VIDEOS).map((v) => `${v}.mp4`)); for (const f of readdirSync('public/media/3d')) expect(usados.has(f), f).toBe(true)
    expect(videoUrl('Barbell_Squat')).toMatch(/^\/media\/3d\/.+\.mp4/); expect(videoUrl('no-existe')).toBeNull()
  })
  it('todos los ejercicios vigentes tienen video', () => { for (const id of ids) expect(videoUrl(id), id).toBeTruthy() })
  it('todo ejercicio con video tiene clave técnica, y ninguna clave apunta a un retirado', () => {
    for (const id of Object.keys(VIDEOS)) expect(clave(id), id).toBeTruthy()
    for (const id of Object.keys(CLAVES)) expect(ids.has(id), id).toBe(true)
  })
})

describe('revisión por un entrenador', () => {
  it('solo se marca pendiente un ejercicio que tiene video', () => { for (const id of PENDIENTES as string[]) { expect(videoUrl(id), id).toBeTruthy(); expect(revisado(id)).toBe(false) } expect(revisado('Barbell_Squat')).toBe(true) })
})

describe('catálogo de trabajo muscular', () => {
  it('no incluye cardio, estiramientos, pliometría, strongman, saltos ni caminatas', () => {
    for (const x of data.items) { expect(['strength', 'powerlifting', 'olympic weightlifting'], x.id).toContain(x.c); expect(x.e, x.id).not.toMatch(/\b(walk(ing)?|sprints?|run(ning)?|jump(ing)?|hops?|skipping)\b/i) }
  })
  it('conserva fuerza con peso y con peso corporal', () => { for (const id of ['Barbell_Squat', 'Dumbbell_Lunges', 'Pushups', 'Pullups', 'Crunches', 'Plank', 'Clean_and_Jerk']) expect(ids.has(id), id).toBe(true) })
  it('los retirados guardan nombre y músculos, sin fotos ni instrucciones', () => {
    expect(data.retired.length).toBeGreaterThan(200)
    for (const x of data.retired) { expect(ids.has(x.id), x.id).toBe(false); expect(x.ret).toBe(1); expect(x.n).toBeTruthy(); expect(x.p.length).toBeGreaterThan(0); expect(instr[x.id]).toBeUndefined(); expect(existsSync(`public/media/ex/${x.id}`), x.id).toBe(false) }
  })
})
