from flask import Blueprint, flash, redirect, render_template, request, url_for

from app.extensions import db
from app.models import Producto, Venta
from app.routes.auth import login_requerido
from app.services.importador import ImportadorVentas

catalogo_bp = Blueprint("catalogo", __name__)


@catalogo_bp.route("/productos", methods=["GET", "POST"])
@login_requerido
def productos():
    if request.method == "POST":
        sku = request.form.get("sku", "").strip().upper()
        nombre = request.form.get("nombre", "").strip()
        categoria = request.form.get("categoria", "").strip()
        try:
            costo = float(request.form.get("costo_importacion", ""))
            precio = float(request.form.get("precio_venta", ""))
        except ValueError:
            flash("Costo y precio deben ser numeros", "danger")
            return redirect(url_for("catalogo.productos"))

        if not sku or not nombre or not categoria or costo <= 0 or precio <= 0:
            flash("Completa todos los campos con valores validos", "danger")
        elif Producto.query.filter_by(sku=sku).first():
            flash(f"El SKU {sku} ya existe", "danger")
        else:
            db.session.add(Producto(  # type: ignore
                sku=sku, nombre=nombre, categoria=categoria,     # type: ignore
                costo_importacion=costo, precio_venta=precio,    # type: ignore 
            ))
            db.session.commit()
            flash("Producto registrado", "success")
        return redirect(url_for("catalogo.productos"))

    filas = [
        {"producto": p, "unidades": sum(v.cantidad for v in p.ventas)}
        for p in Producto.query.order_by(Producto.nombre).all()
    ]
    return render_template("productos.html", filas=filas)


@catalogo_bp.route("/ventas")
@login_requerido
def ventas():
    lista = Venta.query.order_by(Venta.fecha.desc()).all()
    resumen = {}
    for v in lista:
        r = resumen.setdefault(
            v.filial_id,
            {"nombre": v.filial.nombre, "moneda": v.filial.moneda, "total": 0},
        )
        r["total"] += v.cantidad * v.precio_unitario
    return render_template("ventas.html", ventas=lista, resumen=resumen)


@catalogo_bp.route("/ventas/importar", methods=["POST"])
@login_requerido
def importar():
    importador = ImportadorVentas()
    for pais in importador.FUENTES:
        try:
            r = importador.importar(pais)
        except (ValueError, FileNotFoundError) as error:
            flash(f"{pais}: {error}", "danger")
            continue
        mensaje = f"{pais}: {r['nuevas']} nuevas, {r['repetidas']} ya existentes"
        if r["sin_producto"]:
            flash(mensaje + ". SKU sin registrar: " + ", ".join(r["sin_producto"]), "warning")
        else:
            flash(mensaje, "success")
    return redirect(url_for("catalogo.ventas"))