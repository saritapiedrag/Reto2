# Lista donde se almacenarán los productos
inventario = []


# Funcion para registrar un producto
def registrar_producto():
    #Tomamos los datos del producto a registrar
    nombre = input("Ingrese el nombre del producto: ")
    cantidad = int(input("Ingrese la cantidad: "))
    precio = float(input("Ingrese el precio: "))
    
    # Creamos un diccionario para representar el producto
    producto = {
        "nombre": nombre,
        "cantidad": cantidad,
        "precio": precio
    }
    
    # Agregamos el producto al inventario
    inventario.append(producto)
    
    print("Producto registrado correctamente.")



# Funcion para mostrar productos
def mostrar_productos():
    # Verificamos si hay productos registrados
    if len(inventario) == 0:
        # Si no hay productos, mostramos un mensaje y salimos de la función
        print("No hay productos registrados.")
        return
    
    # Si hay productos, los mostramos en un formato que se entienda fácilmente
    print("\nListado de productos:")
    # Recorremos la lista de productos y mostramos cada uno con su 
    # índice para facilitar la edición o eliminación
    for i, producto in enumerate(inventario):
        # Mostramos el índice, nombre, cantidad y precio de cada producto
        print(
            i,
            "-",
            producto["nombre"],
            "| Cantidad:", producto["cantidad"],
            "| Precio:", producto["precio"]
        )



# Funcion para editar producto
def editar_producto():
    # Primero mostramos los productos para que el usuario pueda elegir cuál editar
    mostrar_productos()
    # Verificamos si hay productos registrados antes de pedir al usuario que elija uno
    if len(inventario) == 0:
        print("No hay productos para editar.")
        return
    
    # Pedimos al usuario que ingrese el número del producto que desea editar
    indice = int(input("Ingrese el número del producto a editar: "))
    # Verificamos que el índice ingresado sea válido (entre 0 y la cantidad de productos - 1)
    if 0 <= indice < len(inventario):
        # Si el índice es válido, pedimos al usuario que ingrese los nuevos datos del producto
        nombre = input("Nuevo nombre: ")
        cantidad = int(input("Nueva cantidad: "))
        precio = float(input("Nuevo precio: "))
        
        # Actualizamos el producto en el inventario con los nuevos datos
        inventario[indice]["nombre"] = nombre
        inventario[indice]["cantidad"] = cantidad
        inventario[indice]["precio"] = precio
        
        print("Producto actualizado.")
    
    # Si el índice no es válido, mostramos un mensaje de error
    else:
        print("Producto no válido.")



# Funcion para eliminar producto
def eliminar_producto():
    # Primero mostramos los productos para que el usuario pueda elegir cuál eliminar
    mostrar_productos()
    
    # Verificamos si hay productos registrados antes de pedir al usuario que elija uno
    if len(inventario) == 0:
        return
    
    # Pedimos al usuario que ingrese el número del producto que desea eliminar
    indice = int(input("Ingrese el número del producto a eliminar: "))
    
    # Verificamos que el índice ingresado sea válido (entre 0 y la cantidad de productos - 1)
    if 0 <= indice < len(inventario):
        # Si el índice es válido, eliminamos el producto del inventario 
        # usando el método pop() que elimina un elemento por su índice
        inventario.pop(indice)
        
        print("Producto eliminado.")
    
    # Si el índice no es válido, mostramos un mensaje de error
    else:
        print("Producto no válido.")


# -----------------------------------------
# MENÚ PRINCIPAL
# Esta función muestra el menú de opciones para que el usuario pueda interactuar con el sistema de inventario
#Además, mantiene el còdigo organizado y fácil de entender, ya que cada opción del menú 
# llama a una función específica para realizar la acción correspondiente
def menu():
    
    while True:
        # Mostramos el menú de opciones para que el usuario pueda elegir qué acción realizar
        print("\n--- SISTEMA DE INVENTARIO ---")
        print("1. Registrar producto")
        print("2. Mostrar productos")
        print("3. Editar producto")
        print("4. Eliminar producto")
        print("5. Salir")
        
        opcion = input("Seleccione una opción pulsando su número: ")
        
        if opcion == "1":
            registrar_producto()
        
        elif opcion == "2":
            mostrar_productos()
        
        elif opcion == "3":
            editar_producto()
        
        elif opcion == "4":
            eliminar_producto()
        
        elif opcion == "5":
            print("Saliendo del sistema...")
            break
        
        else:
            print("Opción no válida.")


# Iniciar el programa
menu()