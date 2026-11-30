from collections import defaultdict

from app.config import Configuracion
from app.models import Filial, Inventario, Producto, Venta

MESES = ["Ene", "Feb", "Mar", "Abr", "May", "Jun",
         "Jul", "Ago", "Sep", "Oct", "Nov", "Dic"]


class ServicioResumen:
    """Calcula todos los datos que muestra el dashboard."""

    def __init__(self):
        self.config = Configuracion()

    def _a_base(self, monto, moneda):
        return monto * self.config.tipos_cambio.get(moneda, 1.0)

    def ingresos_mensuales(self):
        ventas = Venta.query.all()
        if not ventas:
            return {"anio": None, "etiquetas": [], "valores": []}

        anio = max(v.fecha.year for v in ventas)
        por_mes = defaultdict(float)
        for v in ventas:
            if v.fecha.year == anio:
                por_mes[v.fecha.month] += self._a_base(
                    v.cantidad * v.precio_unitario, v.filial.moneda
                )

        meses = range(1, max(por_mes) + 1)
        return {
            "anio": anio,
            "etiquetas": [MESES[m - 1] for m in meses],
            "valores": [round(por_mes[m], 2) for m in meses],
        }

    def estado_inventario(self):
        lineas = Inventario.query.all()
        minimo = self.config.stock_minimo
        total = sum(l.stock for l in lineas)
        bajas = [l for l in lineas if l.stock < minimo]
        stock_bajo = sum(l.stock for l in bajas)
        pct_bajo = round(stock_bajo * 100 / total, 1) if total else 0
        return {
            "total": total,
            "disponibles": total - stock_bajo,
            "stock_bajo": stock_bajo,
            "productos_bajo": len(bajas),
            "pct_bajo": pct_bajo,
            "pct_disponible": round(100 - pct_bajo, 1) if total else 0,
        }

    def rendimiento_filiales(self):
        minimo = self.config.stock_minimo
        filas = []
        for f in Filial.query.all():
            filas.append({
                "nombre": f.nombre,
                "pais": f.pais,
                "moneda": f.moneda,
                "ingresos": sum(v.cantidad * v.precio_unitario for v in f.ventas),
                "ventas": len(f.ventas),
                "unidades": sum(v.cantidad for v in f.ventas),
                "productos_bajo": sum(1 for i in f.inventarios if i.stock < minimo),
            })
        return filas

    def obtener(self):
        ventas = Venta.query.all()
        ingresos = sum(
            self._a_base(v.cantidad * v.precio_unitario, v.filial.moneda)
            for v in ventas
        )
        return {
            "moneda_base": self.config.moneda_base,
            "ingresos_totales": round(ingresos, 2),
            "total_ventas": len(ventas),
            "total_unidades": sum(v.cantidad for v in ventas),
            "total_productos": Producto.query.count(),
            "filiales": self.rendimiento_filiales(),
            "ingresos_mensuales": self.ingresos_mensuales(),
            "inventario": self.estado_inventario(),
        }