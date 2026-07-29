# ---------------------------------------------------------
# Reto Módulo 1: Listas
# Autor: Pablo Fuenmayor
# Descripción:
# Crear una lista con cinco ciudades y verificar si una
# ciudad ingresada por el usuario se encuentra en ella.
# ---------------------------------------------------------

# Lista de ciudades
ciudades = ["Cartagena", "Barranquilla", "Santa Marta", "Bogotá", "Medellín"]

# Solicitar una ciudad al usuario
ciudad = input("Ingrese el nombre de una ciudad: ")

# Verificar si la ciudad está en la lista
if ciudad in ciudades:
    print(f"La ciudad {ciudad} sí se encuentra en la lista.")
else:
    print(f"La ciudad {ciudad} no se encuentra en la lista.")