from app.patterns.decorator import MarcaAguaDecorator, FirmaDigitalDecorator


class ReporteFalso:
    """Reporte simple solo para probar los decoradores."""

    def __init__(self, texto):
        self.texto = texto

    def renderizar(self):
        return self.texto


def test_marca_de_agua():
    texto = MarcaAguaDecorator(ReporteFalso("Hola"), "SECRETO").renderizar()
    assert texto.startswith("*** SECRETO ***")
    assert texto.endswith("*** SECRETO ***")
    assert "Hola" in texto


def test_firma_incluye_firmante_y_huella():
    texto = FirmaDigitalDecorator(ReporteFalso("Hola"), "Ana").renderizar()
    ultima = texto.split("\n")[-1]
    assert "Firmado por: Ana" in ultima
    assert len(ultima.split("Huella: ")[1]) == 16


def test_huella_cambia_si_cambia_el_contenido():
    a = FirmaDigitalDecorator(ReporteFalso("Hola"), "Ana").renderizar()
    b = FirmaDigitalDecorator(ReporteFalso("Hola!"), "Ana").renderizar()
    assert a.split("Huella: ")[1] != b.split("Huella: ")[1]


def test_decoradores_se_pueden_apilar():
    base = ReporteFalso("Hola")
    texto = FirmaDigitalDecorator(MarcaAguaDecorator(base), "Ana").renderizar()
    assert "*** CONFIDENCIAL ***" in texto
    assert "Firmado por: Ana" in texto