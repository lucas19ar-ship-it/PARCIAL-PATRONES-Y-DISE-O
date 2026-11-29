import json
from datetime import datetime

from app.adapters.base import AdaptadorVentas


class JsonVentasAdapter(AdaptadorVentas):
    def __init__(self, ruta):
        self.ruta = ruta

    def obtener_ventas(self):
        with open(self.ruta, encoding="utf-8") as archivo:
            datos = json.load(archivo)

        ventas = []
        for item in datos:
            ventas.append({
                "sku": item["sku_producto"],
                "cantidad": int(item["unidades"]),
                "precio_unitario": float(item["importe_unitario"]),
                "fecha": datetime.strptime(item["fecha_venta"], "%d/%m/%Y"),
            })
        return ventas