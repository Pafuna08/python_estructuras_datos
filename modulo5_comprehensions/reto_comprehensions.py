# ---------------------------------------------------------
# Reto Módulo 5: Comprehensions
# Autor: Pablo Fuenmayor
# Descripción:
# Crear una lista con los cuadrados de los números del 1 al 10
# utilizando una comprensión de listas.
# ---------------------------------------------------------

# Crear la lista de cuadrados utilizando list comprehension
cuadrados = [numero ** 2 for numero in range(1, 11)]

# Mostrar el resultado
print("Lista de cuadrados del 1 al 10:")
print(cuadrados)