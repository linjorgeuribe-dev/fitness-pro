# Catálogo de ejercicios

- **Fuente**: free-exercise-db (github.com/yuhonas/free-exercise-db), dominio público.
- **Publicados**: 633 de 876 (8 omitidos por no tener instrucciones o dos fotos; 235 retirados por `scripts/catalogo-reglas.py`, que corre al final de `build-data.py`).
- **Proceso**: `scripts/build-data.py` normaliza equipo y nivel, une la traducción y genera `public/data/exercises.json` (índice) e `instructions.json`.
- **Campos**: `id`, `n` (español), `e` (inglés), `eq` equipo, `lv` nivel 1–3, `f` fuerza, `m` mecánica, `c` categoría, `p` músculos principales, `s` secundarios, `g` n.º de fotos, `tr` traducido.
- **Traducción**: automática (12 lotes, verificación de mismo n.º de pasos por ejercicio). Estado editorial: **En revisión** — falta lectura humana de un entrenador.
- **Distribución**: fuerza 562, powerlifting 38, halterofilia 33. Sin cardio, estiramientos, pliometría ni strongman, por decisión del dueño.
- **Huecos conocidos**: pocos ejercicios con glúteo, aductores y abductores como principal; sin TRX como categoría.
- **Agregar ejercicios hoy**: editar la fuente JSON + traducción y regenerar. Panel administrativo pendiente (fase 3).
