import hashlib


class ReporteDecorator:
    """Decorator base: tiene la misma interfaz que Reporte (renderizar)."""

    def __init__(self, reporte):
        self._reporte = reporte

    def renderizar(self):
        return self._reporte.renderizar()


class MarcaAguaDecorator(ReporteDecorator):
    def __init__(self, reporte, texto="CONFIDENCIAL"):
        super().__init__(reporte)
        self.texto = texto

    def renderizar(self):
        marca = f"*** {self.texto} ***"
        return f"{marca}\n{super().renderizar()}\n{marca}"


class FirmaDigitalDecorator(ReporteDecorator):
    def __init__(self, reporte, firmante):
        super().__init__(reporte)
        self.firmante = firmante

    def renderizar(self):
        contenido = super().renderizar()
        huella = hashlib.sha256(contenido.encode("utf-8")).hexdigest()[:16]
        return f"{contenido}\nFirmado por: {self.firmante} | Huella: {huella}"