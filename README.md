# Sistema de Gestión de Menú para Restaurante (App Modular en Python)

**Estudiante:** MELVIN ELEUTERIO CASTRO CONTRERAS
**Asignatura:** Programación Orientada a Objetos - Semana 6

## Descripción del Sistema
`restaurante` es una aplicación de consola en Python diseñada para gestionar el menú de un restaurante  permite registrar diferentes tipos de productos y administrarlos a través de un servicio central, el proyecto está construido para demostrar la aplicación práctica de la Programación Orientada a Objetos (POO).

## Estructura del Proyecto
El código ha sido dividido en módulos para mantener el principio de responsabilidad única:
* `modelos/`: Contiene las clases base de las entidades (`Producto`, `Platillo`, `Bebida`).
* `servicios/`: Contiene la lógica de negocio y administración (`Restaurante`).
* `main.py`: Punto de entrada de la aplicación que interactúa con los módulos.

## Aplicación de los Principios POO

1. **Herencia:**
   Se aplicó una jerarquía donde la clase `Platillo` y la clase `Bebida` heredan de la clase base `Producto`. Utilizamos `super().__init__()` para que las clases hijas aprovechen atributos comunes como `nombre`, `precio` y `disponibilidad`, mientras añaden sus propios atributos específicos (ej. `tiempo_preparacion` o `es_alcoholica`).

2. **Encapsulación:**
   En la clase `Producto`, el atributo precio fue protegido haciéndolo privado (`self.__precio`). Para acceder a él y modificarlo de forma segura, se implementaron los métodos `obtener_precio()` y `cambiar_precio()`. Este último incluye una validación que impide que el precio sea negativo o igual a cero.

3. **Polimorfismo:**
   Ambas clases hijas (`Platillo` y `Bebida`) sobrescriben el método `mostrar_informacion()`. En la clase `Restaurante`, el método `mostrar_menu()` itera sobre la lista de productos y ejecuta el método `mostrar_informacion()`. Aunque la orden es la misma para todos, cada objeto (Platillo o Bebida) responde de manera distinta, mostrando el formato específico que le corresponde.

## Reflexión
La aplicación de los principios de la POO en proyectos modulares de Python es fundamental porque facilita el mantenimiento, evita la redundancia de código y protege la integridad de los datos. Al estructurar el sistema en diferentes carpetas, la lógica queda desacoplada, lo que permite que el proyecto sea escalable; si en el futuro se desea agregar un nuevo tipo de producto (por ejemplo, `Postre`), simplemente se crea un nuevo módulo heredando de `Producto` sin alterar el código ya existente.