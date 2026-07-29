# ---------------------------------------------------------
# GA1 220501093-04 AA1 EV03
# Módulo 1 - Listas
# Reto: Gestión de inventario
# Autor: Pablo Fuenmayor
# ---------------------------------------------------------

# Inventario como lista de sublistas:
# [nombre, cantidad, precio]

inventario = [
    ["Arroz", 50, 3500],
    ["Leche", 30, 4200],
    ["Azúcar", 20, 2800]
]


# Función para actualizar el precio de un producto
def actualizar_precio(nombre, nuevo_precio):
    for producto in inventario:
        if producto[0].lower() == nombre.lower():
            producto[2] = nuevo_precio
            print(f"Precio de {nombre} actualizado correctamente.")
            return
    print("Producto no encontrado.")


# Función para registrar una venta
def registrar_venta(nombre, cantidad):
    for producto in inventario:
        if producto[0].lower() == nombre.lower():

            if producto[1] >= cantidad:
                producto[1] -= cantidad
                print(f"Venta registrada de {cantidad} unidad(es) de {nombre}.")
            else:
                print("Stock insuficiente.")
            return

    print("Producto no encontrado.")


# Función para añadir un producto o actualizar el stock
def añadir_producto(nombre, cantidad, precio):

    for producto in inventario:

        if producto[0].lower() == nombre.lower():
            producto[1] += cantidad
            print(f"Stock actualizado para {nombre}.")
            return

    inventario.append([nombre, cantidad, precio])
    print(f"Producto {nombre} agregado al inventario.")


# Función para mostrar el inventario
def mostrar_inventario():

    print("\n================= INVENTARIO =================")
    print(f"{'Producto':<15}{'Cantidad':<12}{'Precio'}")
    print("-" * 40)

    for producto in inventario:
        print(f"{producto[0]:<15}{producto[1]:<12}${producto[2]}")

    print("-" * 40)


# ------------------ PRUEBAS ------------------

print("Inventario inicial:")
mostrar_inventario()

print("\nActualizando precio del Arroz...")
actualizar_precio("Arroz", 3800)

print("\nRegistrando venta de Leche...")
registrar_venta("Leche", 5)

print("\nAñadiendo nuevo producto...")
añadir_producto("Café", 15, 8200)

print("\nEstado final del inventario:")
mostrar_inventario()