import pytest

from app import create_app
from app.extensions import db
from app.config import Configuracion


@pytest.fixture
def datos_prueba(tmp_path, monkeypatch):
    """Archivos de ventas pequeños y conocidos, solo para las pruebas."""
    (tmp_path / "ventas_peru.csv").write_text(
        "codigo,cantidad,precio,fecha\n"
        "LAP-001,3,2500.00,2026-01-15\n"
        "CEL-010,5,1200.50,2026-01-16\n"
        "RED-205,2,350.00,2026-01-18\n",
        encoding="utf-8",
    )
    (tmp_path / "ventas_espana.json").write_text(
        '[{"sku_producto": "LAP-001", "unidades": 2, "importe_unitario": 650.0, "fecha_venta": "15/01/2026"},'
        ' {"sku_producto": "ACC-300", "unidades": 10, "importe_unitario": 25.9, "fecha_venta": "17/01/2026"}]',
        encoding="utf-8",
    )
    monkeypatch.setattr(Configuracion(), "carpeta_datos", str(tmp_path))

@pytest.fixture
def aplicacion():
    """App de prueba con base de datos en memoria."""
    app = create_app({
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:",
    })
    yield app
    with app.app_context():
        db.session.remove()
        db.drop_all()


@pytest.fixture
def cliente(aplicacion):
    return aplicacion.test_client()