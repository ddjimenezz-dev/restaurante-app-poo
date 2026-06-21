# Clase de servicio que administra los productos y clientes del restaurante

from modelos.producto import Producto
from modelos.cliente import Cliente


class Restaurante:

    # Constructor: inicializa el nombre del restaurante y sus listas principales
    def __init__(self, nombre):
        self.nombre = nombre
        self.productos = []  # lista de productos registrados
        self.clientes = []   # lista de clientes registrados

    # Metodo para agregar un producto al restaurante
    def agregar_producto(self, producto):
        self.productos.append(producto)
        print("Producto agregado: " + producto.nombre)

    # Metodo para registrar un cliente en el restaurante
    def agregar_cliente(self, cliente):
        self.clientes.append(cliente)
        print("Cliente registrado: " + cliente.nombre)

    # Metodo para mostrar todos los productos disponibles
    def mostrar_productos(self):
        print("Productos disponibles en " + self.nombre + ":")
        if len(self.productos) == 0:
            print("No hay productos registrados.")
        else:
            for producto in self.productos:
                print("- " + str(producto))

    # Metodo para mostrar todos los clientes registrados
    def mostrar_clientes(self):
        print("Clientes registrados en " + self.nombre + ":")
        if len(self.clientes) == 0:
            print("No hay clientes registrados.")
        else:
            for cliente in self.clientes:
                print("- " + str(cliente))

    # Metodo para buscar un producto por su nombre
    def buscar_producto_por_nombre(self, nombre_buscado):
        for producto in self.productos:
            if producto.nombre == nombre_buscado:
                return producto
        return None

    # Metodo especial que permite mostrar un resumen del restaurante como texto
    def __str__(self):
        return "Restaurante: " + self.nombre + " | Productos registrados: " + str(len(self.productos)) + " | Clientes registrados: " + str(len(self.clientes))
