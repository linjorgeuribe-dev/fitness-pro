import { useState } from 'react'
import { CloudAlert, CloudCheck, RefreshCw } from 'lucide-react'
import { deleteAccount, signIn, signOut, signOutRisk, syncNow, useAccount } from '../lib/sync'
import { Button, Card, Field, Sheet, inputCls } from './ui'

/** Formulario de acceso. Con `lockedEmail` solo se puede volver a entrar a esa cuenta (sesión vencida). */
export function SignInForm({ initial = 'login', lockedEmail, onDone }: { initial?: 'login' | 'register'; lockedEmail?: string; onDone?: () => void }) {
  const [mode, setMode] = useState(initial), [email, setEmail] = useState(lockedEmail ?? ''), [password, setPassword] = useState('')
  const [busy, setBusy] = useState(false), [err, setErr] = useState('')
  const submit = async (e: React.FormEvent) => {
    e.preventDefault(); setBusy(true); setErr('')
    try { await signIn(mode, email, password); onDone?.() } catch (x: any) { setErr(x?.message ?? 'No se pudo completar.') } finally { setBusy(false) }
  }
  return (
    <form onSubmit={submit} className="space-y-3">
      <Field label="Correo"><input className={inputCls} type="email" required readOnly={!!lockedEmail} autoComplete="email" inputMode="email" value={email} onChange={(e) => setEmail(e.target.value)} /></Field>
      <Field label="Contraseña" hint={mode === 'register' ? 'Mínimo 10 caracteres. Guárdala bien: todavía no hay recuperación por correo.' : undefined}>
        <input className={inputCls} type="password" required minLength={mode === 'register' ? 10 : 1} maxLength={200} autoComplete={mode === 'register' ? 'new-password' : 'current-password'} value={password} onChange={(e) => setPassword(e.target.value)} /></Field>
      {err && <p className="text-sm text-bad" role="alert">{err}</p>}
      <Button type="submit" variant="primary" className="w-full" disabled={busy}>{busy ? 'Un momento…' : mode === 'register' ? 'Crear cuenta' : 'Iniciar sesión'}</Button>
      {!lockedEmail && <button type="button" className="mx-auto block min-h-11 px-3 text-sm font-semibold text-ember" onClick={() => { setMode(mode === 'login' ? 'register' : 'login'); setErr('') }}>
        {mode === 'login' ? '¿No tienes cuenta? Crear una' : 'Ya tengo cuenta'}</button>}
    </form>
  )
}

const plural = (n: number, one: string, many: string) => `${n} ${n === 1 ? one : many}`

/** Cierra la sesión y vacía el dispositivo; si algo se perdería, lo dice y pide confirmación. */
export function SignOutButton() {
  const [busy, setBusy] = useState(false), [risk, setRisk] = useState<{ pending: number; photos: number } | null>(null)
  const start = async () => {
    setBusy(true)
    try { const r = await signOutRisk(); if (r.pending || r.photos) setRisk(r); else await signOut() } finally { setBusy(false) }
  }
  const go = async () => { setBusy(true); try { await signOut() } finally { setBusy(false) } }
  return <>
    <Button disabled={busy} onClick={start}>{busy && !risk ? 'Guardando…' : 'Cerrar sesión'}</Button>
    <Sheet open={!!risk} onClose={() => setRisk(null)} title="Hay datos que se perderían">
      <div className="space-y-2 text-sm text-mute">
        {!!risk?.pending && <p>{plural(risk.pending, 'cambio todavía no se ha subido', 'cambios todavía no se han subido')} a tu cuenta. Conéctate a internet e inténtalo de nuevo para conservarlos.</p>}
        {!!risk?.photos && <p>{plural(risk.photos, 'foto de progreso está', 'fotos de progreso están')} solo en este dispositivo y no se pueden recuperar después.</p>}
        <p>Al cerrar sesión se borran de este dispositivo todos tus datos. Lo ya sincronizado sigue en tu cuenta.</p>
      </div>
      <div className="mt-4 flex gap-3"><Button className="flex-1" onClick={() => setRisk(null)}>Cancelar</Button><Button variant="danger" className="flex-1" disabled={busy} onClick={go}>Cerrar y borrar</Button></div>
    </Sheet>
  </>
}

/** Aviso en toda la app cuando la sesión venció: se puede seguir entrenando, pero no se respalda. */
export function ExpiredBanner() {
  const acct = useAccount(), [open, setOpen] = useState(false)
  if (!acct?.expired) return null
  return (
    <div className="mx-auto flex max-w-3xl flex-wrap items-center gap-3 px-4 pt-4">
      <p className="flex-1 text-sm" role="status"><b>Tu sesión venció.</b> Lo que registres se guarda en este dispositivo, pero no en tu cuenta.</p>
      <Button size="sm" onClick={() => setOpen(true)}>Volver a entrar</Button>
      <Sheet open={open} onClose={() => setOpen(false)} title="Volver a entrar"><SignInForm lockedEmail={acct.email} onDone={() => setOpen(false)} /></Sheet>
    </div>
  )
}

export function AccountCard() {
  const acct = useAccount()
  const [busy, setBusy] = useState(false), [msg, setMsg] = useState(''), [del, setDel] = useState(false), [pw, setPw] = useState('')
  const run = async (fn: () => Promise<unknown>, ok: string) => { setBusy(true); setMsg(''); try { await fn(); setMsg(ok) } catch (x: any) { setMsg(x?.message ?? 'No se pudo completar.') } finally { setBusy(false) } }
  if (!acct) return null
  return (
    <Card>
      <h2 className="flex items-center gap-2 font-extrabold">{acct.expired ? <CloudAlert size={20} className="text-amber" aria-hidden /> : <CloudCheck size={20} className="text-ok" aria-hidden />} Cuenta y sincronización</h2>
      <p className="mt-1 text-sm">Sesión iniciada como <b>{acct.email}</b></p>
      <p className="text-sm text-mute" aria-live="polite">{acct.lastSync ? `Última sincronización: ${new Date(acct.lastSync).toLocaleString('es-MX', { dateStyle: 'medium', timeStyle: 'short' })}` : 'Aún sin sincronizar.'}</p>
      <div className="mt-3 flex flex-wrap gap-2">
        <Button disabled={busy} onClick={() => run(syncNow, 'Sincronizado.')}><RefreshCw size={16} className={busy ? 'animate-spin' : ''} /> Sincronizar ahora</Button>
        <SignOutButton />
        <Button variant="danger" disabled={busy} onClick={() => { setMsg(''); setDel(true) }}>Eliminar cuenta</Button>
      </div>
      <p className="mt-3 text-sm text-mute">Al cerrar sesión tus datos se guardan en tu cuenta y se borran de este dispositivo, para que otra persona pueda usarlo.</p>
      {msg && !del && <p className="mt-3 text-sm" role="status">{msg}</p>}
      <Sheet open={del} onClose={() => setDel(false)} title="¿Eliminar tu cuenta?">
        <p className="text-sm text-mute">Se borran tu cuenta y todos tus datos, tanto del servidor como de este dispositivo, incluidas las fotos. No se puede deshacer; descarga antes un respaldo si quieres conservar tu historial.</p>
        <form className="mt-4 space-y-3" onSubmit={(e) => { e.preventDefault(); run(() => deleteAccount(pw), '') }}>
          <Field label="Confirma tu contraseña"><input className={inputCls} type="password" required autoComplete="current-password" value={pw} onChange={(e) => setPw(e.target.value)} /></Field>
          {msg && <p className="text-sm text-bad" role="alert">{msg}</p>}
          <div className="flex gap-3"><Button type="button" className="flex-1" onClick={() => setDel(false)}>Cancelar</Button><Button type="submit" variant="danger" className="flex-1" disabled={busy}>Eliminar cuenta</Button></div>
        </form>
      </Sheet>
    </Card>
  )
}
