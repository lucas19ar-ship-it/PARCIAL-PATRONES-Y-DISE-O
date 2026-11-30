import pytest

from app.services.importador import ImportadorVentas
from app.services.resumen import ServicioResumen


def test_resumen_sin_ventas(aplicacion):
    with aplicacion.app_context():
        r = ServicioResumen().obtener()
        assert r["total_ventas"] == 0
        assert r["ingresos_totales"] == 0
        assert r["ingresos_mensuales"]["valores"] == []


def test_resumen_con_ventas(aplicacion, datos_prueba):
    with aplicacion.app_context():
        ImportadorVentas().importar("Peru")
        ImportadorVentas().importar("Espana")
        r = ServicioResumen().obtener()
        assert r["total_ventas"] == 5
        # Peru: 14202.5 PEN * 0.25 + Espana: 1559.0 EUR
        assert r["ingresos_totales"] == pytest.approx(5109.625, abs=0.01)
        assert r["ingresos_mensuales"]["etiquetas"] == ["Ene"]


def test_estado_del_inventario(aplicacion):
    with aplicacion.app_context():
        inv = ServicioResumen().estado_inventario()
        assert inv["total"] == 400
        assert inv["stock_bajo"] == 30
        assert inv["disponibles"] == 370
        assert inv["productos_bajo"] == 2