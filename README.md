# Sistema de Gestión de Restaurante - POO en Python

**Estudiante:** DANIELA DAYANA JIMENEZ ZAPATA
**Asignatura:** Programación Orientada a Objetos
**Tarea:** Semana 4 - Organización modular de un proyecto Python aplicando POO
**Universidad:** Universidad Estatal Amazónica (UEA)

## Descripción del sistema

Este proyecto consiste en un sistema básico de gestión de restaurante desarrollado en Python aplicando los principios de la Programación Orientada a Objetos. El sistema permite registrar productos (platos, bebidas y postres), registrar clientes, asignar pedidos a cada cliente y calcular el total a pagar por sus consumos.

El objetivo principal no es construir una aplicación compleja con menús interactivos, sino demostrar el correcto uso de clases, objetos, constructores, atributos, métodos, el método especial `__str__()` y la organización modular del código en archivos y carpetas independientes.

## Estructura del proyecto

```
restaurante_app/
├── modelos/
│   ├── producto.py      -> Clase Producto: representa un plato, bebida o postre
│   └── cliente.py       -> Clase Cliente: representa a un cliente y sus pedidos
├── servicios/
│   └── restaurante.py   -> Clase Restaurante: gestiona productos y clientes registrados
└── main.py               -> Punto de arranque: crea los objetos y ejecuta el programa
```

### Descripción de cada módulo

- **modelos/producto.py:** contiene la clase `Producto`, que almacena el nombre, precio, categoría y disponibilidad de cada producto del restaurante.
- **modelos/cliente.py:** contiene la clase `Cliente`, que almacena los datos del cliente (nombre, cédula, teléfono) y su lista de pedidos, además de métodos para agregar pedidos y calcular el total a pagar.
- **servicios/restaurante.py:** contiene la clase `Restaurante`, encargada de administrar las listas de productos y clientes, agregar nuevos registros y mostrar la información del sistema.
- **main.py:** es el archivo principal del programa. Aquí se crean los objetos de las clases `Producto`, `Cliente` y `Restaurante`, se relacionan entre sí y se muestran los resultados en consola.

## Cómo ejecutar el programa

1. Clonar o descargar este repositorio.
2. Ubicarse dentro de la carpeta `restaurante_app`.
3. Ejecutar el archivo principal con el siguiente comando:

```
python main.py
```

## Reflexión sobre la modularización del software

Organizar un proyecto en módulos separados, en lugar de escribir todo el código en un solo archivo, permite que cada parte del sistema tenga una responsabilidad clara y específica. En este proyecto, los modelos representan únicamente las entidades del negocio (producto y cliente), el servicio se encarga de la lógica de administración, y el archivo principal coordina la ejecución sin mezclar responsabilidades.

Esta separación facilita la lectura del código, hace más sencillo corregir errores o agregar nuevas funcionalidades en el futuro, y favorece la reutilización de clases en otros contextos. Además, refleja uno de los principios más importantes de la Programación Orientada a Objetos: cada clase debe tener una única responsabilidad bien definida, lo que hace que el sistema sea más ordenado, escalable y fácil de mantener a largo plazo.
