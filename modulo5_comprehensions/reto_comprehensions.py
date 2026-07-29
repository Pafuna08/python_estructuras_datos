# ---------------------------------------------------------
# GA1 220501093-04 AA1 EV03
# Módulo 5 - Comprehensions
# Reto: Analizador de ventas con las 3 comprehensions
# Autor: Pablo Fuenmayor
# ---------------------------------------------------------

print("\n========== ANALIZADOR DE VENTAS ==========\n")

# Dataset de ventas

ventas = [
    {"nombre": "Laptop", "categoria": "Tecnología", "unidades": 5, "precio": 1200},
    {"nombre": "Mouse", "categoria": "Tecnología", "unidades": 20, "precio": 40},
    {"nombre": "Teclado", "categoria": "Tecnología", "unidades": 10, "precio": 60},
    {"nombre": "Silla", "categoria": "Muebles", "unidades": 4, "precio": 250},
    {"nombre": "Cuaderno", "categoria": "Papelería", "unidades": 30, "precio": 15},
    {"nombre": "Monitor", "categoria": "Tecnología", "unidades": 8, "precio": 300}
]

# =========================================================
# 1. LIST COMPREHENSION
# Calcular valor_total (unidades x precio)
# =========================================================

valores_totales = [
    producto["unidades"] * producto["precio"]
    for producto in ventas
]

print("1. VALOR TOTAL POR PRODUCTO")
print("-" * 55)
print(f"{'Producto':<15}{'Valor Total'}")
print("-" * 55)

for producto, total in zip(ventas, valores_totales):
    print(f"{producto['nombre']:<15}${total}")

# =========================================================
# 2. LIST COMPREHENSION CON FILTRO
# Productos con valor_total > 1000
# =========================================================

productos_mayores_1000 = [
    producto["nombre"]
    for producto in ventas
    if producto["unidades"] * producto["precio"] > 1000
]

print("\n2. PRODUCTOS CON VALOR TOTAL MAYOR A $1000")
print("-" * 55)

for producto in productos_mayores_1000:
    print(f"- {producto}")

# =========================================================
# 3. DICT COMPREHENSION
# nombre -> {valor, unidades}
# =========================================================

producto_info = {
    producto["nombre"]: {
        "valor": producto["unidades"] * producto["precio"],
        "unidades": producto["unidades"]
    }
    for producto in ventas
}

print("\n3. INFORMACIÓN DE PRODUCTOS")
print("-" * 55)

for nombre, datos in producto_info.items():
    print(
        f"{nombre:<12}"
        f"Valor: ${datos['valor']:<6}"
        f"Unidades: {datos['unidades']}"
    )

# =========================================================
# 4. DICT COMPREHENSION CON FILTRO
# precio > 50 ordenado por valor descendente
# =========================================================

ranking_premium = {
    producto["nombre"]: producto["unidades"] * producto["precio"]
    for producto in sorted(
        ventas,
        key=lambda p: p["unidades"] * p["precio"],
        reverse=True
    )
    if producto["precio"] > 50
}

print("\n4. RANKING PREMIUM")
print("-" * 55)

for posicion, (nombre, valor) in enumerate(ranking_premium.items(), start=1):
    print(f"{posicion}. {nombre:<12} ${valor}")

# =========================================================
# 5. SET COMPREHENSION
# Categorías únicas y productos baratos
# =========================================================

categorias_unicas = {
    producto["categoria"]
    for producto in ventas
}

productos_baratos = {
    producto["nombre"]
    for producto in ventas
    if producto["precio"] <= 50
}

print("\n5. CATEGORÍAS ÚNICAS")
print("-" * 55)

for categoria in sorted(categorias_unicas):
    print(f"- {categoria}")

print("\nPRODUCTOS BARATOS (Precio <= 50)")
print("-" * 55)

for producto in sorted(productos_baratos):
    print(f"- {producto}")

# =========================================================
# 6. RESUMEN FORMATEADO + GRAN TOTAL
# =========================================================

resumen_formateado = [
    f"{producto['nombre']:<12} "
    f"{producto['unidades']} x ${producto['precio']} = "
    f"${producto['unidades'] * producto['precio']}"
    for producto in ventas
]

gran_total = sum(valores_totales)

print("\n6. RESUMEN FINAL")
print("-" * 55)

for linea in resumen_formateado:
    print(linea)

print("-" * 55)
print(f"GRAN TOTAL DE VENTAS: ${gran_total}")

print("\n=============== FIN DEL REPORTE ===============")