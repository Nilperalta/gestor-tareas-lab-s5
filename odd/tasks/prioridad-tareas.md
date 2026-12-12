# Prioridad de las tareas

Objetivo: agregar prioridad alta, media o baja a cada tarea, ordenar y filtrar por prioridad, y mantener compatibilidad con `tareas.json` antiguos.
Branch: `feat/prioridad-tareas`.
Entrega: `single-pr` (un commit por unidad de trabajo).
Runner: `python -m pytest`.

## Specs

- **S1** Las prioridades válidas son `alta`, `media` y `baja`. Se aceptan con mayúsculas y con espacios en los extremos, y se guardan en minúsculas: `"  Alta "` se guarda como `"alta"`.
- **S2** Cualquier otro valor lanza `ValueError("La prioridad debe ser alta, media o baja")`. Esto incluye el texto vacío.
- **S3** `agregar(tareas, titulo, prioridad="media")` guarda la prioridad en la tarea nueva. Sin prioridad, la tarea queda en `media`: `agregar([], "Leer")` devuelve `{"id": 1, "titulo": "Leer", "hecha": False, "prioridad": "media"}`.
- **S4** `agregar` con una prioridad no válida lanza el error de S2 y no agrega nada a la lista. Las reglas del título no cambian.
- **S5** `cambiar_prioridad(tareas, id_tarea, prioridad)` cambia la prioridad de la tarea y la devuelve. No cambia su id, su título ni si está hecha.
- **S6** `cambiar_prioridad` con un id que no existe lanza `ValueError("No existe la tarea 7")` (con el id que se pidió). Con una prioridad no válida lanza el error de S2 y la tarea no cambia.
- **S7** `ordenar_por_prioridad(tareas)` devuelve una lista nueva con las tareas en este orden: primero `alta`, luego `media` y al final `baja`. Las tareas con la misma prioridad mantienen el orden que tenían. La lista recibida no cambia.
- **S8** `filtrar_por_prioridad(tareas, prioridad)` devuelve una lista nueva solo con las tareas de esa prioridad, en el mismo orden. La prioridad pedida sigue S1, y una prioridad no válida lanza el error de S2. La lista recibida no cambia.
- **S9** En `ordenar_por_prioridad` y `filtrar_por_prioridad`, una tarea que no tiene la clave `prioridad` cuenta como `media`.
- **S10** `almacen.cargar()` lee sin errores un `tareas.json` creado antes de esta feature, es decir, sin la clave `prioridad`. Cada tarea sin esa clave se devuelve con `"prioridad": "media"`; las que ya la tienen la conservan.
- **S11** (opcional) Cada tarea muestra su prioridad.
- **S12** (opcional) El formulario de tarea nueva permite elegir la prioridad; si no se elige, es `media`.
- **S13** (opcional) Cada tarea permite cambiar su prioridad.
- **S14** (opcional) La lista se muestra ordenada por prioridad, como en S7. En `tareas.json` las tareas siguen guardadas en el orden en que se agregaron.
- **S15** (opcional) Hay enlaces para filtrar: Todas, Alta, Media y Baja. El filtro usa la dirección `/?prioridad=alta` (o `media`, o `baja`). Si la dirección trae una prioridad no válida, por ejemplo `/?prioridad=urgente`, la página muestra el aviso rojo `La prioridad debe ser alta, media o baja` y todas las tareas.
- **S16** (opcional) Con un `tareas.json` antiguo, la página abre sin errores y muestra esas tareas con prioridad `media`.
- **S17** Cada criterio de S1 a S10 tiene al menos un test, y `python -m pytest` termina con todos los tests en verde. El test `test_agregar_devuelve_la_tarea_y_la_pone_al_final` se actualiza para incluir `"prioridad": "media"`: es un cambio de requisito, no un test cambiado para que pase, y queda anotado en `ai-log.md`.

## Tasks

- [x] T1 → S1, S2, S3, S4 → normalizar y validar la prioridad; `agregar` con prioridad (test primero) → commit: 367d718
- [x] T2 → S5, S6 → `cambiar_prioridad` (test primero) → commit: b4626ac
- [x] T3 → S7, S8, S9 → `ordenar_por_prioridad` y `filtrar_por_prioridad` (test primero) → commit: f4e8346
- [x] T4 → S10 → compatibilidad de `almacen.cargar()` con archivos antiguos (test primero) → commit: 700d81e
- [x] T5 → S11, S12, S13, S14, S15, S16 (opcional) → vista web con prioridad, orden, filtros y aviso → commit: 59e75c8
- [x] T6 → S17 → suite completa en verde y nota del cambio de requisito en `ai-log.md` → commit: cierre de la feature

## Log

- **L1** Pedido original, literal: "Implementa la feature que describe @TAREA-B.md. Los criterios 1 a 10 y 17 son obligatorios; los de la vista web (11 a 16) son opcionales: hazlos solo si terminas los obligatorios."
- **L2** Clasificación: sustancial (una feature con varias unidades y compatibilidad de datos); documento creado antes del primer cambio de código. Ruta: inline, un commit por unidad. Riesgo: ninguno de los ítems altos (el formato guardado solo agrega una clave y la lectura antigua se conserva).
- **L3** T1 (commit 367d718): RED con `TypeError: agregar() takes 2 positional arguments but 3 were given` y `KeyError: 'prioridad'`; GREEN con 34 tests. Se agregó `_validar_prioridad()` y `_prioridad_de()`, y `agregar()` con `prioridad="media"`.
- **L4** T2 (commit b4626ac): RED por `ImportError: cannot import name 'cambiar_prioridad'`; GREEN con 38 tests. Valida la prioridad antes de asignarla, así una prioridad inválida no cambia la tarea.
- **L5** T3 (commit f4e8346): RED por `ImportError: cannot import name 'filtrar_por_prioridad'`; GREEN con 48 tests. `sorted()` es estable para conservar el orden dentro de cada prioridad y ninguna función modifica la lista recibida.
- **L6** T4 (commit 700d81e): RED porque `cargar()` devolvía la tarea antigua sin `prioridad`; GREEN con 49 tests. `cargar()` completa con `"media"` solo las tareas que no tienen la clave.
- **L7** T5 (commit 59e75c8): vista web verificada con un arnés temporal fuera del repositorio y un `tareas.json` antiguo: 19 comprobaciones en verde (badge de prioridad, selector del formulario, cambio por tarea, orden de visualización con orden de inserción intacto en el JSON, filtros y aviso rojo exacto). El arnés restauró `tareas.json` al terminar.
- **L8** T6: `python -m pytest` → `49 passed`; no queda ningún criterio obligatorio ni opcional pendiente. Nota del cambio de requisito agregada a `ai-log.md`.
