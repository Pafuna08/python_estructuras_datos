# ---------------------------------------------------------
# GA1 220501093-04 AA1 EV03
# Módulo 4 - Conjuntos
# Reto: Tiendas y recomendaciones de películas
# Autor: Pablo Fuenmayor
# ---------------------------------------------------------

print("\n========== TIENDAS Y RECOMENDACIONES DE PELÍCULAS ==========\n")

# ---------------------------------------------------------
# 1. Sets de productos de las tiendas
# ---------------------------------------------------------

tienda_centro = {"Televisor", "Laptop", "Mouse", "Teclado", "Impresora"}
tienda_norte = {"Laptop", "Mouse", "Monitor", "Parlantes", "Webcam"}
tienda_sur = {"Laptop", "Teclado", "Monitor", "Disco SSD", "Mouse"}

print("Productos por tienda")
print("-" * 40)
print("Centro :", tienda_centro)
print("Norte  :", tienda_norte)
print("Sur    :", tienda_sur)

# ---------------------------------------------------------
# 2. Unión e intersección
# ---------------------------------------------------------

catalogo_completo = tienda_centro.union(tienda_norte, tienda_sur)
productos_comunes = tienda_centro.intersection(tienda_norte, tienda_sur)

print("\nCATÁLOGO COMPLETO")
print("-" * 40)
print(catalogo_completo)

print("\nPRODUCTOS COMUNES EN LAS TRES TIENDAS")
print("-" * 40)
print(productos_comunes)

# ---------------------------------------------------------
# 3. Diferencias e isdisjoint()
# ---------------------------------------------------------

print("\nPRODUCTOS EXCLUSIVOS")
print("-" * 40)

print("Solo Centro:", tienda_centro.difference(tienda_norte, tienda_sur))
print("Solo Norte :", tienda_norte.difference(tienda_centro, tienda_sur))
print("Solo Sur   :", tienda_sur.difference(tienda_centro, tienda_norte))

print("\n¿Centro y Norte no tienen productos en común?")
print(tienda_centro.isdisjoint(tienda_norte))

# ---------------------------------------------------------
# 4. Sets de géneros cinematográficos
# ---------------------------------------------------------

usuario1 = {"Acción", "Drama", "Ciencia Ficción", "Comedia"}
usuario2 = {"Drama", "Acción", "Terror", "Suspenso"}
usuario3 = {"Comedia", "Animación", "Drama", "Acción"}

print("\nGÉNEROS FAVORITOS")
print("-" * 40)
print("Usuario 1:", usuario1)
print("Usuario 2:", usuario2)
print("Usuario 3:", usuario3)

# ---------------------------------------------------------
# 5. Operadores &, | y ^
# ---------------------------------------------------------

print("\nOPERACIONES ENTRE USUARIO 1 Y USUARIO 2")
print("-" * 40)

print("Comunes (&):")
print(usuario1 & usuario2)

print("\nUniverso (|):")
print(usuario1 | usuario2)

print("\nDiferencias (^):")
print(usuario1 ^ usuario2)

print("\nExclusivos Usuario 1:")
print(usuario1 - usuario2)

print("\nExclusivos Usuario 2:")
print(usuario2 - usuario1)

# ---------------------------------------------------------
# 6. Verificar subconjuntos
# ---------------------------------------------------------

preferencias_basicas = {"Acción", "Drama"}

print("\nSUBCONJUNTOS")
print("-" * 40)

print("¿Preferencias básicas están en Usuario 1?")
print(preferencias_basicas <= usuario1)

print("¿Preferencias básicas están en Usuario 2?")
print(preferencias_basicas <= usuario2)

print("¿Preferencias básicas están en Usuario 3?")
print(preferencias_basicas <= usuario3)

print("\n========== RESUMEN FINAL ==========")
print(f"Productos distintos en las tiendas: {len(catalogo_completo)}")
print(f"Productos comunes en las tres tiendas: {len(productos_comunes)}")
print(f"Géneros diferentes entre Usuario 1 y Usuario 2: {len(usuario1 ^ usuario2)}")
print("===================================")