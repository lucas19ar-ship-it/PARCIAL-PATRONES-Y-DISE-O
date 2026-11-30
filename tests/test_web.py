def iniciar_sesion(cliente, usuario="admin", password="admin123"):
    return cliente.post(
        "/login",
        data={"username": usuario, "password": password},
        follow_redirects=True,
    )


def test_sin_sesion_redirige_al_login(cliente):
    respuesta = cliente.get("/")
    assert respuesta.status_code == 302
    assert "/login" in respuesta.headers["Location"]


def test_login_correcto(cliente):
    respuesta = iniciar_sesion(cliente)
    assert respuesta.status_code == 200
    assert "Resumen corporativo" in respuesta.get_data(as_text=True)


def test_login_incorrecto(cliente):
    respuesta = iniciar_sesion(cliente, password="mala")
    assert "Usuario o contrasena incorrectos" in respuesta.get_data(as_text=True)


def test_generar_reporte_desde_la_web(cliente):
    iniciar_sesion(cliente)
    respuesta = cliente.post(
        "/reportes",
        data={"pais": "Peru", "marca_agua": "on", "firmar": "on"},
    )
    texto = respuesta.get_data(as_text=True)
    assert "Reporte Financiero - Peru" in texto
    assert "Firmado por: admin" in texto


def test_producto_duplicado_muestra_error(cliente):
    iniciar_sesion(cliente)
    respuesta = cliente.post(
        "/productos",
        data={"sku": "LAP-001", "nombre": "X", "categoria": "Y",
              "costo_importacion": "10", "precio_venta": "20"},
        follow_redirects=True,
    )
    assert "ya existe" in respuesta.get_data(as_text=True)


def test_logout_protege_las_pantallas(cliente):
    iniciar_sesion(cliente)
    cliente.get("/logout")
    assert cliente.get("/reportes").status_code == 302