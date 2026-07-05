from modelos.producto import Producto


# Clase hija Bebida
class Bebida(Producto):

    def __init__(self, nombre, precio, disponible, volumen_ml):
        super().__init__(nombre, precio, disponible)
        self.volumen_ml = volumen_ml

    # Polimorfismo
    def mostrar_informacion(self):

        disponibilidad = "Disponible" if self.disponible else "No disponible"

        return (
            "===== BEBIDA =====\n"
            f"Nombre: {self.nombre}\n"
            f"Volumen: {self.volumen_ml} ml\n"
            f"Precio: ${self.obtener_precio():.2f}\n"
            f"Estado: {disponibilidad}"
        )