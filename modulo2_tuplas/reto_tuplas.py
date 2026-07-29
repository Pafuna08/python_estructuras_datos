# ---------------------------------------------------------
# Reto Módulo 2: Tuplas
# Autor: Pablo Fuenmayor
# Descripción:
# Mostrar el día de la semana según el número ingresado.
# ---------------------------------------------------------

# Tupla con los días de la semana
dias_semana = (
    "Lunes",
    "Martes",
    "Miércoles",
    "Jueves",
    "Viernes",
    "Sábado",
    "Domingo"
)

# Solicitar un número
numero = int(input("Ingrese un número del 1 al 7: "))

# Mostrar el día correspondiente
if 1 <= numero <= 7:
    print(f"El día correspondiente es: {dias_semana[numero - 1]}")
else:
    print("Número inválido. Debe ingresar un valor entre 1 y 7.")