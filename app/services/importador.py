import os

from app.config import Configuracion
from app.adapters.csv_adapter import CsvVentasAdapter
from app.adapters.json_adapter import JsonVentasAdapter
from app.extensions import db
from app.models import Filial, Producto, Venta


class ImportadorVentas:
    """Usa los Adapters para cargar las ventas de cada filial a la BD."""

    FUENTES = {
        "Peru": (CsvVentasAdapter, "ventas_peru.csv"),
        "Espana": (JsonVentasAdapter, "ventas_espana.json"),
    }

    def importar(self, pais):
        if pais not in self.FUENTES:
            raise ValueError(f"Filial no soportada: {pais}")
        filial = Filial.query.filter_by(pais=pais).first()
        if filial is None:
            raise ValueError(f"No existe la filial de {pais}")

        clase_adaptador, archivo = self.FUENTES[pais]
        ruta = os.path.join(Configuracion().carpeta_datos, archivo)

        nuevas = 0
        repetidas = 0
        sin_producto = []

        for v in clase_adaptador(ruta).obtener_ventas():
            producto = Producto.query.filter_by(sku=v["sku"]).first()
            if producto is None:
                sin_producto.append(v["sku"])
                continue

            existe = Venta.query.filter_by(
                filial_id=filial.id,
                producto_id=producto.id,
                cantidad=v["cantidad"],
                precio_unitario=v["precio_unitario"],
                fecha=v["fecha"],
            ).first()
            if existe:
                repetidas += 1
                continue

            db.session.add(Venta(  # type: ignore
                filial_id=filial.id,        # type: ignore
                producto_id=producto.id,    # type: ignore 
                cantidad=v["cantidad"],     # type: ignore 
                precio_unitario=v["precio_unitario"],  # type: ignore 
                fecha=v["fecha"],           # type: ignore 
            ))       
            nuevas += 1

        db.session.commit()
        return {"nuevas": nuevas, "repetidas": repetidas, "sin_producto": sin_producto}