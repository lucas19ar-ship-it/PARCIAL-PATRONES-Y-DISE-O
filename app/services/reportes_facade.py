import os

from app.config import Configuracion
from app.adapters.csv_adapter import CsvVentasAdapter
from app.adapters.json_adapter import JsonVentasAdapter
from app.patterns.fabrica_reportes import obtener_fabrica
from app.patterns.builder import ConstructorReporte, DirectorReportes
from app.patterns.decorator import MarcaAguaDecorator, FirmaDigitalDecorator


class FachadaReportes:
    """Facade: interfaz simple que oculta todo el proceso interno."""

    # Cada filial: qué adaptador usa y qué archivo de ventas tiene
    FUENTES = {
        "Peru": (CsvVentasAdapter, "ventas_peru.csv"),
        "Espana": (JsonVentasAdapter, "ventas_espana.json"),
    }

    def paises_disponibles(self):
        return list(self.FUENTES)

    def generar_reporte_ventas(self, pais, marca_agua=True, firmar=True,
                               firmante="Gerencia Financiera"):
        if pais not in self.FUENTES:
            raise ValueError(f"Filial no soportada: {pais}")

        # 1. Adapter: leer ventas de la filial
        clase_adaptador, archivo = self.FUENTES[pais]
        ruta = os.path.join(Configuracion().carpeta_datos, archivo)
        ventas = clase_adaptador(ruta).obtener_ventas()

        # 2. Factory + Prototype: plantilla del país
        plantilla = obtener_fabrica(pais).crear_plantilla()

        # 3. Builder + Composite: armar el reporte
        reporte = DirectorReportes(ConstructorReporte(plantilla)).reporte_ventas(ventas)

        # 4. Decorator: extras opcionales
        if marca_agua:
            reporte = MarcaAguaDecorator(reporte)
        if firmar:
            reporte = FirmaDigitalDecorator(reporte, firmante)

        return reporte.renderizar()