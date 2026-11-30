from app.config import Configuracion


def test_solo_existe_una_instancia():
    assert Configuracion() is Configuracion()


def test_valores_por_defecto():
    config = Configuracion()
    assert config.nombre_empresa == "FinanCorp S.A."
    assert config.moneda_base == "EUR"