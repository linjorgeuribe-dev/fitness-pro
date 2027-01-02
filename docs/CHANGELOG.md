# Cambios
## 0.15.0 — 2027-01-02
- **Cuenta obligatoria**: la app empieza en «Crear cuenta» / «Iniciar sesión». Después de entrar sigue funcionando sin conexión. Los datos que ya había sin cuenta pasan a la cuenta con la que se entre.
- **Corregido: datos mezclados en un teléfono compartido**. Cerrar sesión conservaba los datos y se copiaban a la cuenta de la siguiente persona. Ahora cerrar sesión sube lo pendiente y borra el dispositivo (avisa si algo no se subió o si hay fotos). El servidor también rechaza datos de una cuenta enviados con la sesión de otra.
- Sesión vencida: se puede seguir entrenando y un aviso pide volver a entrar; antes se desvinculaba la cuenta en silencio.
- Eliminar la cuenta borra también los datos del dispositivo. Se retiró «Borrar datos de este dispositivo»: lo hace «Cerrar sesión».
- Registro: hasta 30 cuentas por hora desde una misma red (antes 5).

## 0.14.0 — 2027-01-02
- **Videos 3D (tanda 4)**: 225 videos nuevos para los 226 ejercicios que faltaban. **Los 633 ejercicios del catálogo tienen video** (616 archivos). Los 226 nuevos se muestran como pendientes de revisión por un entrenador.
- En los ejercicios de cuello el texto aclara que esos músculos no se colorean en el modelo.

## 0.13.1 — 2027-01-01
- Los 407 ejercicios con video de las tandas 1 a 3 indican que **un entrenador revisó el movimiento** (aprobación comunicada por el responsable del proyecto). Los videos nuevos entran como pendientes (`src/anim/pendientes.json`) hasta su revisión.
- Producción de la **tanda 4** lista (`scripts/animacion-3d/tanda4.py`, `catalogo4.py`, `catalogo4b.py`): 225 videos para los 226 ejercicios que faltan. Los videos aún no se renderizan ni se publican.
- Ocho claves técnicas corregidas para que describan el ejercicio real (remo medio en barra, buenos días con banda, entre otras).
- **Clave técnica en los 633 ejercicios** (202 nuevas). Las 202 nuevas no han pasado por la revisión del entrenador.

## 0.13.0 — 2026-12-31
- **Videos 3D (tanda 3)**: 139 videos nuevos para 144 ejercicios: abdomen, prensa, extensiones y curl de pierna, abductores y aductores, hip thrust y puentes, pantorrilla, máquinas de pecho y hombro, predicador, antebrazo, fondos, remo invertido, pullovers y pesas rusas. En total, 391 videos para 407 de 633 ejercicios.

## 0.12.0 — 2026-12-31
- **Sin animaciones 2D**: se eliminó el maniquí esquemático. Cada ejercicio muestra su video 3D; si aún no tiene, o no carga, muestra sus fotos. La clave técnica se conserva (`src/anim/claves.json`).
- **Catálogo solo de trabajo muscular**: 633 ejercicios (antes 868). Se retiraron estiramientos, pliometría, cardio, strongman y 16 sueltos de caminar, correr, saltar o equilibrio (`scripts/catalogo-reglas.py`). Se conserva la fuerza con peso corporal y las zancadas con carga.
- Los retirados no se buscan ni se generan, pero conservan nombre y músculos para leer rutinas e historial anteriores.

## 0.11.0 — 2026-12-31
- **Videos 3D (tanda 2)**: 112 videos nuevos para 114 ejercicios: jalones, dominadas, remo y tríceps en polea, elevaciones, aperturas, cruces, encogimientos, remo al mentón, rotaciones de hombro, curl inclinado, zancadas, búlgara, subidas al cajón, sentadilla frontal, peso muerto rumano y buenos días. En total, 252 videos para 263 ejercicios.
- Producción por lotes de 8 (`scripts/animacion-3d/producir-tanda-2.bat`): Blender se reinicia y ya no agota la memoria de la tarjeta.

## 0.10.1 — 2026-12-30
- La ficha y la ayuda durante el entrenamiento ya no muestran las fotos cuando el ejercicio tiene video 3D. Los demás conservan sus fotos, y las miniaturas de las listas no cambian.

## 0.10.0 — 2026-12-30
- **Videos 3D (tanda 1)**: press de banca, sentadilla, curl, press de hombro, remo, peso muerto, lagartija y tríceps. Modelo 3D con músculos marcados, 6 s en bucle, 720×720. 140 videos para 149 ejercicios (índice en `src/anim/videos.json`).
- Donde hay video reemplaza al esquema 2D; si no carga, el esquema sigue como respaldo. Un video visto queda guardado para usarse sin conexión.
- Producción reproducible en `scripts/animacion-3d/` (Blender + cuerpo CC0 de MPFB/MakeHuman); `scripts/indice-3d.py` actualiza el índice.

## 0.9.0 — 2026-11-27
- **435 de 868 ejercicios con animación** (antes 331); en fuerza y powerlifting, 435 de 615.
- Perfil: 24 plantillas nuevas (curls de muñeca con mano articulada, crunch con piernas elevadas, navaja, encogimiento sentado, press con impulso y thruster, press de pecho en polea de pie, pull through, glute-ham, hiperextensión inversa, peso muerto a una pierna, sentadilla búlgara, sentadilla de rodillas, sentadilla con salto, prensa de pantorrilla, patada de glúteo en cuatro puntos, buenos días sentado, drag curl, curls acostado y en banco inclinado boca abajo, entre otras).
- Frente: aperturas inclinado al frente (tronco en escorzo), rotaciones interna/externa de hombro, desplante lateral, jalón alto sumo y variantes a un brazo.
- Tabla `EXACT` de asignación por nombre exacto para variantes que comparten patrón; una prueba verifica que cada nombre exista en el catálogo.

## 0.8.0 — 2026-11-27
- **Vista de frente y desde arriba** para el maniquí (`src/anim/front.tsx`): elevaciones laterales, encogimientos, aperturas con mancuernas y poleas, cruces de poleas, pec deck, aperturas posteriores, inclinaciones laterales, sentadilla plié, aductores/abductores y curl en polea alta. La leyenda indica la vista.
- 12 plantillas de perfil nuevas: pullover, crunch inverso, crunch en polea, hiperextensión, remo invertido, remo con pecho apoyado, patada de glúteo en polea, curl femoral de pie, rueda abdominal, curl concentrado, press alternado y elevación frontal sobre la cabeza.
- **331 de 868 ejercicios con animación** (antes 264).

## 0.7.0 — 2026-11-27
- **Animación esquemática en 264 de 868 ejercicios** (antes 10): 10 ajustados a mano + 254 por 39 plantillas de patrón de movimiento (`src/anim/templates.ts`: sentadilla, zancada, peso muerto, bisagra, press de banca/hombro, fondos, dominada, jalón, remos, curls, extensiones de tríceps, abdominales, pantorrilla, etc.).
- La asignación es conservadora (`templateFor`): solo fuerza/powerlifting y solo cuando el nombre identifica un patrón que el maniquí de perfil representa bien. El resto conserva sus fotos, sin animación.
- Pruebas: cada movimiento generado se valida (largos de hueso, apoyos fijos, rangos de codo/rodilla, nada bajo el piso ni fuera de cuadro).

## 0.6.0 — 2026-11-27
Animaciones esquemáticas propias (maniquí dibujado por programa, músculos resaltados y clave técnica) en 10 ejercicios de prueba. Ver `src/anim/`.

## 0.5.1 — 2026-11-25
El selector de ejercicios recuerda músculo y filtros entre aperturas; en el entrenamiento en vivo se pueden agregar varios ejercicios seguidos sin que se cierre; las versiones nuevas se aplican solas al abrir la app.

## 0.5.0 — 2026-11-24
Todas las fotos de ejercicios con tratamiento uniforme: persona a color y entorno atenuado hacia el fondo de la app.

## 0.4.0 — 2026-11-24
Crear rutina propia eligiendo ejercicios (selección múltiple), renombrar/agregar/quitar días, y borrar rutinas directamente desde la lista con confirmación.

## 0.3.0 — 2026-11-24
Nutrición y cuerpo: diario de calorías y macros con objetivos orientativos, agua, sueño, energía y recuperación; medidas corporales y % de grasa estimado; fotos de progreso privadas (solo en el dispositivo). Sexo opcional en el perfil. Corrección: toques muy seguidos al registrar series o agua ya no pueden pisarse entre sí.

## 0.2.0 — 2026-11-24
Cuentas opcionales (correo y contraseña) y sincronización entre dispositivos; eliminar cuenta; «Ya tengo cuenta» en el onboarding. Al sustituir un ejercicio, las series ya hechas se quedan con el original.

## 0.1.0 — 2026-11-23
Primera versión: onboarding, biblioteca de 868 ejercicios en español con fotos, mapa anatómico, generador de rutinas, entrenamiento en vivo, progreso, sobrecarga progresiva, herramientas, PWA offline, pruebas y documentación.
