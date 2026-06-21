# Clase que representa a un cliente del restaurante

class Cliente:

    # Constructor: inicializa los datos del cliente y su lista de pedidos
    def __init__(self, nombre, cedula, telefono):
        self.nombre = nombre
        self.cedula = cedula
        self.telefono = telefono
        self.pedidos = []  # lista de productos pedidos por el cliente

    # Metodo para agregar un producto al pedido del cliente
    def agregar_pedido(self, producto):
        self.pedidos.append(producto)

    # Metodo para mostrar todos los pedidos realizados por el cliente
    def mostrar_pedidos(self):
        if len(self.pedidos) == 0:
            print("El cliente " + self.nombre + " no tiene pedidos registrados.")
        else:
            print("Pedidos de " + self.nombre + ":")
            for producto in self.pedidos:
                print("- " + str(producto))

    # Metodo para calcular el valor total del pedido
    def calcular_total_pedido(self):
        total = 0
        for producto in self.pedidos:
            total = total + producto.precio
        return total

    # Metodo especial que permite mostrar el cliente como texto
    def __str__(self):
        return "Cliente: " + self.nombre + " | Cedula: " + self.cedula + " | Telefono: " + self.telefono
