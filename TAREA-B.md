# Tarea B: prioridad de las tareas

Todo el curso implementa esta misma feature. La mitad la hace con un SDD ligero y la otra mitad con ODD; el enunciado es el mismo para ambos grupos.

## Historia de usuario

Como estudiante con muchas tareas pendientes, quiero marcar cada tarea con una prioridad (alta, media o baja) y ver primero las más importantes, para decidir rápido qué hacer ahora.

## Criterios de aceptación

Los nombres de las funciones y los mensajes de error deben ser exactamente los de esta lista.

- **Obligatorios:** criterios 1 a 10 y 17 (reglas, funciones, compatibilidad y tests).
- **Opcionales (si te queda tiempo):** criterios 11 a 16 (vista web). Hazlos solo cuando los obligatorios estén terminados y en verde.

### Reglas de la prioridad

1. Las prioridades válidas son `alta`, `media` y `baja`. Se aceptan con mayúsculas y con espacios en los extremos, y se guardan en minúsculas: `"  Alta "` se guarda como `"alta"`.
2. Cualquier otro valor lanza `ValueError("La prioridad debe ser alta, media o baja")`. Esto incluye el texto vacío.

### Funciones en `tareas.py`

3. `agregar(tareas, titulo, prioridad="media")` guarda la prioridad en la tarea nueva. Sin prioridad, la tarea queda en `media`: `agregar([], "Leer")` devuelve `{"id": 1, "titulo": "Leer", "hecha": False, "prioridad": "media"}`.
4. `agregar` con una prioridad no válida lanza el error del criterio 2 y no agrega nada a la lista. Las reglas del título no cambian.
5. `cambiar_prioridad(tareas, id_tarea, prioridad)` cambia la prioridad de la tarea y la devuelve. No cambia su id, su título ni si está hecha.
6. `cambiar_prioridad` con un id que no existe lanza `ValueError("No existe la tarea 7")` (con el id que se pidió). Con una prioridad no válida lanza el error del criterio 2 y la tarea no cambia.
7. `ordenar_por_prioridad(tareas)` devuelve una lista nueva con las tareas en este orden: primero `alta`, luego `media` y al final `baja`. Las tareas con la misma prioridad mantienen el orden que tenían. La lista recibida no cambia.
8. `filtrar_por_prioridad(tareas, prioridad)` devuelve una lista nueva solo con las tareas de esa prioridad, en el mismo orden. La prioridad pedida sigue el criterio 1, y una prioridad no válida lanza el error del criterio 2. La lista recibida no cambia.
9. En `ordenar_por_prioridad` y `filtrar_por_prioridad`, una tarea que no tiene la clave `prioridad` cuenta como `media`.

### Compatibilidad con archivos anteriores

10. `almacen.cargar()` lee sin errores un `tareas.json` creado antes de esta feature, es decir, sin la clave `prioridad`. Cada tarea sin esa clave se devuelve con `"prioridad": "media"`; las que ya la tienen la conservan.

### Vista web (`servidor.py`). Opcional (si te queda tiempo)

11. Cada tarea muestra su prioridad.
12. El formulario de tarea nueva permite elegir la prioridad; si no se elige, es `media`.
13. Cada tarea permite cambiar su prioridad.
14. La lista se muestra ordenada por prioridad, como en el criterio 7. En `tareas.json` las tareas siguen guardadas en el orden en que se agregaron.
15. Hay enlaces para filtrar: Todas, Alta, Media y Baja. El filtro usa la dirección `/?prioridad=alta` (o `media`, o `baja`). Si la dirección trae una prioridad no válida, por ejemplo `/?prioridad=urgente`, la página muestra el aviso rojo `La prioridad debe ser alta, media o baja` y todas las tareas.
16. Con un `tareas.json` antiguo, la página abre sin errores y muestra esas tareas con prioridad `media`.

### Tests

17. Cada criterio del 1 al 10 tiene al menos un test, y `python -m pytest` termina con todos los tests en verde.

El criterio 3 cambia lo que devuelve `agregar`, así que el test `test_agregar_devuelve_la_tarea_y_la_pone_al_final` debe actualizarse para incluir `"prioridad": "media"`. Es un cambio de requisito, no un test cambiado para que pase: anótalo en `ai-log.md`.

## Fuera de alcance

- Fechas límite, etiquetas o más de tres niveles de prioridad.
- Ordenar las tareas a mano o arrastrarlas.
- Recordar el filtro elegido después de agregar, completar o editar una tarea.
- Cambios en las reglas de `completar`, `eliminar`, `editar` y `limpiar_hechas`.
- Dependencias nuevas: solo la biblioteca estándar de Python y pytest.
