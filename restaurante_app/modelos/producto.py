# Clase que representa un producto del restaurante (plato, bebida o postre)

class Producto:

    # Constructor: inicializa los atributos principales del producto
    def __init__(self, nombre, precio, categoria):
        self.nombre = nombre
        self.precio = precio
        self.categoria = categoria
        self.disponible = True  # por defecto el producto esta disponible

    # Metodo para cambiar la disponibilidad del producto
    def cambiar_disponibilidad(self, estado):
        self.disponible = estado

    # Metodo especial que permite mostrar el producto como texto
    def __str__(self):
        return "Producto: " + self.nombre + " | Categoria: " + self.categoria + " | Precio: $" + str(self.precio) + " | Disponible: " + str(self.disponible)
