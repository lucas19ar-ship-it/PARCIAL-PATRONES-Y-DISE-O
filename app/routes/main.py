from flask import Blueprint, render_template, request, session

from app.routes.auth import login_requerido
from app.services.reportes_facade import FachadaReportes
from app.services.resumen import ServicioResumen

main_bp = Blueprint("main", __name__)


@main_bp.route("/")
@login_requerido
def dashboard():
    return render_template("dashboard.html", resumen=ServicioResumen().obtener())


@main_bp.route("/reportes", methods=["GET", "POST"])
@login_requerido
def reportes():
    fachada = FachadaReportes()
    resultado = None
    error = None
    pais = None

    if request.method == "POST":
        pais = request.form.get("pais")
        try:
            resultado = fachada.generar_reporte_ventas(
                pais,
                marca_agua="marca_agua" in request.form,
                firmar="firmar" in request.form,
                firmante=session["usuario"],
            )
        except ValueError as e:
            error = str(e)

    return render_template(
        "reportes.html",
        paises=fachada.paises_disponibles(),
        resultado=resultado,
        error=error,
        pais=pais,
    )