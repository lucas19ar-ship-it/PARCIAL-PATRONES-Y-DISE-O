from app.models import Filial
from app.patterns.fabrica_reportes import FABRICAS, obtener_fabrica
from app.patterns.builder import ConstructorReporte, DirectorReportes
from app.patterns.decorator import MarcaAguaDecorator, FirmaDigitalDecorator


class FachadaReportes:
    """Facade: interfaz simple que oculta todo el proceso interno."""

    def paises_disponibles(self):
        return list(FABRICAS)

    def generar_reporte_ventas(self, pais, marca_agua=True, firmar=True,
                               firmante="Gerencia Financiera"):
        if pais not in FABRICAS:
            raise ValueError(f"Filial no soportada: {pais}")
        filial = Filial.query.filter_by(pais=pais).first()
        if filial is None:
            raise ValueError(f"No existe la filial de {pais}")

        # 1. Datos unificados desde la base de datos
        ventas = [
            {
                "sku": v.producto.sku,
                "cantidad": v.cantidad,
                "precio_unitario": v.precio_unitario,
                "fecha": v.fecha,
            }
            for v in filial.ventas
        ]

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