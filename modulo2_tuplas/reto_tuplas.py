# ---------------------------------------------------------
# GA1 220501093-04 AA1 EV03
# Módulo 2 - Tuplas
# Reto: Sistema de películas
# Autor: Pablo Fuenmayor
# ---------------------------------------------------------

# Catálogo de películas
# (Título, Director, Año, Puntuación)

catalogo = (
    ("Interestelar", "Christopher Nolan", 2014, 9.5),
    ("Titanic", "James Cameron", 1997, 8.8),
    ("Avatar", "James Cameron", 2009, 8.5),
    ("El Origen", "Christopher Nolan", 2010, 9.2),
    ("Parásitos", "Bong Joon-ho", 2019, 9.0)
)


# Mostrar toda la información del catálogo
def mostrar_catalogo():
    print("\n========== CATÁLOGO DE PELÍCULAS ==========\n")

    for titulo, director, anio, puntuacion in catalogo:
        print(f"Título      : {titulo}")
        print(f"Director    : {director}")
        print(f"Año         : {anio}")
        print(f"Puntuación  : {puntuacion}")
        print("-" * 40)


# Buscar películas por director
def buscar_por_director(nombre_director):

    coincidencias = tuple(
        pelicula
        for pelicula in catalogo
        if pelicula[1].lower() == nombre_director.lower()
    )

    return coincidencias


# Obtener estadísticas de las puntuaciones
def obtener_estadisticas():

    puntuaciones = tuple(pelicula[3] for pelicula in catalogo)

    minimo = min(puntuaciones)
    maximo = max(puntuaciones)
    promedio = sum(puntuaciones) / len(puntuaciones)

    return minimo, maximo, promedio


# ------------------ PRUEBAS ------------------

# Mostrar catálogo completo
mostrar_catalogo()

# Separar la primera película del resto usando *
primera_pelicula, *resto_peliculas = catalogo

print("\nPrimera película del catálogo:")
print(primera_pelicula)

print("\nCantidad de películas restantes:", len(resto_peliculas))

# Buscar películas por director
director = "Christopher Nolan"

resultado = buscar_por_director(director)

print(f"\nPelículas dirigidas por {director}:")

if resultado:
    for pelicula in resultado:
        print(f"- {pelicula[0]} ({pelicula[2]})")
else:
    print("No se encontraron películas.")

# Obtener estadísticas
minimo, maximo, promedio = obtener_estadisticas()

print("\n========== ESTADÍSTICAS ==========")
print(f"Puntuación mínima : {minimo}")
print(f"Puntuación máxima : {maximo}")
print(f"Puntuación promedio : {promedio:.2f}")