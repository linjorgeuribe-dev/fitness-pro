# Problemas y límites conocidos
1. **Cuentas sin recuperación de contraseña**: no hay servicio de correo; quien olvide su contraseña conserva sus datos en el dispositivo pero no puede entrar desde otro. Tampoco hay verificación de correo.
   **Sincronización**: gana la última escritura por registro; editar la misma rutina en dos dispositivos sin conexión conserva solo una versión.
   **Nutrición sin base de alimentos**: calorías y macros se escriben a mano desde la etiqueta; no hay buscador ni lector de código de barras.
   **Fotos de progreso solo locales**: se pierden si se borran los datos del navegador o se cambia de teléfono.
2. **Traducción en revisión**: nombres e instrucciones traducidos automáticamente; puede haber términos mejorables.
   **Videos 3D**: 407 de 633 ejercicios (tandas 1 a 3); el resto usa sus fotos. De esos patrones quedaron fuera 28, varios ya retirados del catálogo (máquinas sin modelar, agarres que cambian a medio movimiento, apoyo a una mano, desplazamiento; motivos en `scripts/animacion-3d/catalogo.py`, `catalogo2.py` y `catalogo3.py`). En los ejercicios a un brazo se colorean ambos lados. Al producir muchos videos seguidos, Blender agota la memoria de la tarjeta (ocurrió tras ~95 en una Intel Arc 140T): conviene correr por lotes. Tandas 1 a 3 aprobadas por un entrenador, según informó el responsable del proyecto el 2027-01-01; las 202 claves técnicas agregadas en la v0.13.1 siguen sin revisar.
3. **Demostración = 2 fotos**, no video. Algunas fotos de la fuente son de baja resolución.
4. **Fotos sin conexión**: solo quedan disponibles las que ya se vieron con conexión (el resto muestra un aviso). Texto e interfaz sí funcionan completos offline.
5. **Temporizador en segundo plano**: el aviso sonoro depende de que el navegador mantenga la pestaña activa; no hay notificaciones push. Se pide mantener la pantalla encendida (Wake Lock) donde se soporta.
6. **iOS**: vibración no disponible en Safari.
7. Cambiar el perfil no modifica rutinas existentes; hay que generar una nueva.
8. Lighthouse se midió sobre la pantalla de primera visita (onboarding), no sobre pantallas con datos.
9. Probado en Chrome (móvil emulado y escritorio). **Falta** Safari, Firefox y teléfonos reales.
10. Catálogo con pocos ejercicios de glúteo/aductores/abductores como músculo principal.
