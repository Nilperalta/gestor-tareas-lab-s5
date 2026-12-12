# Mediciones del laboratorio

Completa una fila por tarea. Mide desde tu primer prompt hasta tener todos los tests en verde y el último commit hecho.

| Tarea | Método | Minutos | Tokens | Archivos de documentación creados | Tests en verde | Commits | ¿El agente clasificó bien? |
|---|---|---|---|---|---|---|---|
| A (bug) | ODD | 3 | no visible | 0 | sí, 25 | 1 | Sí, pequeño, sin documento |
| B (prioridad) | ODD | 4 | no visible | 1 | sí, 49 | 8 | Sí, sustancial, con documento |

Cómo llenar cada columna:

- **Método:** `ODD` o `SDD`. Si usaste el Plan B, agrega `(Plan B)`.
- **Tokens:** los que muestre OpenCode al terminar la tarea. Con un modelo gratuito el costo aparece en $0, por eso se anotan tokens y no costo. Si OpenCode no muestra tokens, escribe `no visible`.
- **Archivos de documentación creados:** los `.md` nuevos que dejó la tarea, por ejemplo `odd/tasks/prioridad-tareas.md` o `sdd/spec.md`. Si no hubo ninguno, escribe `0`. Revísalo con `git log --stat`.
- **Tests en verde:** `sí` o `no`, más la cantidad que muestra `python -m pytest`. Ejemplo: `sí, 25`.
- **Commits:** cuántos commits hizo la tarea. Revísalo con `git log --oneline`.
- **¿El agente clasificó bien?:** en la Tarea A lo correcto es "pequeño, sin documento"; en la Tarea B con ODD, "sustancial, con documento". Escribe `sí` o `no` y qué hizo. En la Tarea B con SDD escribe si respetó el flujo SDD o si creó otros documentos.

## Reflexión

Responde en dos o tres líneas cada una:

**1. ¿Cuándo elegirías SDD en lugar de ODD?**

Elegiría SDD cuando una funcionalidad sea compleja, tenga requisitos ambiguos o necesite que todo el equipo llegue a un acuerdo antes de implementarla. Por ejemplo, el sistema de recuperación de objetos de FindIt.

**2. Si la sesión se hubiera cortado a la mitad de la Tarea B, ¿qué te habría servido más para retomarla: los documentos, el historial de Git o la memoria del agente? ¿Por qué?**

El documento ODD, porque contiene las especificaciones, las tareas completadas, los commits y las decisiones tomadas. Lo complementaría con el historial de Git, especialmente porque Engram presentó problemas durante el laboratorio.

**3. ¿En qué momento tuviste que corregir al agente y qué habría pasado si no lo hubieras hecho?**

Durante la preparación del entorno tuve que solicitar que corrigiera las rutas de configuración de Gentle AI en modo workspace. De no hacerlo, OpenCode no habría reconocido correctamente las skills y las instrucciones locales. Durante las tareas A y B no necesité corregir directamente su implementación.

## Observaciones

- Se utilizó Gentle AI 5.1.0 con OpenCode 2.4.2, configurado en modo workspace.
- Se desactivó RDD siguiendo las instrucciones del laboratorio.
- Engram presentó errores al guardar la memoria de ambas tareas. La continuidad del trabajo se conservó mediante Git y el documento ODD.
- En la tarea B se completaron tanto los criterios obligatorios como los opcionales de la vista web.