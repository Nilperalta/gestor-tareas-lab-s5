# Mediciones del laboratorio

Completa una fila por tarea. Mide desde tu primer prompt hasta tener todos los tests en verde y el último commit hecho.

| Tarea | Método | Minutos | Tokens | Archivos de documentación creados | Tests en verde | Commits | ¿El agente clasificó bien? |
|---|---|---|---|---|---|---|---|
| A (bug) | ODD |  |  |  |  |  |  |
| B (prioridad) | ODD / SDD (borra el que no usaste) |  |  |  |  |  |  |

Cómo llenar cada columna:

- **Método:** `ODD` o `SDD`. Si usaste el Plan B, agrega `(Plan B)`.
- **Tokens:** los que muestre OpenCode al terminar la tarea. Con un modelo gratuito el costo aparece en $0, por eso se anotan tokens y no costo. Si OpenCode no muestra tokens, escribe `no visible`.
- **Archivos de documentación creados:** los `.md` nuevos que dejó la tarea, por ejemplo `odd/tasks/prioridad-tareas.md` o `sdd/spec.md`. Si no hubo ninguno, escribe `0`. Revísalo con `git log --stat`.
- **Tests en verde:** `sí` o `no`, más la cantidad que muestra `python -m pytest`. Ejemplo: `sí, 25`.
- **Commits:** cuántos commits hizo la tarea. Revísalo con `git log --oneline`.
- **¿El agente clasificó bien?:** en la Tarea A lo correcto es "pequeño, sin documento"; en la Tarea B con ODD, "sustancial, con documento". Escribe `sí` o `no` y qué hizo. En la Tarea B con SDD escribe si respetó el flujo SDD o si creó otros documentos.

## Reflexión

Responde en dos o tres líneas cada una:

1. ¿Cuándo elegirías SDD en lugar de ODD?
2. Si la sesión se hubiera cortado a la mitad de la Tarea B, ¿qué te habría servido más para retomarla: los documentos, el historial de Git o la memoria del agente? ¿Por qué?
3. ¿En qué momento tuviste que corregir al agente y qué habría pasado si no lo hubieras hecho?
