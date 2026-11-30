from app.patterns.composite import Seccion, Tabla, Grafico, Texto


def armar_reporte():
    raiz = Seccion("Reporte")
    ventas = Seccion("Ventas")
    ventas.agregar(Tabla("T", ["a"], [[1]]))
    ventas.agregar(Grafico("G", "barras"))
    raiz.agregar(ventas)
    raiz.agregar(Texto("Nota"))
    return raiz


def test_cuenta_elementos_de_todo_el_arbol():
    assert armar_reporte().contar_elementos() == 3


def test_renderiza_con_jerarquia():
    lineas = armar_reporte().renderizar().split("\n")
    assert lineas[0] == "Reporte"
    assert lineas[1] == "  Ventas"
    assert lineas[2].startswith("    [Tabla]")


def test_seccion_vacia_cuenta_cero():
    assert Seccion("Vacia").contar_elementos() == 0