# 1. Diccionario anidado con las ventas por región y trimestre

ventas_por_region = {
    "Norte": {"Q1": 12000, "Q2": 15000, "Q3": 18000, "Q4": 20000},
    "Sur": {"Q1": 10000, "Q2": 11000, "Q3": 14000, "Q4": 16000},
    "Este": {"Q1": 9000, "Q2": 12000, "Q3": 13000, "Q4": 15000},
    "Oeste": {"Q1": 14000, "Q2": 16000, "Q3": 17000, "Q4": 19000}
}

# 2. Calcular el total anual de cada región

totales_region = {}

for region, ventas in ventas_por_region.items():
    total = sum(ventas.values())
    totales_region[region] = total

print("=== Total anual por región ===")
for region, total in totales_region.items():
    print(f"{region}: ${total}")

# 3. Región con mayores ventas

mejor_region = max(totales_region, key=lambda r: totales_region[r])

print(f"\nRegión con mayores ventas: {mejor_region} (${totales_region[mejor_region]})")

# 4. Acumular ventas por trimestre

ventas_trimestre = {"Q1": 0, "Q2": 0, "Q3": 0, "Q4": 0}

for ventas in ventas_por_region.values():
    for trimestre, valor in ventas.items():
        ventas_trimestre[trimestre] += valor

print("\n=== Ventas por trimestre ===")
for trimestre, total in ventas_trimestre.items():
    print(f"{trimestre}: ${total}")

# 5. Porcentaje de participación por región

gran_total = sum(totales_region.values())

porcentajes = {
    region: (total / gran_total) * 100
    for region, total in totales_region.items()
}

print("\n=== Participación por región ===")
for region, porcentaje in porcentajes.items():
    print(f"{region}: {porcentaje:.2f}%")

# 6. Reporte ordenado de mayor a menor

print("\n=== Reporte Final ===")

for region, total in sorted(
        totales_region.items(),
        key=lambda elemento: elemento[1],
        reverse=True):
    print(
        f"{region:<8} "
        f"Total: ${total:<6} "
        f"Participación: {porcentajes[region]:.2f}%"
    )