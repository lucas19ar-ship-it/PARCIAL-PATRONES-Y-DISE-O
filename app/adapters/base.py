from abc import ABC, abstractmethod


class AdaptadorVentas(ABC):
    """Interfaz común: toda fuente de ventas debe devolver
    una lista de dict con: sku, cantidad, precio_unitario, fecha."""

    @abstractmethod
    def obtener_ventas(self) -> list[dict]:
        pass

    # Adapter: convierte formatos incompatibles en uno solo. El resto del sistema no necesita saber si el dato vino de CSV o JSON.
    # AdaptadorVentas es la interfaz común, y cada formato tiene su propio adaptador.
    # SOLID: si llega una filial nueva con XML, solo creas un adaptador nuevo y no tocas el código existente (abierto/cerrado).