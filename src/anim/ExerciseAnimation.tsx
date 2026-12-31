import { useEffect, useState } from 'react'
import { MOVES } from './moves'
import { buildMove } from './templates'
import { mix, phase, solve } from './rig'
import { Figure } from './Figure'
import { FigureFront, buildFront, mixFront, solveFront } from './front'
import VIDEOS from './videos.json'
import type { Exercise } from '../lib/types'

export const videoUrl = (id: string): string | null => { const v = (VIDEOS as Record<string, string>)[id]; return v ? `/media/3d/${v}.mp4?v=1` : null }

/** Descarga el video completo (así el service worker puede guardarlo para usarlo sin conexión) y lo entrega como URL local. */
function useVideo(url: string | null) {
  const [src, setSrc] = useState<string | null>(null)
  useEffect(() => {
    setSrc(null)
    if (!url) return
    const ctl = new AbortController(); let local: string | null = null
    fetch(url, { signal: ctl.signal }).then((r) => { if (!r.ok || !r.headers.get('content-type')?.startsWith('video/')) throw new Error('sin video'); return r.blob() })
      .then((b) => { if (!ctl.signal.aborted) { local = URL.createObjectURL(b); setSrc(local) } }).catch(() => { /* sin conexión: se queda el esquema 2D */ })
    return () => { ctl.abort(); if (local) URL.revokeObjectURL(local) }
  }, [url])
  return [src, () => setSrc(null)] as const
}

/** Esquema animado del movimiento (figura propia dibujada por programa). Devuelve null si el ejercicio aún no tiene. */
export function ExerciseAnimation({ ex }: { ex: Exercise }) {
  // Posturas afinadas a mano si existen; si no, la plantilla de su familia de movimiento.
  const side = MOVES[ex.id] ?? buildMove(ex), front = side ? null : buildFront(ex), move = side ?? front
  const still = typeof window !== 'undefined' && window.matchMedia?.('(prefers-reduced-motion: reduce)').matches
  const [t, setT] = useState(still ? 0.5 : 0), url = videoUrl(ex.id), [src, fallo] = useVideo(url)
  useEffect(() => {
    if (!move || still || src) return
    let raf = 0; const t0 = performance.now()
    const tick = (now: number) => { setT(phase((now - t0) / 1000)); raf = requestAnimationFrame(tick) }
    raf = requestAnimationFrame(tick)
    return () => cancelAnimationFrame(raf)
  }, [move, still, src])
  if (!move) return null
  return (
    <figure className="overflow-hidden rounded-2xl border border-line">
      {src ? <video src={src} aria-label={`Video 3D de ${ex.n}`} className="aspect-square w-full bg-[#1c2027] object-cover" autoPlay={!still} controls={still} loop muted playsInline onError={fallo} />
      : <div className={url ? 'grid aspect-square place-items-center bg-[#171a1f]' : 'aspect-[3/2]'} aria-label={`Esquema animado de ${ex.n}`}>{side ? <Figure pose={solve(mix(side.a, side.b, t))} props={side.props} primary={ex.p} secondary={ex.s} /> : <FigureFront pose={solveFront(mixFront(front!.a, front!.b, t))} move={front!} primary={ex.p} secondary={ex.s} />}</div>}
      <figcaption className="bg-raised px-3 py-2 text-sm"><b>Clave técnica:</b> {move.cue}<span className="mt-1 block text-xs text-mute">{src ? 'Modelo 3D con músculos principales en rojo y secundarios en naranja. Ilustrativo; revisión por un entrenador pendiente.' : <>{front ? (front.view === 'arriba' ? 'Vista desde arriba. ' : 'Vista de frente. ') : ''}Esquema del movimiento con músculos principales en naranja y secundarios en amarillo. Ilustrativo; revisión por un entrenador pendiente.</>}</span></figcaption>
    </figure>
  )
}
