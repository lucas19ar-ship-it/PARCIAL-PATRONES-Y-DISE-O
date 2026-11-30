from datetime import datetime

from app.patterns.builder import ConstructorReporte, DirectorReportes
from app.patterns.fabrica_reportes import obtener_fabrica

VENTAS = [
    {"sku": "A-1", "cantidad": 2, "precio_unitario": 100.0,
     "fecha": datetime(2026, 1, 1)},
]


def test_director_calcula_igv_de_peru():
    plantilla = obtener_fabrica("Peru").crear_plantilla()
    texto = DirectorReportes(ConstructorReporte(plantilla)).reporte_ventas(VENTAS).renderizar()
    assert "Subtotal: 200.0 PEN" in texto
    assert "IGV (18%)" in texto
    assert "Monto: 36.0 PEN" in texto
    assert "Total con impuesto: 236.0 PEN" in texto


def test_director_calcula_iva_de_espana():
    plantilla = obtener_fabrica("Espana").crear_plantilla()
    texto = DirectorReportes(ConstructorReporte(plantilla)).reporte_ventas(VENTAS).renderizar()
    assert "IVA (21%)" in texto
    assert "Total con impuesto: 242.0 EUR" in texto


def test_builder_paso_a_paso():
    plantilla = obtener_fabrica("Peru").crear_plantilla()
    reporte = (
        ConstructorReporte(plantilla)
        .agregar_seccion("Ventas")
        .agregar_texto("Hola")
        .construir()
    )
    assert reporte.raiz.contar_elementos() == 1
    assert "Ventas" in reporte.renderizar()