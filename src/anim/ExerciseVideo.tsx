import { useEffect, useState } from 'react'
import VIDEOS from './videos.json'
import CLAVES from './claves.json'
import PENDIENTES from './pendientes.json'
import type { Exercise } from '../lib/types'

export const videoUrl = (id: string): string | null => { const v = (VIDEOS as Record<string, string>)[id]; return v ? `/media/3d/${v}.mp4?v=1` : null }
/** Un entrenador aprobó el movimiento. Los videos nuevos entran en `pendientes.json` hasta que alguien los revise. */
export const revisado = (id: string): boolean => !(PENDIENTES as string[]).includes(id)
export const clave = (id: string): string | undefined => (CLAVES as Record<string, string>)[id]

/** Descarga el video completo (así el service worker puede guardarlo para usarlo sin conexión) y lo entrega como URL local. */
function useVideo(url: string | null) {
  const [st, set] = useState<{ src: string | null; fallo: boolean }>({ src: null, fallo: false })
  useEffect(() => {
    set({ src: null, fallo: false })
    if (!url) return
    const ctl = new AbortController(); let local: string | null = null
    fetch(url, { signal: ctl.signal }).then((r) => { if (!r.ok || !r.headers.get('content-type')?.startsWith('video/')) throw new Error('sin video'); return r.blob() })
      .then((b) => { if (!ctl.signal.aborted) { local = URL.createObjectURL(b); set({ src: local, fallo: false }) } })
      .catch(() => { if (!ctl.signal.aborted) set({ src: null, fallo: true }) })
    return () => { ctl.abort(); if (local) URL.revokeObjectURL(local) }
  }, [url])
  return { ...st, fallar: () => set({ src: null, fallo: true }) }
}

/** Video 3D del ejercicio con su clave técnica. Si no hay video, o no se puede cargar, muestra `fotos` en su lugar. */
export function ExerciseVideo({ ex, fotos }: { ex: Exercise; fotos: React.ReactNode }) {
  const url = videoUrl(ex.id), { src, fallo, fallar } = useVideo(url), cue = clave(ex.id)
  const still = typeof window !== 'undefined' && window.matchMedia?.('(prefers-reduced-motion: reduce)').matches
  if (!url || fallo) return <>{fotos}{cue && <p className="rounded-2xl bg-raised px-3 py-2 text-sm"><b>Clave técnica:</b> {cue}</p>}</>
  return (
    <figure className="overflow-hidden rounded-2xl border border-line">
      {src ? <video src={src} aria-label={`Video 3D de ${ex.n}`} className="aspect-square w-full bg-[#1c2027] object-cover" autoPlay={!still} controls={still} loop muted playsInline onError={fallar} />
        : <div role="status" className="grid aspect-square place-items-center bg-[#1c2027] text-sm text-mute">Cargando video…</div>}
      <figcaption className="bg-raised px-3 py-2 text-sm">{cue && <><b>Clave técnica:</b> {cue}</>}<span className="mt-1 block text-xs text-mute">{ex.p.includes('neck') ? 'Modelo 3D; los músculos del cuello no se colorean.' : 'Modelo 3D con músculos principales en rojo y secundarios en naranja.'} {revisado(ex.id) ? 'Movimiento revisado por un entrenador.' : 'Ilustrativo; revisión por un entrenador pendiente.'}</span></figcaption>
    </figure>
  )
}
