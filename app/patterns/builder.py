from datetime import datetime

from app.patterns.composite import Seccion, Tabla, Grafico, Texto


class Reporte:
    """Producto final que construye el Builder."""

    def __init__(self, plantilla):
        self.plantilla = plantilla
        self.raiz = Seccion(plantilla.titulo)

    def renderizar(self):
        fecha = datetime.now().strftime(self.plantilla.formato_fecha)
        return "\n".join([
            self.plantilla.encabezado,
            self.raiz.renderizar(),
            "-" * 40,
            f"{self.plantilla.pie_pagina} | Generado: {fecha}",
        ])


class ConstructorReporte:
    """Builder: arma el reporte paso a paso."""

    def __init__(self, plantilla):
        self.plantilla = plantilla
        self._reporte = Reporte(plantilla)
        self._ultima_seccion = None
        self._actual = self._reporte.raiz

    def agregar_seccion(self, titulo):
        seccion = Seccion(titulo)
        self._reporte.raiz.agregar(seccion)
        self._ultima_seccion = seccion
        self._actual = seccion
        return self

    def agregar_subseccion(self, titulo):
        if self._ultima_seccion is None:
            raise ValueError("Primero agrega una sección")
        
        subseccion = Seccion(titulo)
        self._ultima_seccion.agregar(subseccion)
        self._actual = subseccion
        return self

    def agregar_tabla(self, titulo, columnas, filas):
        self._actual.agregar(Tabla(titulo, columnas, filas))
        return self

    def agregar_grafico(self, titulo, tipo):
        self._actual.agregar(Grafico(titulo, tipo))
        return self

    def agregar_texto(self, contenido):
        self._actual.agregar(Texto(contenido))
        return self

    def construir(self):
        return self._reporte


class DirectorReportes:
    """Director: conoce la receta de cada tipo de reporte."""

    def __init__(self, constructor):
        self.constructor = constructor

    def reporte_ventas(self, ventas):
        p = self.constructor.plantilla
        filas = [
            [v["sku"], v["cantidad"], v["precio_unitario"],
             round(v["cantidad"] * v["precio_unitario"], 2)]
            for v in ventas
        ]
        subtotal = round(sum(f[3] for f in filas), 2)
        impuesto = round(subtotal * p.impuesto_tasa / 100, 2)

        return (
            self.constructor
            .agregar_seccion("Resumen de ventas")
            .agregar_tabla("Detalle de ventas",
                           ["SKU", "Cantidad", "Precio", "Total"], filas)
            .agregar_texto(f"Subtotal: {subtotal} {p.moneda}")
            .agregar_subseccion(f"{p.impuesto_nombre} ({p.impuesto_tasa}%)")
            .agregar_texto(f"Monto: {impuesto} {p.moneda}")
            .agregar_texto(f"Total con impuesto: {round(subtotal + impuesto, 2)} {p.moneda}")
            .agregar_seccion("Inventario")
            .agregar_texto("Stock actualizado al cierre de mes")
            .construir()
        )