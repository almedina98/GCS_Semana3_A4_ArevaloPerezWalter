class Producto:
    def __init__(self, nombre, perecible=False, lote=None, fecha_caducidad=None):
        self.nombre = nombre
        self.perecible = perecible
        self.lote = lote
        self.fecha_caducidad = fecha_caducidad

        if self.perecible:
            if not self.lote:
                raise ValueError(
                    "El lote es obligatorio para productos perecibles"
                )

            if not self.fecha_caducidad:
                raise ValueError(
                    "La fecha de caducidad es obligatoria para productos perecibles"
                )

    def obtener_datos_reporte(self):
        return {
            "nombre": self.nombre,
            "perecible": self.perecible,
            "lote": self.lote,
            "fecha_caducidad": self.fecha_caducidad
        }

    def exportar_datos(self):
        return self.obtener_datos_reporte()
