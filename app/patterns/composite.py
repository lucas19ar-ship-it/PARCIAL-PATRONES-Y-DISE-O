from abc import ABC, abstractmethod


class ComponenteReporte(ABC):
    """Interfaz común para hojas y secciones."""

    @abstractmethod
    def renderizar(self, nivel=0) -> str:
        pass

    @abstractmethod
    def contar_elementos(self) -> int:
        pass


# ---------- HOJAS (no tienen hijos) ----------
class Texto(ComponenteReporte):
    def __init__(self, contenido):
        self.contenido = contenido

    def renderizar(self, nivel=0):
        return "  " * nivel + self.contenido

    def contar_elementos(self):
        return 1


class Tabla(ComponenteReporte):
    def __init__(self, titulo, columnas, filas):
        self.titulo = titulo
        self.columnas = columnas
        self.filas = filas

    def renderizar(self, nivel=0):
        return "  " * nivel + (
            f"[Tabla] {self.titulo}: {len(self.filas)} filas "
            f"({', '.join(self.columnas)})"
        )

    def contar_elementos(self):
        return 1


class Grafico(ComponenteReporte):
    def __init__(self, titulo, tipo):
        self.titulo = titulo
        self.tipo = tipo

    def renderizar(self, nivel=0):
        return "  " * nivel + f"[Grafico {self.tipo}] {self.titulo}"

    def contar_elementos(self):
        return 1


# ---------- COMPUESTO (puede tener hijos) ----------
class Seccion(ComponenteReporte):
    def __init__(self, titulo):
        self.titulo = titulo
        self.hijos = []

    def agregar(self, componente):
        self.hijos.append(componente)

    def renderizar(self, nivel=0):
        lineas = ["  " * nivel + self.titulo]
        for hijo in self.hijos:
            lineas.append(hijo.renderizar(nivel + 1))
        return "\n".join(lineas)

    def contar_elementos(self):
        return sum(hijo.contar_elementos() for hijo in self.hijos)