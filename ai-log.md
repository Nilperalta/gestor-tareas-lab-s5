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
