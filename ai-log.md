# Bitácora de IA

Esta bitácora registra cómo trabajaste con el agente durante el laboratorio: qué le pediste, qué propuso, qué decidiste y cómo lo comprobaste. No se evalúa cuánto código escribió la IA, sino tu criterio: por qué aceptaste, rechazaste o ajustaste cada propuesta. Agrega una entrada por cada tarea del laboratorio y otra cada vez que deshagas un cambio del agente.

## Plantilla

Copia este bloque para cada entrada nueva:

```markdown
### Entrada N

- **Fecha:** AAAA-MM-DD
- **Paso del laboratorio:** (por ejemplo: Tarea A, Tarea B con SDD, Tarea B con ODD)
- **Prompt clave (literal):**
  > Pega aquí el prompt exacto que usaste.
- **Qué propuso el agente:** resumen en una o dos líneas. ¿Clasificó el trabajo como pequeño o sustancial? ¿Creó documentos?
- **Decisión:** aceptado / rechazado / ajustado. Por qué: ...
- **Cómo lo verifiqué:** tests (`python -m pytest`), navegador (`python servidor.py`), lectura del cambio...
```

## Ejemplo

### Entrada 1

- **Fecha:** el día del laboratorio
- **Paso del laboratorio:** Tarea A
- **Prompt clave (literal):**
  > Corrige el bug que se describe en TAREA-A.md. Primero escribe un test que lo reproduzca y comprueba que falla.
- **Qué propuso el agente:** clasificó el trabajo como pequeño, no creó ningún documento, escribió un test que falló por la razón esperada y luego cambió una línea.
- **Decisión:** aceptado. Por qué: el test reproduce exactamente los pasos del reporte y el cambio es mínimo.
- **Cómo lo verifiqué:** `python -m pytest` con todos los tests en verde, y repetí los pasos del reporte en el navegador.

## Nota de la Tarea B: cambio de requisito en un test existente

- **Fecha:** 2026-12-11
- **Paso del laboratorio:** Tarea B con ODD
- **Prompt clave (literal):**
  > Implementa la feature que describe @TAREA-B.md. Los criterios 1 a 10 y 17 son obligatorios; los de la vista web (11 a 16) son opcionales: hazlos solo si terminas los obligatorios.
- **Cambio de requisito (criterio 3):** `agregar()` ahora devuelve también `"prioridad": "media"`. Por eso `test_agregar_devuelve_la_tarea_y_la_pone_al_final` se actualizó para esperar `{"id": 2, "titulo": "Leer", "hecha": False, "prioridad": "media"}`. **Es un cambio de requisito, no un test cambiado para que pase.** Los demás tests existentes no se tocaron.
- **Qué propuso el agente:** clasificó el trabajo como sustancial y creó `odd/tasks/prioridad-tareas.md` antes de escribir código; trabajó en cinco unidades con el test primero (prioridad y `agregar`, `cambiar_prioridad`, orden y filtro, compatibilidad de `almacen.cargar()` y vista web).
- **Decisión:** aceptado. Por qué: el criterio 3 de `TAREA-B.md` cambia el contrato de `agregar`; actualizar el test es la consecuencia correcta, no un atajo para lograr el verde.
- **Cómo lo verifiqué:** `python -m pytest` → `49 passed`; vista web con un arnés temporal que inicia el servidor y un `tareas.json` antiguo: prioridad visible, selector en el formulario, cambio de prioridad por tarea, orden por prioridad, filtros y aviso rojo exacto. También la puedes comprobar a mano con `python servidor.py`.



## Entrada de la Tarea A

- **Fecha:** 2026-12-11
- **Paso del laboratorio:** Tarea A con ODD.
- **Prompt clave (literal):**
  > Corrige el bug que se describe en @TAREA-A.md y haz un commit con el cambio.
- **Qué propuso el agente:** trató el cambio como pequeño, escribió un test de regresión y corrigió la eliminación de elementos durante el recorrido de una lista. No creó documentos ODD.
- **Decisión:** aceptado, porque la solución conserva la identidad de la lista y corrige el comportamiento incorrecto.
- **Cómo lo verifiqué:** `python -m pytest` → 25 passed. Revisé el commit `c3e3876` y reproduje el bug original en el navegador.

## Observaciones de las tareas A y B

- Engram presentó errores al guardar la memoria durante ambas tareas.
- La tarea B se verificó manualmente en el navegador: creación de tareas con prioridades, cambio de prioridad, ordenamiento, filtros, eliminación de tareas hechas y persistencia de datos.
- Las ocho comprobaciones manuales fueron satisfactorias.