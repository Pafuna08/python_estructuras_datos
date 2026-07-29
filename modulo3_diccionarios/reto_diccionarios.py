# ---------------------------------------------------------
# GA1 220501093-04 AA1 EV03
# Módulo 3 - Diccionarios
# Reto: Análisis de ventas por región
# Autor: Pablo Fuenmayor
# ---------------------------------------------------------

# 1. Diccionario anidado de ventas por región

ventas_por_region = {
    "Norte": {"Q1": 12000, "Q2": 15000, "Q3": 14000, "Q4": 16000},
    "Centro": {"Q1": 10000, "Q2": 13000, "Q3": 12500, "Q4": 15000},
    "Sur": {"Q1": 9000, "Q2": 11000, "Q3": 10500, "Q4": 12000}
}

print("\n========== ANÁLISIS DE VENTAS POR REGIÓN ==========\n")

# ---------------------------------------------------------
# 2. Total anual por región
# ---------------------------------------------------------

print("TOTAL ANUAL POR REGIÓN")
print("-" * 40)

totales_region = {}

for region, ventas in ventas_por_region.items():
    total = sum(ventas.values())
    totales_region[region] = total
    print(f"{region:<10}: ${total}")

# ---------------------------------------------------------
# 3. Región con mayores ventas
# ---------------------------------------------------------

region_mayor = max(totales_region, key=lambda r: totales_region[r])

print("\nREGIÓN CON MAYORES VENTAS")
print("-" * 40)
print(f"{region_mayor}: ${totales_region[region_mayor]}")

# ---------------------------------------------------------
# 4. Acumular ventas por trimestre
# ---------------------------------------------------------

ventas_trimestre = {
    "Q1": 0,
    "Q2": 0,
    "Q3": 0,
    "Q4": 0
}

for ventas in ventas_por_region.values():
    for trimestre, valor in ventas.items():
        ventas_trimestre[trimestre] += valor

print("\nVENTAS TOTALES POR TRIMESTRE")
print("-" * 40)

for trimestre, total in ventas_trimestre.items():
    print(f"{trimestre}: ${total}")

# ---------------------------------------------------------
# 5. Porcentaje de participación por región
# ---------------------------------------------------------

gran_total = sum(totales_region.values())

porcentajes = {
    region: (total / gran_total) * 100
    for region, total in totales_region.items()
}

print("\nPORCENTAJE DE PARTICIPACIÓN")
print("-" * 40)

for region, porcentaje in porcentajes.items():
    print(f"{region:<10}: {porcentaje:.2f}%")

# ---------------------------------------------------------
# 6. Reporte ordenado de mayor a menor
# ---------------------------------------------------------

print("\nREPORTE ORDENADO")
print("-" * 40)

reporte = sorted(
    totales_region.items(),
    key=lambda elemento: elemento[1],
    reverse=True
)

for posicion, (region, total) in enumerate(reporte, start=1):
    print(f"{posicion}. {region:<10} ${total}")

print("\n========== FIN DEL REPORTE ==========")