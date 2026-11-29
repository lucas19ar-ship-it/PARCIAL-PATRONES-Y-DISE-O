import os 

class Configuracion:
    """Singleton: solo existe una instancia en todo el sistema."""

    _instancia = None 

    def __new__(cls): 
        if cls._instancia is None:
            cls._instancia = super().__new__(cls)
            cls._instancia._cargar()
        return cls._instancia

    def _cargar(self):
        self.base_dir = os.path.abspath(
            os.path.join(os.path.dirname(__file__), "..", "..")
        )

        self.carpeta_datos = os.path.join(self.base_dir, "data")
        self.nombre_empresa = "FinanCorp S.A."
        self.moneda_base = "EUR"
        self.formato_fecha = "%d/%m/%Y"
        self.database_uri = "sqlite:///serf.db"
        self.secret_key = "cambiar-esto-en-produccion"
        