"""Gestor de tareas: funciones para manejar una lista de tareas.

Cada tarea es un diccionario como este:

    {"id": 1, "titulo": "Estudiar", "hecha": False, "prioridad": "media"}

Todas las funciones reciben la lista de tareas, la modifican directamente
y devuelven la tarea afectada. La excepción es limpiar_hechas(), que
devuelve la lista de tareas que quitó.
"""

PRIORIDADES = ("alta", "media", "baja")

ORDEN_PRIORIDAD = {"alta": 0, "media": 1, "baja": 2}


def _validar_prioridad(prioridad):
    """Devuelve la prioridad limpia en minúsculas o lanza ValueError.

    Se aceptan mayúsculas y espacios en los extremos. Cualquier otro valor,
    incluido el texto vacío, lanza el mismo error. Lo usan agregar(),
    cambiar_prioridad() y filtrar_por_prioridad().
    """
    if isinstance(prioridad, str):
        prioridad = prioridad.strip().lower()
        if prioridad in PRIORIDADES:
            return prioridad
    raise ValueError("La prioridad debe ser alta, media o baja")


def _prioridad_de(tarea):
    """Devuelve la prioridad de la tarea; sin la clave cuenta como "media"."""
    return tarea.get("prioridad", "media")


def _validar_titulo(titulo):
    """Quita los espacios de los extremos y aplica las reglas del título.

    Devuelve el título limpio o lanza ValueError. Lo usan agregar() y editar().
    """
    titulo = titulo.strip()
    if titulo == "":
        raise ValueError("El título no puede estar vacío")
    if len(titulo) > 80:
        raise ValueError("El título no puede superar 80 caracteres")
    return titulo


def _buscar(tareas, id_tarea):
    """Devuelve la tarea con ese id o lanza ValueError si no existe."""
    for tarea in tareas:
        if tarea["id"] == id_tarea:
            return tarea
    raise ValueError(f"No existe la tarea {id_tarea}")


def agregar(tareas, titulo, prioridad="media"):
    """Agrega una tarea nueva al final de la lista y la devuelve.

    Reglas:
    - Se quitan los espacios del inicio y del final del título.
    - Si el título queda vacío: ValueError("El título no puede estar vacío").
    - Si el título tiene más de 80 caracteres:
      ValueError("El título no puede superar 80 caracteres").
    - La prioridad se valida como en _validar_prioridad(): se aceptan
      "alta", "media" y "baja" con mayúsculas y espacios, y se guardan en
      minúsculas. Sin prioridad, la tarea queda en "media". Una prioridad
      no válida lanza ValueError("La prioridad debe ser alta, media o baja")
      y no agrega nada.
    - El id es el id más alto de la lista + 1 (1 si la lista está vacía).
    - La tarea nueva empieza con hecha = False.
    """
    titulo = _validar_titulo(titulo)
    prioridad = _validar_prioridad(prioridad)

    id_mayor = 0
    for tarea in tareas:
        if tarea["id"] > id_mayor:
            id_mayor = tarea["id"]

    tarea_nueva = {
        "id": id_mayor + 1,
        "titulo": titulo,
        "hecha": False,
        "prioridad": prioridad,
    }
    tareas.append(tarea_nueva)
    return tarea_nueva


def cambiar_prioridad(tareas, id_tarea, prioridad):
    """Cambia la prioridad de la tarea y la devuelve.

    Reglas:
    - La prioridad se valida como en _validar_prioridad().
    - Si no existe una tarea con ese id: ValueError con el mensaje
      "No existe la tarea 7" (con el id que se pidió).
    - Con una prioridad no válida lanza ValueError y la tarea no cambia.
    - No cambia el id, el título ni si está hecha.
    """
    tarea = _buscar(tareas, id_tarea)
    tarea["prioridad"] = _validar_prioridad(prioridad)
    return tarea


def ordenar_por_prioridad(tareas):
    """Devuelve una lista nueva ordenada por prioridad.

    Reglas:
    - Primero "alta", luego "media" y al final "baja".
    - Las tareas con la misma prioridad mantienen el orden que tenían.
    - Una tarea sin la clave "prioridad" cuenta como "media".
    - La lista recibida no cambia.
    """
    return sorted(
        tareas,
        key=lambda tarea: ORDEN_PRIORIDAD.get(
            _prioridad_de(tarea), ORDEN_PRIORIDAD["media"]
        ),
    )


def filtrar_por_prioridad(tareas, prioridad):
    """Devuelve una lista nueva solo con las tareas de esa prioridad.

    Reglas:
    - La prioridad pedida se valida como en _validar_prioridad().
    - Las tareas se devuelven en el mismo orden que tenían.
    - Una tarea sin la clave "prioridad" cuenta como "media".
    - La lista recibida no cambia.
    """
    prioridad = _validar_prioridad(prioridad)
    return [tarea for tarea in tareas if _prioridad_de(tarea) == prioridad]


def completar(tareas, id_tarea):
    """Marca la tarea como hecha y la devuelve.

    Reglas:
    - Si no existe una tarea con ese id: ValueError con el mensaje
      "No existe la tarea 7" (con el id que se pidió).
    - Completar una tarea que ya está hecha no es un error: sigue hecha.
    """
    tarea = _buscar(tareas, id_tarea)
    tarea["hecha"] = True
    return tarea


def eliminar(tareas, id_tarea):
    """Quita la tarea de la lista y la devuelve.

    Reglas:
    - Si no existe una tarea con ese id: ValueError con el mensaje
      "No existe la tarea 7" (con el id que se pidió).
    - Los ids de las demás tareas no cambian.
    """
    tarea = _buscar(tareas, id_tarea)
    tareas.remove(tarea)
    return tarea


def editar(tareas, id_tarea, titulo):
    """Cambia el título de la tarea y la devuelve.

    Reglas:
    - El título nuevo sigue las mismas reglas que en agregar(): se quitan
      los espacios de los extremos y, si queda vacío o tiene más de 80
      caracteres, se lanza el mismo ValueError con el mismo mensaje.
    - Si no existe una tarea con ese id: ValueError con el mensaje
      "No existe la tarea 7" (con el id que se pidió).
    - No cambia si la tarea está hecha o no.
    """
    tarea = _buscar(tareas, id_tarea)
    tarea["titulo"] = _validar_titulo(titulo)
    return tarea


def limpiar_hechas(tareas):
    """Quita de la lista todas las tareas hechas y las devuelve.

    Reglas:
    - Devuelve una lista con las tareas quitadas, en el orden en que estaban.
    - Las tareas pendientes se quedan en la lista, en el mismo orden y con
      los mismos ids.
    - Si no hay tareas hechas, la lista no cambia y se devuelve [].
    """
    quitadas = [tarea for tarea in tareas if tarea["hecha"]]
    tareas[:] = [tarea for tarea in tareas if not tarea["hecha"]]
    return quitadas
