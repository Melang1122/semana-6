# Clase padre Producto

class Producto:
    def __init__(self, nombre, precio, disponible=True):
        self.nombre = nombre
        self.__precio = precio
        self.disponible = disponible

    # Getter
    def obtener_precio(self):
        return self.__precio

    # Setter con validación
    def cambiar_precio(self, nuevo_precio):
        if nuevo_precio > 0:
            self.__precio = nuevo_precio
        else:
            print("Error: El precio debe ser mayor que cero.")

    # Método que será sobrescrito
    def mostrar_informacion(self):
        disponibilidad = "Disponible" if self.disponible else "No disponible"

        return (
            f"Nombre: {self.nombre}\n"
            f"Precio: ${self.obtener_precio():.2f}\n"
            f"Estado: {disponibilidad}"
        )