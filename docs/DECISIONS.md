# Decisiones arquitectónicas

| # | Decisión | Motivo | Alternativa descartada |
|---|---|---|---|
| 1 | Vite + React SPA en vez de Next.js | La app es 100 % cliente y offline; SSR no aporta y complica el service worker | Next.js |
| 2 | Local-first con IndexedDB (Dexie) | Registro fiable sin señal; cero costo de servidor en v0.1 | Supabase como fuente primaria |
| 3 | Backend futuro: Netlify Functions + Neon | Son las cuentas que ya usa el propietario; evita un proveedor más | Supabase, Vercel |
| 4 | Catálogo base: free-exercise-db | Dominio público (Unlicense), 2 fotos por ejercicio, redistribuible | wger (licencias mixtas por recurso), bases comerciales |
| 5 | Generador por reglas, sin IA | Verificable, determinista, gratis, funciona offline | LLM |
| 6 | Pesos almacenados en kg | Cambiar de unidad no corrompe el historial | guardar en unidad del usuario |
| 7 | Gráficas SVG propias | ~2 kB frente a ~100 kB de una librería | Recharts |
| 8 | Se omiten 8 ejercicios de la fuente sin instrucciones o sin 2 fotos | «Publicado» exige demostración gráfica | publicarlos incompletos |
| 14 | Retirar el maniquí 2D y limitar el catálogo a trabajo muscular (petición del dueño) | Una sola imagen por ejercicio y un catálogo enfocado en gimnasio. Reemplaza las decisiones 11 y 12 | Conservar el 2D como respaldo; ocultar categorías con un filtro |
| 13 | Videos 3D pre-renderizados con Blender, producidos en la PC del dueño | Mejor calidad visual y costo cero; las fotos quedan como respaldo y para lo no producido. Se sirven desde el mismo sitio y se guardan al verlos | Comprar una librería (costo y licencia); generadores de video con IA (deforman la técnica); 3D en tiempo real (pesado en el teléfono) |
| 12 | Extender la animación con plantillas por patrón de movimiento y un clasificador conservador por nombre | Una definición probada por patrón cubre muchas variantes; lo que el perfil 2D no representa (plano frontal, rotaciones, olímpicos) se deja sin animación en vez de mostrar algo incorrecto | Definir 868 a mano; animar todo con un patrón aproximado |
| 11 | Animación por programa (maniquí 2D con cinemática inversa) en vez de video | Pesa unos kB, funciona offline, es original y verificable por pruebas (largos de hueso, apoyos, rangos articulares). Interpolar las dos fotos dio dobles imágenes en 8 de 10 | Interpolación de fotos; clips con licencia; IA de video |
| 10 | Fotos con entorno atenuado (no borrado) | El recorte total dejaba a la persona flotando en máquinas y poleas; atenuar conserva el equipo y unifica el aspecto | Recorte sobre fondo liso; ilustración generada |
| 9 | Animación = alternancia de 2 fotos reales (inicio/fin) | Es lo que la licencia y la exactitud permiten hoy | GIF/3D generados sin revisión biomecánica |
