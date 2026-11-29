import csv
from datetime import datetime

from app.adapters.base import AdaptadorVentas


class CsvVentasAdapter(AdaptadorVentas):
    def __init__(self, ruta):
        self.ruta = ruta

    def obtener_ventas(self):
        ventas = []
        with open(self.ruta, newline="", encoding="utf-8") as archivo:
            for fila in csv.DictReader(archivo):
                ventas.append({
                    "sku": fila["codigo"],
                    "cantidad": int(fila["cantidad"]),
                    "precio_unitario": float(fila["precio"]),
                    "fecha": datetime.strptime(fila["fecha"], "%Y-%m-%d"),
                })
        return ventas