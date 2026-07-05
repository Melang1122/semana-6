from modelos.producto import Producto

class Platillo(Producto):

    def __init__(self, nombre, precio, disponible, tipo_platillo):
        super().__init__(nombre, precio, disponible)
        self.tipo_platillo = tipo_platillo

    def mostrar_informacion(self):
        disponibilidad = "Disponible" if self.disponible else "No disponible"

        return (
            "===== PLATILLO =====\n"
            f"Nombre: {self.nombre}\n"
            f"Tipo: {self.tipo_platillo}\n"
            f"Precio: ${self.obtener_precio():.2f}\n"
            f"Estado: {disponibilidad}"
        )