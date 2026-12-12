# Laboratorio S5: el harness en acción (Gentle AI, ODD y SDD)

Vas a trabajar sobre el gestor de tareas de S3 con un agente que corre dentro de un harness: Gentle AI sobre OpenCode. Primero corriges un bug pequeño con ODD; después implementas una feature mediana con ODD o con SDD, según tu grupo, y mides qué cambió.
Trabajo individual. Lo que se evalúa no es cuánto código escribe el agente, sino cómo lo diriges, cómo compruebas lo que hace y qué conclusiones sacas de las mediciones.

## Requisitos

- Python 3.10 o superior, con pytest:

  ```
  python -m pip install pytest
  ```

- Git con tu identidad configurada (`git config --global user.name` y `user.email`, como en S3).
- Node 18 o superior, con npm.
- OpenCode instalado y conectado a un modelo. Comprueba que este comando funcione:

  ```
  opencode --version
  ```

  Se recomienda OpenCode **2.4.2**: Gentle AI v5.1.0 rechaza la 2.4.1, y la 2.4.5 todavía no está probada con Gentle AI.

- Gentle AI **v5.1.0**.

### Instalar Gentle AI

El instalador se detiene hasta que `opencode --version` funcione, así que instala OpenCode primero.

**macOS (Homebrew):**

```
brew install gentleman-programming/tap/gentle-ai
```

Si Homebrew te pide confiar en la fórmula, ejecuta primero el comando que te muestra y vuelve a intentarlo.

**macOS y Linux (script):**

```
curl -fsSL https://raw.githubusercontent.com/Gentleman-Programming/gentle-ai/main/scripts/install.sh | bash
```

**Windows:** necesitas Go 1.25.10 o superior. Luego:

```
go install github.com/gentleman-programming/gentle-ai/v5/cmd/gentle-ai@v5.1.0
```

La carpeta `bin` de tu GOPATH debe estar en el PATH (puedes ver tu GOPATH con `go env GOPATH`). Si el README de Gentle AI dice `@v5.0.0`, usa igual `@v5.1.0`.

### Configurarlo para OpenCode

```
gentle-ai install --agent opencode
```

También puedes ejecutar solo `gentle-ai` y elegir las opciones en la interfaz de la terminal. Después revisa que todo esté bien:

```
gentle-ai doctor
```

`doctor` solo lee: cada comprobación aparece como pass, warn o fail, con una pista para resolverla.

Para el laboratorio, desactiva la revisión automática (RDD), que ahorra cuota en los modelos gratuitos:

```
gentle-ai review mode disable
```

Si no logras instalar Gentle AI, no te detengas: sigue con el [Plan B](#plan-b).

## Los archivos

| Archivo | Qué es |
|---|---|
| `tareas.py` | Las funciones del gestor. Tiene un bug (Tarea A) y aquí va la lógica de la Tarea B. |
| `test_tareas.py` | Los tests que vienen con el proyecto (24). Tus tests van aquí. |
| `servidor.py` | La vista web local. En la Tarea B puedes modificarlo (criterios opcionales). |
| `almacen.py` | Guarda las tareas en `tareas.json`. En la Tarea B lo modificas para leer archivos antiguos. |
| `TAREA-A.md` | El reporte del bug. |
| `TAREA-B.md` | La feature de prioridad, con sus criterios de aceptación. |
| `mediciones.md` | La tabla que llenas durante el laboratorio. |
| `ai-log.md` | Tu bitácora de IA. |
| `plan-b/AGENTS.md` | Un harness mini-ODD escrito a mano, para el Plan B. |
| `.gitignore` | Lo que Git no debe guardar: `tareas.json` y las cachés de Python y pytest. |

## Paso 0: Git, tests y la app

Convierte la carpeta en un repositorio de Git antes de abrir el agente:

```
git init
git add .
git commit -m "chore: proyecto base"
```

Ejecuta los tests:

```
python -m pytest
```

Deben pasar los 24. En una segunda terminal, abre la vista web:

```
python servidor.py
```

Se abre http://127.0.0.1:8000 con tres tareas de ejemplo. Deja el servidor encendido: los cambios en `tareas.py` se ven al recargar la página (F5). Si cambias `servidor.py` o `almacen.py`, detén el servidor con Ctrl+C y vuelve a iniciarlo.

Abre OpenCode en la carpeta del proyecto:

```
opencode
```

## Tarea A: un bug pequeño con ODD (todo el curso)

Lee `TAREA-A.md` y reproduce el bug en el navegador. Después pide al agente, literal:

> Corrige el bug que se describe en @TAREA-A.md y haz un commit con el cambio.

Observa qué hace el agente. Con ODD, lo esperado es:

- [ ] clasifica el trabajo como **pequeño**;
- [ ] escribe primero un test que reproduce el bug y comprueba que falla (RED);
- [ ] corrige el código y el test pasa, junto con los 24 que ya venían (GREEN);
- [ ] hace un solo commit `fix:`;
- [ ] **no crea ningún documento** de feature (nada en `odd/`).

Compruébalo tú: `python -m pytest`, repite los pasos de `TAREA-A.md` en el navegador y revisa `git log --stat`. Si el agente no hizo el commit, hazlo tú con un mensaje `fix:`.

Anota en `ai-log.md` si el agente creó algún documento. Si lo hizo, es un error de clasificación: regístralo como tal. Llena la fila A de `mediciones.md`.

## Tarea B: una feature mediana, con ODD o con SDD

Lee `TAREA-B.md`. Los criterios 1 a 10 y 17 son obligatorios; los de la vista web (11 a 16) son opcionales.

Tu grupo depende del **último dígito de tu DNI**:

- **Par** (0, 2, 4, 6, 8): grupo **ODD**.
- **Impar** (1, 3, 5, 7, 9): grupo **SDD**.

### Grupo ODD

Pide al agente, literal:

> Implementa la feature que describe @TAREA-B.md. Los criterios 1 a 10 y 17 son obligatorios; los de la vista web (11 a 16) son opcionales: hazlos solo si terminas los obligatorios.

Lo esperado:

- [ ] clasifica el trabajo como **sustancial** y, antes de escribir código, crea `odd/tasks/<feature>.md` con las secciones `Specs`, `Tasks` y `Log`;
- [ ] trabaja tarea por tarea, con el test primero en cada una;
- [ ] hace un commit por unidad de trabajo y marca cada tarea en el documento.

Revisa el documento: ¿el `Log` empieza con tu pedido literal? ¿Cada tarea apunta a una spec?

### Grupo SDD (ligero, estilo OpenSpec)

Aquí haces SDD a mano con el agente, sin ninguna herramienta de SDD. Primero se especifica; solo después se implementa.

1. Cambia al agente **Plan** (Shift+Tab) y pide, literal:

   > Lee @TAREA-B.md. Sin escribir código, propón tres documentos en estilo OpenSpec: sdd/proposal.md (por qué, qué cambia e impacto), sdd/spec.md (un requisito por cada criterio obligatorio, cada uno con escenarios WHEN/THEN) y sdd/tasks.md (tareas numeradas y pequeñas, cada una con su test primero). No uses el flujo ODD ni crees archivos en odd/.

2. Revisa los tres documentos: ¿cada criterio obligatorio tiene su requisito y al menos un escenario? ¿Los mensajes de error son los exactos? Corrígelos con otro prompt si hace falta. Si el agente Plan no puede crear archivos, cambia a **Build** (Shift+Tab) y pídele que los guarde tal como quedaron.
3. Guárdalos en un commit:

   ```
   git add sdd
   git commit -m "docs: propuesta, spec y tareas de prioridad"
   ```

4. Con el agente **Build**, implementa una tarea a la vez. Para cada una, literal (cambia el número):

   > Implementa la tarea 1 de @sdd/tasks.md. Escribe primero sus tests y comprueba que fallan; luego implementa lo mínimo para que pasen y haz un commit.

### Para los dos grupos

- El criterio 3 cambia lo que devuelve `agregar`, así que un test existente debe actualizarse. Anota en `ai-log.md` que es un cambio de requisito, no un test cambiado para que pase.
- Al terminar, `python -m pytest` debe estar todo en verde.
- Llena la fila B de `mediciones.md`.

## Medir

Completa `mediciones.md`: la tabla (minutos, tokens, documentos creados, tests, commits y si el agente clasificó bien) y las tres preguntas de reflexión. Guárdalo en un commit:

```
git add mediciones.md ai-log.md
git commit -m "docs: mediciones del laboratorio"
```

## Paso final: el documento ODD de tu proyecto final

En el repositorio de tu grupo, crea `odd/tasks/<proyecto>.md` con las specs y las tareas de tu proyecto final. Puedes partir de esta plantilla:

```markdown
# <Nombre del proyecto>

Feature: <nombre-corto> · Estado: en curso

## Specs

- **S1** Pedido: "<lo que tiene que hacer el proyecto, en una o dos frases>"
- **S2** <requisito>
- **S3** <requisito>

Criterios de aceptación:

- [ ] <criterio que se pueda comprobar con un test o en la app>
- [ ] <criterio>

## Tasks

- [ ] T1 · S1 · <qué se hace> · commit: pendiente
- [ ] T2 · S2 · <qué se hace> · commit: pendiente

## Log

- **L1** Pedido original, literal: "<el pedido tal como lo escribieron>"
```

## Plan B

Úsalo si Gentle AI no se pudo instalar o si el modelo gratuito no sigue al orquestador. Copia `plan-b/AGENTS.md` a la raíz del proyecto:

```
cp plan-b/AGENTS.md AGENTS.md
```

En Windows (PowerShell) también funciona `Copy-Item plan-b\AGENTS.md AGENTS.md`. Haz un commit y sigue con las mismas tareas: OpenCode lee `AGENTS.md` al empezar. Ese archivo es tu propio harness: los 7 pasos de ODD, la regla de clasificación, test-first y un commit por unidad.

Los dos grupos siguen con su método: el grupo ODD aplica el mini-ODD y el grupo SDD sigue los pasos de SDD de arriba (su prompt ya pide no usar ODD). En `mediciones.md` escribe `(Plan B)` junto al método.

## Problemas frecuentes

| Problema | Solución |
|---|---|
| Windows dice que `gentle-ai` no se reconoce | La carpeta `bin` de tu GOPATH no está en el PATH. Revisa la ruta con `go env GOPATH`, agrega su carpeta `bin` al PATH y abre una terminal nueva. |
| OpenCode muestra "1 plugin failed" | Es un problema conocido de Engram con OpenCode 2.x (issue #4795). Las herramientas de memoria por MCP siguen funcionando: continúa. |
| Gentle AI rechaza tu OpenCode | Gentle AI v5.1.0 rechaza OpenCode 2.4.1. Usa la 2.4.2. |
| El modelo gratuito deja de responder o no sigue el flujo | Espera un momento y repite el prompt, o cambia a otro modelo gratuito. Si sigue fallando, pasa al Plan B. |
| `gentle-ai doctor` muestra fail | Lee la pista que aparece junto a esa comprobación y avisa al docente. |
| El puerto 8000 está ocupado | `python servidor.py 8001` y abre http://127.0.0.1:8001 |
| `No module named pytest` | `python -m pip install pytest` |

## Entregable

- `mediciones.md` completo y guardado en un commit de tu repositorio del laboratorio.
- `odd/tasks/<proyecto>.md` con las specs y las tareas de tu proyecto final, en el repositorio de tu grupo.
