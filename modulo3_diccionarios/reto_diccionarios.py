# ---------------------------------------------------------
# Reto Módulo 3: Diccionarios
# Autor: Pablo Fuenmayor
# Descripción:
# Mostrar el precio de un producto utilizando un diccionario.
# ---------------------------------------------------------

# Diccionario de productos y precios
productos = {
    "Arroz": 3500,
    "Leche": 4200,
    "Pan": 1800
}

# Solicitar el nombre del producto
producto = input("Ingrese el nombre del producto: ")

# Verificar si el producto existe
if producto in productos:
    print(f"El precio de {producto} es: ${productos[producto]}")
else:
    print("El producto no se encuentra registrado.")