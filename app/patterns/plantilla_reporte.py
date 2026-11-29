import copy 

class PlantillaReporte: 
    """Prototype: se puede clonar para crear variantes."""

    def __init__(self, titulo, encabezado, pie_pagina, moneda,
                 formato_fecha, idioma, impuesto_nombre, impuesto_tasa,
                 secciones):
        self.titulo = titulo
        self.encabezado = encabezado 
        self.pie_pagina = pie_pagina
        self.moneda = moneda
        self.formato_fecha = formato_fecha
        self.idioma = idioma
        self.impuesto_nombre = impuesto_nombre
        self.impuesto_tasa = impuesto_tasa
        self.secciones = secciones 

    def clonar(self):
        # deepcopy copia tambien la lista de secciones,
        #asi el clon no modifica a la plantilla original

        return copy.deepcopy(self)