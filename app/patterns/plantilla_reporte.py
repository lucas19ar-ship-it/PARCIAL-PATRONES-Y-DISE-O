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


    #Prototype: clonar() hace una copia independiente de la plantilla. Por eso "Base intacta" no recibe las secciones de Perú ni de España.
    #Factory Method: FabricaReporte define el método crear_plantilla(), y cada país decide cómo construirla.
    #el reporte de cada país ya tiene su moneda, impuesto y secciones propias.
    #SOLID: para agregar una filial nueva (ej. Chile) creas una fábrica y la registras en FABRICAS, sin tocar las demás (abierto/cerrado).