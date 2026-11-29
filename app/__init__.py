import os


from flask import Flask

from app.config import Configuracion
from app.extensions import db
from app.models import Filial
from app.adapters.csv_adapter import CsvVentasAdapter
from app.adapters.json_adapter import JsonVentasAdapter
from app.patterns.fabrica_reportes import obtener_fabrica, PLANTILLA_BASE
from app.patterns.composite import Seccion, Tabla, Grafico, Texto
from app.patterns.builder import ConstructorReporte, DirectorReportes 
from app.patterns.decorator import MarcaAguaDecorator, FirmaDigitalDecorator
from app.services.reportes_facade import FachadaReportes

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


    # TEMPORAL: probar Prototype + Factory Method
    @app.route("/plantillas-prueba")
    def plantillas_prueba():
        lineas = []
        for pais in ["Peru", "Espana"]:
            p = obtener_fabrica(pais).crear_plantilla()
            lineas.append(
                f"{pais}: {p.titulo} | {p.moneda} | {p.impuesto_nombre} {p.impuesto_tasa}% "
                f"| {p.formato_fecha} | secciones: {', '.join(p.secciones)}"
            )
        lineas.append(f"Base intacta: {', '.join(PLANTILLA_BASE.secciones)}")
        return "<br>".join(lineas)

        # TEMPORAL: probar Composite
    @app.route("/composite-prueba")
    def composite_prueba():
        reporte = Seccion("Reporte Consolidado FinanCorp")

        ventas = Seccion("Ventas")
        peru = Seccion("Filial Peru")
        peru.agregar(Tabla("Ventas por producto", ["SKU", "Cantidad", "Total"],
                           [["LAP-001", 3, 7500.0], ["CEL-010", 5, 6002.5]]))
        peru.agregar(Grafico("Ventas por mes", "barras"))
        espana = Seccion("Filial Espana")
        espana.agregar(Tabla("Ventas por producto", ["SKU", "Cantidad", "Total"],
                             [["LAP-001", 2, 1300.0]]))
        ventas.agregar(peru)
        ventas.agregar(espana)

        inventario = Seccion("Inventario")
        inventario.agregar(Texto("Stock actualizado al cierre de mes"))

        reporte.agregar(ventas)
        reporte.agregar(inventario)

        return f"<pre>{reporte.renderizar()}\nTotal de elementos: {reporte.contar_elementos()}</pre>"

        # TEMPORAL: probar Builder
    @app.route("/builder-prueba")
    def builder_prueba():
        plantilla = obtener_fabrica("Peru").crear_plantilla()
        ruta = os.path.join(Configuracion().carpeta_datos, "ventas_peru.csv")
        ventas = CsvVentasAdapter(ruta).obtener_ventas()
        reporte = DirectorReportes(ConstructorReporte(plantilla)).reporte_ventas(ventas)
        return f"<pre>{reporte.renderizar()}</pre>"

        # TEMPORAL: probar Decorator
    @app.route("/decorator-prueba")
    def decorator_prueba():
        plantilla = obtener_fabrica("Peru").crear_plantilla()
        ruta = os.path.join(Configuracion().carpeta_datos, "ventas_peru.csv")
        ventas = CsvVentasAdapter(ruta).obtener_ventas()
        reporte = DirectorReportes(ConstructorReporte(plantilla)).reporte_ventas(ventas)

        decorado = FirmaDigitalDecorator(
            MarcaAguaDecorator(reporte, "CONFIDENCIAL"),
            "Gerencia Financiera",
        )
        return f"<pre>{decorado.renderizar()}</pre>"


        # TEMPORAL: probar Facade
    @app.route("/reporte/<pais>")
    def reporte_pais(pais):
        try:
            texto = FachadaReportes().generar_reporte_ventas(pais)
        except ValueError as error:
            return str(error), 404
        return f"<pre>{texto}</pre>"



    
    return app