from abc import ABC, abstractmethod


class AdaptadorVentas(ABC):
    """Interfaz común: toda fuente de ventas debe devolver
    una lista de dict con: sku, cantidad, precio_unitario, fecha."""

    @abstractmethod
    def obtener_ventas(self) -> list[dict]:
        pass