"""Tests de tareas.py. Ejecútalos con: python -m pytest

Un test por cada regla del docstring de cada función.
"""

import json

import pytest

import almacen
from tareas import (
    agregar,
    cambiar_prioridad,
    completar,
    editar,
    eliminar,
    filtrar_por_prioridad,
    limpiar_hechas,
    ordenar_por_prioridad,
)


def tareas_de_ejemplo():
    """Devuelve una lista nueva de tres tareas para cada test."""
    return [
        {"id": 1, "titulo": "Estudiar", "hecha": False},
        {"id": 2, "titulo": "Leer", "hecha": True},
        {"id": 3, "titulo": "Practicar", "hecha": False},
    ]


# agregar


def test_agregar_devuelve_la_tarea_y_la_pone_al_final():
    # Cambio de requisito de la Tarea B (criterio 3): agregar() ahora
    # devuelve también "prioridad": "media". No es un test cambiado para
    # que pase: la tarea nueva incluye la prioridad por especificación.
    tareas = [{"id": 1, "titulo": "Estudiar", "hecha": False}]
    tarea = agregar(tareas, "Leer")
    assert tarea == {"id": 2, "titulo": "Leer", "hecha": False, "prioridad": "media"}
    assert tareas[-1] == tarea
    assert len(tareas) == 2


def test_agregar_sin_prioridad_queda_en_media():
    tarea = agregar([], "Leer")
    assert tarea == {"id": 1, "titulo": "Leer", "hecha": False, "prioridad": "media"}


@pytest.mark.parametrize(
    "valor, esperada",
    [("  Alta ", "alta"), ("MEDIA", "media"), ("baja", "baja")],
)
def test_agregar_normaliza_la_prioridad(valor, esperada):
    tarea = agregar([], "Leer", valor)
    assert tarea["prioridad"] == esperada


@pytest.mark.parametrize("valor", ["urgente", "", "   ", "Altaa"])
def test_agregar_prioridad_no_valida_da_error(valor):
    with pytest.raises(ValueError) as error:
        agregar([], "Leer", valor)
    assert str(error.value) == "La prioridad debe ser alta, media o baja"


def test_agregar_prioridad_no_valida_no_agrega_nada():
    tareas = []
    with pytest.raises(ValueError):
        agregar(tareas, "Leer", "urgente")
    assert tareas == []


def test_agregar_quita_los_espacios_de_los_extremos():
    tareas = []
    tarea = agregar(tareas, "   Estudiar para el parcial  ")
    assert tarea["titulo"] == "Estudiar para el parcial"


def test_agregar_titulo_vacio_da_error():
    tareas = []
    with pytest.raises(ValueError, match="El título no puede estar vacío"):
        agregar(tareas, "    ")
    assert tareas == []


def test_agregar_acepta_un_titulo_de_80_caracteres():
    tareas = []
    tarea = agregar(tareas, "a" * 80)
    assert tarea["titulo"] == "a" * 80


def test_agregar_titulo_de_81_caracteres_da_error():
    tareas = []
    with pytest.raises(ValueError, match="El título no puede superar 80 caracteres"):
        agregar(tareas, "a" * 81)
    assert tareas == []


def test_agregar_en_lista_vacia_usa_el_id_1():
    tareas = []
    tarea = agregar(tareas, "Estudiar")
    assert tarea["id"] == 1


def test_agregar_usa_el_id_mas_alto_mas_uno():
    # Las tareas 2, 3 y 4 se eliminaron: el id nuevo no debe repetir ninguno.
    tareas = [
        {"id": 1, "titulo": "Estudiar", "hecha": False},
        {"id": 5, "titulo": "Leer", "hecha": False},
    ]
    tarea = agregar(tareas, "Practicar")
    assert tarea["id"] == 6


def test_agregar_la_tarea_nueva_empieza_sin_hacer():
    tareas = [{"id": 1, "titulo": "Estudiar", "hecha": True}]
    tarea = agregar(tareas, "Leer")
    assert tarea["hecha"] is False


# cambiar_prioridad


def test_cambiar_prioridad_cambia_la_prioridad_y_devuelve_la_tarea():
    tareas = [{"id": 1, "titulo": "Estudiar", "hecha": True, "prioridad": "media"}]
    tarea = cambiar_prioridad(tareas, 1, "alta")
    assert tarea is tareas[0]
    assert tarea == {
        "id": 1,
        "titulo": "Estudiar",
        "hecha": True,
        "prioridad": "alta",
    }


def test_cambiar_prioridad_normaliza_mayusculas_y_espacios():
    tareas = [{"id": 1, "titulo": "Estudiar", "hecha": False, "prioridad": "alta"}]
    tarea = cambiar_prioridad(tareas, 1, "  BAJA ")
    assert tarea["prioridad"] == "baja"


def test_cambiar_prioridad_id_inexistente_da_error():
    tareas = tareas_de_ejemplo()
    with pytest.raises(ValueError) as error:
        cambiar_prioridad(tareas, 99, "alta")
    assert str(error.value) == "No existe la tarea 99"


def test_cambiar_prioridad_no_valida_no_cambia_la_tarea():
    tareas = [{"id": 1, "titulo": "Estudiar", "hecha": False, "prioridad": "media"}]
    with pytest.raises(ValueError) as error:
        cambiar_prioridad(tareas, 1, "urgente")
    assert str(error.value) == "La prioridad debe ser alta, media o baja"
    assert tareas[0]["prioridad"] == "media"


# ordenar_por_prioridad y filtrar_por_prioridad


def tareas_con_prioridad():
    """Devuelve una lista nueva con prioridades mezcladas para cada test."""
    return [
        {"id": 1, "titulo": "A", "hecha": False, "prioridad": "baja"},
        {"id": 2, "titulo": "B", "hecha": False, "prioridad": "alta"},
        {"id": 3, "titulo": "C", "hecha": True, "prioridad": "media"},
        {"id": 4, "titulo": "D", "hecha": False, "prioridad": "alta"},
    ]


def test_ordenar_por_prioridad_agrupa_alta_media_baja():
    tareas = tareas_con_prioridad()
    ordenadas = ordenar_por_prioridad(tareas)
    # Alta primero (2 y 4 conservan su orden), luego media (3) y baja (1).
    assert [tarea["id"] for tarea in ordenadas] == [2, 4, 3, 1]


def test_ordenar_por_prioridad_devuelve_una_lista_nueva_sin_cambiar_la_recibida():
    tareas = tareas_con_prioridad()
    ordenadas = ordenar_por_prioridad(tareas)
    assert ordenadas is not tareas
    assert [tarea["id"] for tarea in tareas] == [1, 2, 3, 4]


def test_ordenar_por_prioridad_sin_clave_cuenta_como_media():
    tareas = [
        {"id": 1, "titulo": "A", "hecha": False},
        {"id": 2, "titulo": "B", "hecha": False, "prioridad": "alta"},
        {"id": 3, "titulo": "C", "hecha": False, "prioridad": "baja"},
    ]
    ordenadas = ordenar_por_prioridad(tareas)
    assert [tarea["id"] for tarea in ordenadas] == [2, 1, 3]


def test_filtrar_por_prioridad_devuelve_solo_esa_prioridad_en_orden():
    tareas = tareas_con_prioridad()
    filtradas = filtrar_por_prioridad(tareas, "alta")
    assert [tarea["id"] for tarea in filtradas] == [2, 4]


def test_filtrar_por_prioridad_normaliza_la_prioridad_pedida():
    tareas = tareas_con_prioridad()
    filtradas = filtrar_por_prioridad(tareas, "  Media ")
    assert [tarea["id"] for tarea in filtradas] == [3]


def test_filtrar_por_prioridad_devuelve_una_lista_nueva_sin_cambiar_la_recibida():
    tareas = tareas_con_prioridad()
    filtradas = filtrar_por_prioridad(tareas, "baja")
    assert filtradas is not tareas
    assert [tarea["id"] for tarea in tareas] == [1, 2, 3, 4]


def test_filtrar_por_prioridad_sin_clave_cuenta_como_media():
    tareas = [
        {"id": 1, "titulo": "A", "hecha": False},
        {"id": 2, "titulo": "B", "hecha": False, "prioridad": "alta"},
    ]
    filtradas = filtrar_por_prioridad(tareas, "media")
    assert [tarea["id"] for tarea in filtradas] == [1]


@pytest.mark.parametrize("valor", ["urgente", "", "   "])
def test_filtrar_por_prioridad_no_valida_da_error(valor):
    with pytest.raises(ValueError) as error:
        filtrar_por_prioridad(tareas_con_prioridad(), valor)
    assert str(error.value) == "La prioridad debe ser alta, media o baja"


# completar


def test_completar_marca_la_tarea_como_hecha_y_la_devuelve():
    tareas = tareas_de_ejemplo()
    tarea = completar(tareas, 1)
    assert tarea == {"id": 1, "titulo": "Estudiar", "hecha": True}
    assert tareas[0]["hecha"] is True


def test_completar_id_inexistente_da_error():
    tareas = tareas_de_ejemplo()
    with pytest.raises(ValueError, match="No existe la tarea 99"):
        completar(tareas, 99)
    assert tareas == tareas_de_ejemplo()


def test_completar_dos_veces_la_tarea_sigue_hecha():
    tareas = tareas_de_ejemplo()
    completar(tareas, 1)
    tarea = completar(tareas, 1)
    assert tarea["hecha"] is True


# eliminar


def test_eliminar_quita_la_tarea_y_la_devuelve():
    tareas = tareas_de_ejemplo()
    tarea = eliminar(tareas, 2)
    assert tarea == {"id": 2, "titulo": "Leer", "hecha": True}
    assert tarea not in tareas
    assert len(tareas) == 2


def test_eliminar_id_inexistente_da_error():
    tareas = tareas_de_ejemplo()
    with pytest.raises(ValueError, match="No existe la tarea 99"):
        eliminar(tareas, 99)
    assert tareas == tareas_de_ejemplo()


def test_eliminar_no_cambia_los_ids_de_las_demas():
    tareas = tareas_de_ejemplo()
    eliminar(tareas, 2)
    assert [tarea["id"] for tarea in tareas] == [1, 3]


# editar


def test_editar_cambia_el_titulo_y_devuelve_la_tarea():
    tareas = tareas_de_ejemplo()
    tarea = editar(tareas, 1, "Estudiar para el parcial")
    assert tarea == {"id": 1, "titulo": "Estudiar para el parcial", "hecha": False}
    assert tareas[0]["titulo"] == "Estudiar para el parcial"


def test_editar_quita_los_espacios_de_los_extremos():
    tareas = tareas_de_ejemplo()
    tarea = editar(tareas, 1, "  Repasar  ")
    assert tarea["titulo"] == "Repasar"


def test_editar_titulo_vacio_da_error():
    tareas = tareas_de_ejemplo()
    with pytest.raises(ValueError, match="El título no puede estar vacío"):
        editar(tareas, 1, "   ")
    assert tareas[0]["titulo"] == "Estudiar"


def test_editar_acepta_un_titulo_de_80_caracteres():
    tareas = tareas_de_ejemplo()
    tarea = editar(tareas, 1, "a" * 80)
    assert tarea["titulo"] == "a" * 80


def test_editar_titulo_de_81_caracteres_da_error():
    tareas = tareas_de_ejemplo()
    with pytest.raises(ValueError, match="El título no puede superar 80 caracteres"):
        editar(tareas, 1, "a" * 81)
    assert tareas[0]["titulo"] == "Estudiar"


def test_editar_id_inexistente_da_error():
    tareas = tareas_de_ejemplo()
    with pytest.raises(ValueError, match="No existe la tarea 99"):
        editar(tareas, 99, "Repasar")
    assert tareas == tareas_de_ejemplo()


def test_editar_no_cambia_si_la_tarea_esta_hecha():
    tareas = tareas_de_ejemplo()
    hecha = editar(tareas, 2, "Leer el capítulo 3")
    pendiente = editar(tareas, 1, "Repasar")
    assert hecha["hecha"] is True
    assert pendiente["hecha"] is False


# limpiar_hechas


def test_limpiar_hechas_quita_las_hechas_y_las_devuelve():
    tareas = tareas_de_ejemplo()
    quitadas = limpiar_hechas(tareas)
    assert quitadas == [{"id": 2, "titulo": "Leer", "hecha": True}]
    assert [tarea["id"] for tarea in tareas] == [1, 3]


def test_limpiar_hechas_quita_todas_aunque_esten_seguidas():
    # Dos hechas consecutivas: la #1 y la #2. Debe quitar las dos.
    tareas = [
        {"id": 1, "titulo": "Estudiar", "hecha": True},
        {"id": 2, "titulo": "Leer", "hecha": True},
        {"id": 3, "titulo": "Practicar", "hecha": False},
    ]
    quitadas = limpiar_hechas(tareas)
    assert quitadas == [
        {"id": 1, "titulo": "Estudiar", "hecha": True},
        {"id": 2, "titulo": "Leer", "hecha": True},
    ]
    assert [tarea["id"] for tarea in tareas] == [3]


def test_limpiar_hechas_sin_hechas_no_cambia_nada():
    tareas = [
        {"id": 1, "titulo": "Estudiar", "hecha": False},
        {"id": 2, "titulo": "Leer", "hecha": False},
    ]
    quitadas = limpiar_hechas(tareas)
    assert quitadas == []
    assert [tarea["id"] for tarea in tareas] == [1, 2]


def test_limpiar_hechas_en_lista_vacia_devuelve_lista_vacia():
    tareas = []
    assert limpiar_hechas(tareas) == []
    assert tareas == []


# almacen.cargar


def test_cargar_archivo_antiguo_agrega_media_y_conserva_la_prioridad(tmp_path):
    ruta = tmp_path / "tareas.json"
    ruta.write_text(
        json.dumps(
            [
                {"id": 1, "titulo": "Estudiar", "hecha": False},
                {"id": 2, "titulo": "Leer", "hecha": True, "prioridad": "alta"},
            ]
        ),
        encoding="utf-8",
    )
    tareas = almacen.cargar(ruta)
    assert tareas == [
        {"id": 1, "titulo": "Estudiar", "hecha": False, "prioridad": "media"},
        {"id": 2, "titulo": "Leer", "hecha": True, "prioridad": "alta"},
    ]
