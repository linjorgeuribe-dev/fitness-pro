import 'fake-indexeddb/auto'
import { beforeEach, describe, expect, it } from 'vitest'
import { handle, type Db } from '../server/core.ts'
import { memoryDb } from '../server/pglite-db.ts'
import { db } from '../src/lib/db'
import { deleteAccount, pendingCount, signIn, signOut, syncNow, type Account } from '../src/lib/sync'

const O = 'https://app.test', PW = 'clave-de-prueba-1', ANA = 'ana@example.com', BETO = 'beto@example.com'
let server: Db, cookie = '', online = true
globalThis.fetch = (async (path: string, o: RequestInit) => {
  if (!online) throw new TypeError('sin red')
  const r = await handle(new Request(O + path, { method: o.method, body: o.body, headers: { ...(o.headers as any), origin: O, cookie } }), { db: server, ip: '1.1.1.1', secure: true })
  const c = r.headers.get('set-cookie'); if (c) cookie = c.split(';')[0]
  return r
}) as any
const acct = async () => (await db.kv.get('account'))?.value as Account | undefined
const weigh = (id: string) => db.body.put({ id, date: '2027-01-01', kg: 60 } as any)
const stored = async () => (await server.query(`select u.email, r.id from records r join users u on u.id = r.user_id where not r.deleted order by 1, 2`)).map((r) => `${r.email}:${r.id}`)

beforeEach(async () => { online = true; cookie = ''; server = await memoryDb(); await Promise.all(db.tables.map((t) => t.clear())) })

describe('un teléfono, varias personas', () => {
  it('cerrar sesión sube lo pendiente, borra el dispositivo y la siguiente persona no recibe nada ajeno', async () => {
    await signIn('register', ANA, PW); await weigh('a1')
    await signOut()
    expect(await db.body.count()).toBe(0); expect(await acct()).toBeUndefined()
    await signIn('register', BETO, PW); await weigh('b1'); await syncNow()
    expect(await stored()).toEqual([`${ANA}:a1`, `${BETO}:b1`])
    await signOut(); await signIn('login', ANA, PW)
    expect((await db.body.toArray()).map((x) => x.id)).toEqual(['a1'])
  })
  it('no deja entrar con otra cuenta mientras haya una en el dispositivo', async () => {
    await signIn('register', ANA, PW); await weigh('a1')
    await expect(signIn('register', BETO, PW)).rejects.toThrow(/Cierra/)
    expect((await acct())?.email).toBe(ANA); expect(await db.body.count()).toBe(1)
  })
  it('el servidor rechaza datos de una cuenta enviados con la sesión de otra', async () => {
    await signIn('register', ANA, PW); const ana = cookie
    await signOut(); await signIn('register', BETO, PW); await weigh('b1')
    await fetch('/api/login', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify({ email: ANA, password: PW }) })
    expect(cookie).not.toBe(ana)
    await expect(syncNow()).rejects.toMatchObject({ status: 401 })
    expect(await stored()).toEqual([]); expect((await acct())?.expired).toBe(true)
  })
})

describe('datos y sesión', () => {
  it('los datos previos sin cuenta pasan a la cuenta creada', async () => {
    await weigh('previo'); await signIn('register', ANA, PW)
    expect(await stored()).toEqual([`${ANA}:previo`])
  })
  it('sesión vencida: conserva los datos y al volver a entrar se suben altas y borrados', async () => {
    await signIn('register', ANA, PW); await weigh('a1'); await weigh('a2'); await syncNow()
    await server.query('delete from auth_sessions')
    await db.body.delete('a1'); await weigh('a3')
    await expect(syncNow()).rejects.toMatchObject({ status: 401 })
    expect(await acct()).toMatchObject({ email: ANA, expired: true }); expect(await db.body.count()).toBe(2)
    await signIn('login', ' Ana@Example.com ', PW)
    expect((await acct())?.expired).toBeFalsy(); expect(await stored()).toEqual([`${ANA}:a2`, `${ANA}:a3`])
  })
  it('sin conexión cuenta lo que falta por subir y permite cerrar igual', async () => {
    await signIn('register', ANA, PW); await weigh('a1'); await syncNow(); expect(await pendingCount()).toBe(0)
    online = false; await weigh('a2'); await db.body.delete('a1'); expect(await pendingCount()).toBe(2)
    await signOut(); expect(await db.body.count()).toBe(0); expect(await acct()).toBeUndefined()
  })
  it('entrar sigue siendo válido si la primera descarga falla; queda marcada como pendiente', async () => {
    await signIn('register', ANA, PW); await weigh('a1'); await signOut()
    const real = globalThis.fetch
    globalThis.fetch = (async (p: string, o: any) => { if (p === '/api/sync') throw new TypeError('sin red'); return real(p, o) }) as any
    try { await signIn('login', ANA, PW) } finally { globalThis.fetch = real }
    expect(await acct()).toMatchObject({ email: ANA, lastSync: null })
    await syncNow(); expect(await db.body.count()).toBe(1)
  })
  it('una sincronización en curso no revive la cuenta tras cerrar sesión', async () => {
    await signIn('register', ANA, PW); await weigh('a1')
    const s = syncNow(); await signOut(); await s.catch(() => {})
    expect(await acct()).toBeUndefined(); expect(await db.body.count()).toBe(0)
  })
  it('eliminar la cuenta borra servidor y dispositivo; con contraseña incorrecta no borra nada', async () => {
    await signIn('register', ANA, PW); await weigh('a1'); await syncNow()
    await expect(deleteAccount('otra-clave-123')).rejects.toThrow(/incorrecta/)
    expect(await db.body.count()).toBe(1); expect((await acct())?.expired).toBeFalsy()
    await deleteAccount(PW)
    expect(await stored()).toEqual([]); expect(await db.body.count()).toBe(0)
  })
})
