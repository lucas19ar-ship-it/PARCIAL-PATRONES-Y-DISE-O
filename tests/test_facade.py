import pytest

from app.services.importador import ImportadorVentas
from app.services.reportes_facade import FachadaReportes


def test_filial_no_soportada(aplicacion):
    with aplicacion.app_context():
        with pytest.raises(ValueError):
            FachadaReportes().generar_reporte_ventas("Chile")


def test_reporte_sin_ventas_importadas(aplicacion):
    with aplicacion.app_context():
        texto = FachadaReportes().generar_reporte_ventas("Peru")
        assert "0 filas" in texto


def test_importar_peru_y_generar_reporte(aplicacion, datos_prueba):
    with aplicacion.app_context():
        resultado = ImportadorVentas().importar("Peru")
        assert resultado["nuevas"] == 3
        assert resultado["sin_producto"] == []
        texto = FachadaReportes().generar_reporte_ventas("Peru")
        assert "Total con impuesto: 16758.95 PEN" in texto


def test_importar_espana_y_generar_reporte(aplicacion, datos_prueba):
    with aplicacion.app_context():
        resultado = ImportadorVentas().importar("Espana")
        assert resultado["nuevas"] == 2
        texto = FachadaReportes().generar_reporte_ventas("Espana")
        assert "Total con impuesto: 1886.39 EUR" in texto


def test_importar_dos_veces_no_duplica(aplicacion, datos_prueba):
    with aplicacion.app_context():
        ImportadorVentas().importar("Peru")
        segunda = ImportadorVentas().importar("Peru")
        assert segunda["nuevas"] == 0
        assert segunda["repetidas"] == 3


def test_decoradores_opcionales(aplicacion):
    with aplicacion.app_context():
        fachada = FachadaReportes()
        con_todo = fachada.generar_reporte_ventas("Peru")
        sin_extras = fachada.generar_reporte_ventas("Peru", marca_agua=False, firmar=False)
        assert "Firmado por: Gerencia Financiera" in con_todo
        assert "CONFIDENCIAL" not in sin_extras
        assert "Firmado por" not in sin_extras

