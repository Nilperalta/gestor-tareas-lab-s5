"""Guarda y carga la lista de tareas en tareas.json."""

import json
from pathlib import Path

RUTA = Path(__file__).resolve().parent / "tareas.json"


def cargar(ruta=RUTA):
    """Devuelve la lista de tareas guardada (lista vacía si no hay archivo).

    Las tareas de un archivo creado antes de la feature de prioridad no
    tienen la clave "prioridad": se devuelven con "prioridad": "media".
    Las tareas que ya la tienen la conservan.
    """
    ruta = Path(ruta)
    if not ruta.exists():
        return []
    tareas = json.loads(ruta.read_text(encoding="utf-8"))
    for tarea in tareas:
        tarea.setdefault("prioridad", "media")
    return tareas


def guardar(tareas, ruta=RUTA):
    """Guarda la lista de tareas en formato JSON."""
    texto = json.dumps(tareas, ensure_ascii=False, indent=2)
    Path(ruta).write_text(texto + "\n", encoding="utf-8")
