import { expect, type Page } from '@playwright/test'
export const PASSWORD = 'clave-de-prueba-1'
let n = 0
export const newEmail = (who = 'e2e') => `${who}-${Date.now()}-${n++}@example.com`
/** Crea una cuenta nueva desde la pantalla de entrada y espera al onboarding. */
export async function register(page: Page, email = newEmail()) {
  await page.goto('/')
  await page.getByLabel('Correo', { exact: true }).fill(email)
  await page.locator('form input[type=password]').fill(PASSWORD)
  await page.getByRole('button', { name: 'Crear cuenta', exact: true }).click()
  await expect(page.getByRole('heading', { name: '¿Qué quieres lograr?' })).toBeVisible()
  return email
}
export async function login(page: Page, email: string, password = PASSWORD) {
  await page.getByRole('button', { name: 'Ya tengo cuenta', exact: true }).click()
  await page.getByLabel('Correo', { exact: true }).fill(email)
  await page.locator('form input[type=password]').fill(password)
  await page.getByRole('button', { name: 'Iniciar sesión', exact: true }).click()
}
