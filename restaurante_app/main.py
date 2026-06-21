# Archivo principal del sistema de gestion de restaurante
# Aqui se crean los objetos y se ejecutan los metodos para demostrar el funcionamiento del programa

from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

# Se crea el objeto principal del restaurante
mi_restaurante = Restaurante("Restaurante El Sabor Amazonico")

# Se crean los objetos de tipo Producto
producto1 = Producto("Seco de pollo", 4.50, "Plato fuerte")
producto2 = Producto("Jugo de naranja", 1.50, "Bebida")
producto3 = Producto("Ensalada de frutas", 2.00, "Postre")

# Se agregan los productos al servicio principal del restaurante
mi_restaurante.agregar_producto(producto1)
mi_restaurante.agregar_producto(producto2)
mi_restaurante.agregar_producto(producto3)

# Se crean los objetos de tipo Cliente
cliente1 = Cliente("Danna Lopez", "1700000001", "0991234567")
cliente2 = Cliente("Carlos Perez", "1700000002", "0987654321")

# Se agregan los clientes al servicio principal del restaurante
mi_restaurante.agregar_cliente(cliente1)
mi_restaurante.agregar_cliente(cliente2)

# El cliente 1 realiza dos pedidos
cliente1.agregar_pedido(producto1)
cliente1.agregar_pedido(producto2)

# El cliente 2 realiza un pedido
cliente2.agregar_pedido(producto3)

print("")
print("===== INFORMACION DEL RESTAURANTE =====")
print(mi_restaurante)

print("")
mi_restaurante.mostrar_productos()

print("")
mi_restaurante.mostrar_clientes()

print("")
print("===== PEDIDOS DE LOS CLIENTES =====")
cliente1.mostrar_pedidos()
print("Total a pagar por " + cliente1.nombre + ": $" + str(cliente1.calcular_total_pedido()))

print("")
cliente2.mostrar_pedidos()
print("Total a pagar por " + cliente2.nombre + ": $" + str(cliente2.calcular_total_pedido()))

# Se realiza una busqueda de producto por nombre
print("")
producto_encontrado = mi_restaurante.buscar_producto_por_nombre("Jugo de naranja")
if producto_encontrado != None:
    print("Producto encontrado: " + str(producto_encontrado))
else:
    print("Producto no encontrado.")
