from modelos.platillo import Platillo
from modelos.bebida import Bebida
from servicios.restaurante import Restaurante


def main():

    restaurante = Restaurante()

    # Platillos
    platillo1 = Platillo(
        "Hamburguesa Clásica",
        7.50,
        True,
        "Comida rápida"
    )

    platillo2 = Platillo(
        "Arroz con Pollo",
        6.25,
        True,
        "Plato fuerte"
    )

    # Bebidas
    bebida1 = Bebida(
        "Jugo de Naranja",
        2.00,
        True,
        500
    )

    bebida2 = Bebida(
        "Gaseosa",
        1.75,
        False,
        355
    )

    # Cambio de precio usando encapsulación
    bebida1.cambiar_precio(2.25)

    # Ejemplo de validación
    bebida2.cambiar_precio(2.10)

    # Agregar productos
    restaurante.agregar_producto(platillo1)
    restaurante.agregar_producto(platillo2)
    restaurante.agregar_producto(bebida1)
    restaurante.agregar_producto(bebida2)

    # Mostrar productos (Polimorfismo)
    restaurante.mostrar_productos()


if __name__ == "__main__":
    main()