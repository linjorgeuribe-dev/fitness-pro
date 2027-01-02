import { useEffect, useState, type ReactNode } from 'react'
import { useNavigate } from 'react-router-dom'
import { useLiveQuery } from 'dexie-react-hooks'
import { db, wipeAll } from '../lib/db'
import { syncNow } from '../lib/sync'
import { SignInForm, SignOutButton } from '../components/AccountCard'
import { Button, Card, Sheet } from '../components/ui'

const Frame = ({ title, children }: { title: string; children: ReactNode }) => (
  <main className="mx-auto flex min-h-dvh max-w-xl flex-col px-5 pb-6 pt-8">
    <div className="mb-8 flex items-center gap-3"><img src="/icon.svg" alt="" className="size-9" /><span className="text-lg font-extrabold">Fitness Pro</span></div>
    <h1 className="mb-2 text-3xl font-extrabold tracking-tight">{title}</h1>
    {children}
  </main>
)

/** Entrada a la app: sin cuenta no se pasa de aquí. */
export default function Welcome() {
  const orphan = useLiveQuery(async () => (await Promise.all([db.profile, db.routines, db.sessions, db.body, db.days, db.measures, db.photos].map((t) => t.count()))).some((n) => n > 0), [])
  const [confirm, setConfirm] = useState(false), navigate = useNavigate()
  useEffect(() => { navigate('/', { replace: true }) }, []) // quien entre empieza en Inicio, no donde estaba la persona anterior
  return (
    <Frame title="Entrena con tu cuenta">
      <p className="mb-6 text-mute">Tus rutinas y tu historial se guardan en tu cuenta y te siguen a cualquier teléfono. Necesitas internet para entrar; después puedes entrenar sin conexión.</p>
      {orphan && <Card className="mb-6">
        <h2 className="font-extrabold">Hay datos en este dispositivo</h2>
        <p className="mt-1 text-sm text-mute">Se guardarán en la cuenta con la que entres. Si son de otra persona, bórralos antes de continuar.</p>
        <Button className="mt-3" onClick={() => setConfirm(true)}>No son míos</Button>
      </Card>}
      <SignInForm initial="register" />
      <Sheet open={confirm} onClose={() => setConfirm(false)} title="¿Borrar los datos de este dispositivo?">
        <p className="text-sm text-mute">Se eliminan el perfil, las rutinas, el historial y las fotos que no están en ninguna cuenta. No se puede deshacer.</p>
        <div className="mt-4 flex gap-3"><Button className="flex-1" onClick={() => setConfirm(false)}>Cancelar</Button><Button variant="danger" className="flex-1" onClick={async () => { await wipeAll(); setConfirm(false) }}>Borrar todo</Button></div>
      </Sheet>
    </Frame>
  )
}

/** Dispositivo recién vinculado: espera la primera descarga para no pedir un perfil que ya existe en la cuenta. */
export function FirstSync({ expired }: { expired?: boolean }) {
  const [err, setErr] = useState('')
  const load = () => { setErr(''); syncNow().catch((e) => setErr(e?.message ?? 'No se pudo completar.')) }
  useEffect(load, [])
  return (
    <Frame title="Preparando tu cuenta">
      {err ? <><p className="mb-4 text-sm text-bad" role="alert">{err}</p>
        <div className="flex flex-wrap gap-3">{!expired && <Button variant="primary" onClick={load}>Reintentar</Button>}<SignOutButton /></div></>
        : <p className="text-mute" role="status">Descargando tus datos…</p>}
    </Frame>
  )
}
