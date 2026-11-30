from functools import wraps

from flask import Blueprint, flash, redirect, render_template, request, session, url_for
from werkzeug.security import check_password_hash

from app.models import Usuario

auth_bp = Blueprint("auth", __name__)


def login_requerido(vista):
    """Protege una pantalla: si no hay sesión, manda al login."""
    @wraps(vista)
    def envoltura(*args, **kwargs):
        if "usuario" not in session:
            return redirect(url_for("auth.login"))
        return vista(*args, **kwargs)
    return envoltura


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        usuario = Usuario.query.filter_by(username=username).first()
        if usuario and check_password_hash(usuario.password_hash, password):
            session.clear()
            session["usuario"] = usuario.username
            return redirect(url_for("main.dashboard"))
        flash("Usuario o contrasena incorrectos")
    return render_template("login.html")


@auth_bp.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("auth.login"))