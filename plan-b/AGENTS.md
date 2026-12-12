# Gestor de tareas: mini-ODD

Lista de tareas en Python con una vista web local. Este archivo es un harness hecho a mano: sigue estas reglas en cada pedido.

## Comandos

- Tests: `python -m pytest`
- Vista web: `python servidor.py` (http://127.0.0.1:8000; si el puerto está ocupado, `python servidor.py 8001`)

## Los 7 pasos, en orden, en cada pedido

1. **Autorizar:** si el pedido solo pide explicar, revisar o planificar, no modifiques archivos. Si no está claro, pregunta una vez.
2. **Explorar:** lee el código y los tests relacionados antes de proponer nada.
3. **Resolver dudas:** si falta una decisión de producto, haz una sola pregunta y espera la respuesta.
4. **Clasificar:** decide si el trabajo es pequeño o sustancial (regla de abajo).
5. **Registrar antes de escribir:** si es sustancial, crea el documento de la feature antes del primer cambio de código.
6. **Implementar tarea por tarea:** test primero, código después, un commit por tarea; actualiza el documento al cerrar cada tarea.
7. **Cerrar:** informa qué se comprobó, qué falló o quedó pendiente y cuál es el siguiente paso.

## Regla de clasificación

- **Pequeño:** se entiende, el riesgo está acotado y se podría retomar solo con el pedido y `git diff`. Se hace directo y **no crea ningún documento**.
- **Sustancial:** varias unidades de trabajo o progreso que vale la pena poder retomar si se corta la sesión.
- Nunca clasifiques por cantidad de archivos o de líneas.

## Documento de trabajo sustancial

Un solo archivo `odd/tasks/<feature>.md`, con estas secciones en este orden:

- un encabezado corto: nombre de la feature y estado;
- `## Specs`: S1, S2... citando el pedido literal, más los criterios de aceptación;
- `## Tasks`: una línea por tarea con su ID (T1, T2...), la S que cubre y su commit;
- `## Log` al final: L1 es el pedido original, literal; después, decisiones y errores detectados.

Marca una tarea como hecha solo después de ver sus tests en verde.

## Test-first

Cuando hay un test ejecutable y un resultado esperado claro:

1. Escribe el test y comprueba que falla por la razón esperada (RED).
2. Implementa lo mínimo para que pase (GREEN).
3. Refactoriza solo con todo en verde.

## Commits

- Un commit por unidad de trabajo, con el test y el código juntos.
- Conventional Commits: `fix:` para bugs, `feat:` para funcionalidad, `test:` para tests, `docs:` para documentos.

## Reglas fijas

- Nunca cambies un test solo para que pase. Si un requisito cambia, dilo y anótalo en el Log.
- Solo la biblioteca estándar de Python y pytest.
- Los mensajes de error deben ser exactamente los de los docstrings y de `TAREA-B.md`.
- Si el pedido dice que se use SDD (carpeta `sdd/`), sigue el pedido y no crees el documento ODD.
