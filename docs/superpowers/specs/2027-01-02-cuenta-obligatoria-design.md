# Cuenta obligatoria y dispositivos compartidos

**Por qué**: que varias personas usen la app publicada y cada una conserve sus datos en su cuenta, sin mezclarlos.
Aprobado por el responsable el 2027-01-02.

## Comportamiento
1. Sin cuenta no se entra: la primera pantalla es «Crear cuenta» / «Iniciar sesión». Tras entrar, la app sigue funcionando sin conexión.
2. Los datos guardados antes sin cuenta pasan a la cuenta con la que se entre. La pantalla lo avisa y permite borrarlos si son de otra persona.
3. Cerrar sesión sube lo pendiente y borra el dispositivo. Si algo no se pudo subir o hay fotos (solo locales), avisa antes.
4. Los datos locales pertenecen a una sola cuenta: no se puede entrar con otra sin cerrar antes la sesión. El servidor rechaza una sincronización cuyo correo no sea el de la sesión.
5. Sesión vencida (30 días): no bloquea ni borra; se avisa y se pide la contraseña de la misma cuenta.
6. Eliminar la cuenta borra también el dispositivo.
7. Registro: 30 cuentas por hora y red (antes 5), para que un grupo pueda registrarse desde el mismo wifi.

**Fuera de alcance (segunda etapa)**: recuperación de contraseña por correo, fotos en la nube.

## Alternativas
- **Cuenta opcional y más visible**: menos fricción, pero se pierde historial al cambiar de teléfono. Descartada por el responsable.
- **Otro proveedor (Supabase, Firebase)**: rehacer lo que ya funciona en Netlify + Neon.
- **Una base local por usuario en el mismo teléfono**: dejaría datos ajenos en el dispositivo al cerrar sesión.

## Piezas
`src/lib/sync.ts` (propiedad de los datos, vencimiento, cierre) · `src/components/AccountCard.tsx` (formularios) · `src/pages/Welcome.tsx` (entrada) · `src/App.tsx` (puerta) · `server/core.ts` (verificación del correo, límite) · pruebas en `tests/sync.test.ts` y `e2e/cuenta.spec.ts`.
