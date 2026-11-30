from flask import Flask
from werkzeug.security import generate_password_hash

from app.config import Configuracion
from app.extensions import db
from app.models import Filial, Usuario
from app.routes.auth import auth_bp
from app.routes.main import main_bp


def create_app():
    config = Configuracion()

    app = Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"] = config.database_uri
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["SECRET_KEY"] = config.secret_key

    db.init_app(app)

    with app.app_context():
        db.create_all()
        if Filial.query.count() == 0:
            db.session.add_all([
                Filial(nombre="FinanCorp Peru", pais="Peru", moneda="PEN"),  # type: ignore
                Filial(nombre="FinanCorp Espana", pais="Espana", moneda="EUR"),  # type: ignore
            ])
            db.session.commit()
        if Usuario.query.count() == 0:
            # TEMPORAL: usuario de prueba
            db.session.add(Usuario(  # type: ignore
                username="admin",
                password_hash=generate_password_hash("admin123"),
                rol="admin",
            ))
            db.session.commit()

    app.register_blueprint(auth_bp)
    app.register_blueprint(main_bp)

    return app