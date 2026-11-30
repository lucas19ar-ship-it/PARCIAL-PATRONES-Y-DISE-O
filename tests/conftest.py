import pytest

from app import create_app
from app.extensions import db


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