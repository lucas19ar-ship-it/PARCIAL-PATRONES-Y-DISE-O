from abc import ABC, abstractmethod

from app.config import Configuracion
from app.patterns.plantilla_reporte import PlantillaReporte

# Plantilla base (el prototipo original)
PLANTILLA_BASE = PlantillaReporte(
    titulo="Reporte Financiero",
    encabezado=Configuracion().nombre_empresa,
    pie_pagina="Documento confidencial",
    moneda=Configuracion().moneda_base,
    formato_fecha=Configuracion().formato_fecha,
    idioma="es",
    impuesto_nombre="Impuesto",
    impuesto_tasa=0,
    secciones=["Resumen de ventas", "Inventario"],
)


class FabricaReporte(ABC):
    """Creator: define el factory method."""

    @abstractmethod
    def crear_plantilla(self) -> PlantillaReporte:
        pass


class FabricaReportePeru(FabricaReporte):
    def crear_plantilla(self):
        plantilla = PLANTILLA_BASE.clonar()
        plantilla.titulo = "Reporte Financiero - Peru"
        plantilla.moneda = "PEN"
        plantilla.formato_fecha = "%d-%m-%Y"
        plantilla.impuesto_nombre = "IGV"
        plantilla.impuesto_tasa = 18
        plantilla.secciones.append("Resumen IGV")
        return plantilla


class FabricaReporteEspana(FabricaReporte):
    def crear_plantilla(self):
        plantilla = PLANTILLA_BASE.clonar()
        plantilla.titulo = "Reporte Financiero - Espana"
        plantilla.moneda = "EUR"
        plantilla.idioma = "es-ES"
        plantilla.impuesto_nombre = "IVA"
        plantilla.impuesto_tasa = 21
        plantilla.secciones.append("Cumplimiento IVA")
        return plantilla


# Para agregar una filial nueva: crear su fábrica y registrarla aquí
FABRICAS = {
    "Peru": FabricaReportePeru,
    "Espana": FabricaReporteEspana,
}


def obtener_fabrica(pais) -> FabricaReporte:
    return FABRICAS[pais]()