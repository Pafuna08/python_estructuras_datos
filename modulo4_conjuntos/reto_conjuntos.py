# ---------------------------------------------------------
# Reto Módulo 4: Conjuntos
# Autor: Pablo Fuenmayor
# Descripción:
# Mostrar los estudiantes que pertenecen a ambos grupos.
# ---------------------------------------------------------

# Conjunto de estudiantes del grupo A
grupo_a = {"Ana", "Luis", "Carlos", "María"}

# Conjunto de estudiantes del grupo B
grupo_b = {"Carlos", "María", "Pedro", "Sofía"}

# Obtener los estudiantes que están en ambos grupos
estudiantes_comunes = grupo_a.intersection(grupo_b)

# Mostrar el resultado
print("Estudiantes que pertenecen a ambos grupos:")
print(estudiantes_comunes)