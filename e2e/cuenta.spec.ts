import { expect, test, type Browser, type Page } from '@playwright/test'
import { PASSWORD as password, login, newEmail, register } from './ayuda'

async function device(browser: Browser) { const ctx = await browser.newContext(); const page = await ctx.newPage(); const errors: string[] = []; page.on('pageerror', (e) => errors.push(e.message)); return { ctx, page, errors } }
const settings = async (page: Page) => { await page.goto('/profile'); await page.getByRole('tab', { name: 'Ajustes y datos' }).click() }
const syncNow = async (page: Page) => { await settings(page); await page.getByRole('button', { name: 'Sincronizar ahora' }).click(); await expect(page.getByText('Sincronizado.')).toBeVisible() }

test('cuenta: registrar en un dispositivo, entrar en otro y sincronizar en ambos sentidos', async ({ browser }) => {
  // Dispositivo A: sin cuenta no se entra; crear cuenta, onboarding y un entrenamiento
  const email = newEmail(), A = await device(browser)
  await A.page.goto('/train')
  await expect(A.page.getByRole('heading', { name: 'Entrena con tu cuenta' })).toBeVisible()
  await expect(A.page.getByRole('navigation', { name: 'Principal' })).toHaveCount(0)
  await A.page.waitForTimeout(450); await A.page.screenshot({ path: 'docs/capturas/21-entrada.png' })
  await A.page.getByLabel('Correo', { exact: true }).fill(email)
  await A.page.locator('form input[type=password]').fill('corta')
  await A.page.getByRole('button', { name: 'Crear cuenta', exact: true }).click()
  await expect(A.page.getByRole('heading', { name: 'Entrena con tu cuenta' })).toBeVisible() // el navegador exige 10 caracteres
  await register(A.page, email)
  for (let i = 0; i < 3; i++) await A.page.getByRole('button', { name: 'Continuar' }).click()
  await A.page.getByLabel('Nombre (opcional)').fill('Ana')
  await A.page.getByRole('button', { name: 'Crear mi rutina' }).click()
  await A.page.getByRole('button', { name: 'Empezar entrenamiento' }).click()
  await A.page.getByLabel(/Peso serie 1/).first().fill('40')
  await A.page.getByRole('button', { name: 'Completar serie 1' }).first().click()
  await A.page.getByRole('button', { name: 'Finalizar' }).click()
  await A.page.getByRole('dialog').getByRole('button', { name: 'Finalizar' }).click()
  await expect(A.page).toHaveURL(/session\//)

  await settings(A.page)
  await expect(A.page.getByText(`Sesión iniciada como ${email}`)).toBeVisible()
  await expect(A.page.getByText(/Última sincronización/)).toBeVisible()
  await A.page.screenshot({ path: 'docs/capturas/13-cuenta.png' })

  // Dispositivo B: «Ya tengo cuenta» → llegan perfil, rutina e historial
  const B = await device(browser)
  await B.page.goto('/')
  await login(B.page, email, 'equivocada-123')
  await expect(B.page.getByRole('alert')).toHaveText('Correo o contraseña incorrectos.')
  await B.page.locator('form input[type=password]').first().fill(password)
  await B.page.getByRole('button', { name: 'Iniciar sesión', exact: true }).click()
  await expect(B.page.getByRole('heading', { name: /Ana/ })).toBeVisible()
  await B.page.goto('/progress')
  await expect(B.page.getByRole('link', { name: /Cuerpo completo A/ })).toBeVisible()

  // B registra peso corporal y elimina la rutina → A lo recibe
  await B.page.getByLabel(/Peso de hoy/).fill('80'); await B.page.getByRole('button', { name: 'Guardar' }).click()
  await B.page.goto('/train'); await B.page.locator('a[href^="/routine/"]').first().click()
  await B.page.getByRole('button', { name: 'Eliminar' }).click(); await B.page.getByRole('button', { name: 'Eliminar rutina' }).click()
  await expect(B.page.getByText('Sin rutinas todavía')).toBeVisible()
  await syncNow(B.page)
  await syncNow(A.page)
  await A.page.goto('/train'); await expect(A.page.getByText('Sin rutinas todavía')).toBeVisible()
  await A.page.goto('/progress'); await expect(A.page.getByRole('link', { name: /Cuerpo completo A/ })).toBeVisible() // el historial sigue

  // La sesión sobrevive a recargar; cerrar sesión vacía el dispositivo
  await A.page.reload(); await settings(A.page)
  await expect(A.page.getByText(`Sesión iniciada como ${email}`)).toBeVisible()
  await A.page.getByRole('button', { name: 'Cerrar sesión' }).click()
  await expect(A.page.getByRole('heading', { name: 'Entrena con tu cuenta' })).toBeVisible()
  await expect(A.page.getByText('Hay datos en este dispositivo')).toHaveCount(0)

  // Eliminar la cuenta desde B: exige contraseña; después ya no se puede entrar
  await settings(B.page)
  await B.page.getByRole('button', { name: 'Eliminar cuenta' }).click()
  await B.page.getByLabel('Confirma tu contraseña').fill(password)
  await B.page.getByRole('dialog').getByRole('button', { name: 'Eliminar cuenta' }).click()
  await expect(B.page.getByRole('heading', { name: 'Entrena con tu cuenta' })).toBeVisible()
  await login(B.page, email)
  await expect(B.page.getByRole('alert')).toHaveText('Correo o contraseña incorrectos.')
  expect([...A.errors, ...B.errors]).toEqual([])
  await A.ctx.close(); await B.ctx.close()
})

const quickSetup = async (page: Page, name: string) => {
  for (let i = 0; i < 3; i++) await page.getByRole('button', { name: 'Continuar' }).click()
  await page.getByLabel('Nombre (opcional)').fill(name)
  await page.getByRole('button', { name: 'Crear mi rutina' }).click()
  await expect(page.getByRole('heading', { name: new RegExp(name) })).toBeVisible()
}

test('dos personas en el mismo teléfono: cada una recupera solo lo suyo', async ({ page }) => {
  const ana = await register(page, newEmail('ana')); await quickSetup(page, 'Ana')
  await settings(page); await page.getByRole('button', { name: 'Cerrar sesión' }).click()
  await expect(page.getByRole('heading', { name: 'Entrena con tu cuenta' })).toBeVisible()
  await register(page, newEmail('beto')); await quickSetup(page, 'Beto') // empieza de cero, sin el perfil de Ana
  await settings(page); await page.getByRole('button', { name: 'Cerrar sesión' }).click()
  await login(page, ana)
  await expect(page.getByRole('heading', { name: /Ana/ })).toBeVisible()
})

test('sin conexión al cerrar sesión avisa; con la sesión vencida se sigue entrenando y se vuelve a entrar', async ({ page, context }) => {
  const email = await register(page); await quickSetup(page, 'Ana'); await syncNow(page)
  await context.setOffline(true)
  await page.getByRole('button', { name: 'Claro' }).click() // cambio sin subir
  await page.getByRole('button', { name: 'Cerrar sesión' }).click()
  await expect(page.getByText(/1 cambio todavía no se ha subido/)).toBeVisible()
  await page.getByRole('dialog').getByRole('button', { name: 'Cancelar' }).click()
  await context.setOffline(false)

  await context.clearCookies(); await page.reload()
  await expect(page.getByText('Tu sesión venció.')).toBeVisible()
  await page.goto('/train'); await expect(page.getByRole('button', { name: 'Entreno libre' })).toBeVisible()
  await page.getByRole('button', { name: 'Volver a entrar' }).click()
  const dlg = page.getByRole('dialog')
  await expect(dlg.getByLabel('Correo', { exact: true })).toHaveValue(email)
  await dlg.locator('input[type=password]').fill(password); await dlg.getByRole('button', { name: 'Iniciar sesión' }).click()
  await expect(page.getByText('Tu sesión venció.')).toHaveCount(0)
  await syncNow(page)
})

test('datos previos sin cuenta: se avisa, y pasan a la cuenta al registrarse', async ({ page }) => {
  await page.goto('/')
  await expect(page.getByRole('heading', { name: 'Entrena con tu cuenta' })).toBeVisible()
  await page.evaluate(() => new Promise<void>((ok, no) => { const r = indexedDB.open('fitness-pro'); r.onerror = no; r.onsuccess = () => {
    const t = r.result.transaction('profile', 'readwrite'); t.oncomplete = () => { r.result.close(); ok() }
    t.objectStore('profile').put({ id: 'me', name: 'Previa', level: 1, goal: 'hypertrophy', days: 3, minutes: 60, equipment: ['body'], priority: [], limitations: '', units: 'kg', theme: 'dark', restSound: true, createdAt: 1 }) } }))
  await page.reload()
  await expect(page.getByText('Hay datos en este dispositivo')).toBeVisible()
  await page.getByLabel('Correo', { exact: true }).fill(newEmail()); await page.locator('form input[type=password]').fill(password)
  await page.getByRole('button', { name: 'Crear cuenta', exact: true }).click()
  await expect(page.getByRole('heading', { name: /Previa/ })).toBeVisible()
  await syncNow(page)
})
