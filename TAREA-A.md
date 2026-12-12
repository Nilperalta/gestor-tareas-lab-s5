# Tarea A: «Borrar hechas» deja tareas hechas en la lista

Reporte de un usuario del gestor de tareas.

## Síntoma

Cuando uso el botón **Borrar hechas**, a veces una tarea hecha (tachada en verde) se queda en la lista. Si vuelvo a pulsar el botón, desaparece. Con una sola tarea hecha nunca me ha pasado.

## Pasos para reproducir

1. Si existe `tareas.json`, bórralo para empezar con las tres tareas de ejemplo.
2. Inicia la vista web con `python servidor.py` y abre http://127.0.0.1:8000.
3. La tarea #1 ya está hecha. Pulsa **Completar** en la tarea #2.
4. Ahora el contador dice `3 tareas · 2 hechas · 1 pendiente`.
5. Pulsa **Borrar hechas**.

## Resultado esperado

- El aviso verde dice `Tareas hechas borradas: 2`.
- En la lista solo queda la tarea #3.
- El contador dice `1 tarea · 0 hechas · 1 pendiente`.

## Resultado obtenido

- El aviso verde dice `Tareas hechas borradas: 1`.
- La tarea #2 sigue en la lista, tachada.
- El contador dice `2 tareas · 1 hecha · 1 pendiente`.

## Cuándo está resuelto

- Hay un test nuevo en `test_tareas.py` que reproduce el problema: falla antes de la corrección y pasa después.
- `python -m pytest` termina con todos los tests en verde, incluidos los que ya venían.
- Al repetir los pasos de arriba en el navegador, el resultado es el esperado.
