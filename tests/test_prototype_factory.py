import pytest

from app.patterns.fabrica_reportes import PLANTILLA_BASE, obtener_fabrica


def test_clon_no_modifica_el_original():
    clon = PLANTILLA_BASE.clonar()
    clon.secciones.append("Extra")
    assert clon is not PLANTILLA_BASE
    assert "Extra" not in PLANTILLA_BASE.secciones


def test_fabrica_peru():
    p = obtener_fabrica("Peru").crear_plantilla()
    assert (p.moneda, p.impuesto_nombre, p.impuesto_tasa) == ("PEN", "IGV", 18)


def test_fabrica_espana():
    p = obtener_fabrica("Espana").crear_plantilla()
    assert (p.moneda, p.impuesto_nombre, p.impuesto_tasa) == ("EUR", "IVA", 21)


def test_fabricas_no_alteran_la_base():
    obtener_fabrica("Peru").crear_plantilla()
    assert PLANTILLA_BASE.secciones == ["Resumen de ventas", "Inventario"]


def test_filial_desconocida():
    with pytest.raises(KeyError):
        obtener_fabrica("Chile")