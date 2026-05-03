# Lista principal donde se almacenan los productos
productos = []

# Función para validar que no esté vacío
def validar_texto(mensaje):
    while True:
        dato = input(mensaje).strip()
        if dato == "":
            print("Error: no puede estar vacío.")
        else:
            return dato

# Función para validar precio (entero positivo)
def validar_precio(mensaje):
    while True:
        try:
            precio = int(input(mensaje))
            if precio < 0:
                print("Error: el precio debe ser positivo.")
            else:
                return precio
        except ValueError:
            print("Error: ingrese un número entero válido.")

# Agregar producto
def agregar_producto():
    nombre = validar_texto("Ingrese nombre del producto: ")
    categoria = validar_texto("Ingrese categoría: ")
    precio = validar_precio("Ingrese precio (sin centavos): ")
    
    productos.append([nombre, categoria, precio])
    print("Producto agregado correctamente.\n")

# Mostrar productos
def mostrar_productos():
    if len(productos) == 0:
        print("No hay productos cargados.\n")
        return
    
    print("\nLista de productos:")
    for i, producto in enumerate(productos, start=1):
        print(f"{i}. Nombre: {producto[0]} | Categoría: {producto[1]} | Precio: ${producto[2]}")
    print()

# Buscar producto
def buscar_producto():
    nombre_buscar = validar_texto("Ingrese nombre a buscar: ").lower()
    encontrados = False

    for producto in productos:
        if nombre_buscar in producto[0].lower():
            print(f"Nombre: {producto[0]} | Categoría: {producto[1]} | Precio: ${producto[2]}")
            encontrados = True

    if not encontrados:
        print("No se encontraron productos con ese nombre.\n")
    else:
        print()

# Eliminar producto
def eliminar_producto():
    mostrar_productos()
    
    if len(productos) == 0:
        return
    
    while True:
        try:
            indice = int(input("Ingrese el número del producto a eliminar: "))
            if 1 <= indice <= len(productos):
                eliminado = productos.pop(indice - 1)
                print(f"Producto '{eliminado[0]}' eliminado correctamente.\n")
                break
            else:
                print("Error: número fuera de rango.")
        except ValueError:
            print("Error: ingrese un número válido.")

# Menú principal
def menu():
    while True:
        print("Sistema de Gestión Básica de Productos")
        print("1. Agregar producto")
        print("2. Mostrar productos")
        print("3. Buscar producto")
        print("4. Eliminar producto")
        print("5. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            agregar_producto()
        elif opcion == "2":
            mostrar_productos()
        elif opcion == "3":
            buscar_producto()
        elif opcion == "4":
            eliminar_producto()
        elif opcion == "5":
            print("Saliendo del sistema...")
            break
        else:
            print("Opción inválida. Intente nuevamente.\n")

# Ejecutar programa
menu()
