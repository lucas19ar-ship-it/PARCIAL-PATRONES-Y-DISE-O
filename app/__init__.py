import os

from flask import Flask

from app.config import Configuracion
from app.extensions import db
from app.models import Filial
from app.adapters.csv_adapter import CsvVentasAdapter
from app.adapters.json_adapter import JsonVentasAdapter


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

    @app.route("/")
    def home():
        return "SERF funcionando"

    # TEMPORAL: probar la base de datos
    @app.route("/filiales")
    def filiales():
        return ", ".join(f.nombre for f in Filial.query.all())

    # TEMPORAL: probar los adaptadores
    @app.route("/ventas-prueba")
    def ventas_prueba():
        datos = Configuracion().carpeta_datos
        adaptadores = [
            CsvVentasAdapter(os.path.join(datos, "ventas_peru.csv")),
            JsonVentasAdapter(os.path.join(datos, "ventas_espana.json")),
        ]
        lineas = []
        for adaptador in adaptadores:
            for v in adaptador.obtener_ventas():
                lineas.append(
                    f"{v['sku']} | {v['cantidad']} | {v['precio_unitario']} | {v['fecha'].date()}"
                )
        return "<br>".join(lineas)

    # TEMPORAL: probar el Singleton
    @app.route("/config-prueba")
    def config_prueba():
        a = Configuracion()
        b = Configuracion()
        return (
            f"Empresa: {a.nombre_empresa}<br>"
            f"Moneda base: {a.moneda_base}<br>"
            f"Es la misma instancia? {a is b}"
        )

    return app