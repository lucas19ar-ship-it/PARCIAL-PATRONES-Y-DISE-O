from flask import Flask
from werkzeug.security import generate_password_hash

from app.config import Configuracion
from app.extensions import db
from app.models import Filial, Inventario, Producto, Usuario
from app.routes.auth import auth_bp
from app.routes.main import main_bp
from app.routes.catalogo import catalogo_bp


def create_app(config_extra=None):
    config = Configuracion()

    app = Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"] = config.database_uri
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["SECRET_KEY"] = config.secret_key
    if config_extra:
        app.config.update(config_extra)

    db.init_app(app)

    with app.app_context():
        db.create_all()
        if Filial.query.count() == 0:
            db.session.add_all([
                Filial(nombre="FinanCorp Peru", pais="Peru", moneda="PEN"),  # type: ignore
                Filial(nombre="FinanCorp Espana", pais="Espana", moneda="EUR"),  # type: ignore
            ])
            db.session.commit()
        if Producto.query.count() == 0:
            # TEMPORAL: productos iniciales (precios en moneda base)
            db.session.add_all([
                Producto(sku="LAP-001", nombre="Laptop Pro 15", categoria="Laptops",  # type: ignore
                         costo_importacion=480.0, precio_venta=650.0),  # type: ignore
                Producto(sku="CEL-010", nombre="Smartphone X10", categoria="Smartphones",  # type: ignore
                         costo_importacion=190.0, precio_venta=280.0),  # type: ignore
                Producto(sku="RED-205", nombre="Router WiFi 6", categoria="Equipos de redes",  # type: ignore
                         costo_importacion=55.0, precio_venta=85.0),    # type: ignore
                Producto(sku="ACC-300", nombre="Auricular Bluetooth", categoria="Accesorios",  # type: ignore
                         costo_importacion=12.0, precio_venta=25.9),    # type: ignore
            ])
            db.session.commit()
        if Inventario.query.count() == 0:
            # TEMPORAL: stock inicial (Peru, Espana)
            stocks = {
                "LAP-001": (45, 12),
                "CEL-010": (80, 25),
                "RED-205": (30, 40),
                "ACC-300": (150, 18),
            }
            filiales = {f.pais: f for f in Filial.query.all()}
            for sku, (peru, espana) in stocks.items():
                producto = Producto.query.filter_by(sku=sku).first()
                if producto is None:
                    continue
                for pais, cantidad in (("Peru", peru), ("Espana", espana)):
                    db.session.add(Inventario(  # type: ignore
                        filial_id=filiales[pais].id,   # type: ignore
                        producto_id=producto.id,       # type: ignore
                        stock=cantidad,                # type: ignore
                    ))
            db.session.commit()
        if Usuario.query.count() == 0:
            # TEMPORAL: usuario de prueba
            db.session.add(Usuario(  # type: ignore
                username="admin",              # type: ignore
                password_hash=generate_password_hash("admin123"),  # type: ignore
                rol="admin",                   # type: ignore
            ))
            db.session.commit()

    app.register_blueprint(auth_bp)
    app.register_blueprint(main_bp)
    app.register_blueprint(catalogo_bp)

    return app