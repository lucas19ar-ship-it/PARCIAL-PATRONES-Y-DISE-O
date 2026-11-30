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
        self.tipos_cambio = {"EUR": 1.0, "PEN": 0.25} # referencial, hacia la moneda base
        self.stock_minimo = 20


 # Singleton: __new__ crea el objeto solo la primera vez. Las siguientes veces devuelve el mismo, por eso a is b da True
 # la ruta de la base de datos, la clave secreta y la carpeta data ahora salen de Configuracion, y ya no están repartidas por el código.
 # para cambiar una política corporativa (moneda base, formato de fecha) editas un solo archivo. Cualquier parte del sistema puede usar Configuracion() y verá los mismos valores.
 # OLID: Configuracion tiene una única responsabilidad, que es guardar la configuración.