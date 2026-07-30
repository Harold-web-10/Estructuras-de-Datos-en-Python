# Lista de productos
# (nombre, categoria, unidades, precio)

productos = [
    ("Laptop", "Tecnología", 5, 1200),
    ("Mouse", "Accesorios", 30, 25),
    ("Teclado", "Accesorios", 20, 60),
    ("Monitor", "Tecnología", 8, 350),
    ("Impresora", "Oficina", 4, 280),
    ("USB", "Accesorios", 40, 15),
    ("Silla", "Muebles", 10, 180)
]

# 1. List comprehension: valor total por producto

valor_total = [unidades * precio for _, _, unidades, precio in productos]

print("Valor total de cada producto:")
print(valor_total)

# 2. List comprehension con filtro

productos_mayor_1000 = [
    nombre
    for nombre, _, unidades, precio in productos
    if unidades * precio > 1000
]

print("\nProductos con valor total mayor a 1000:")
print(productos_mayor_1000)

# 3. Dict comprehension

producto_info = {
    nombre: {
        "valor": unidades * precio,
        "unidades": unidades
    }
    for nombre, _, unidades, precio in productos
}

print("\nInformación de productos:")
print(producto_info)

# 4. Dict comprehension con filtro (precio > 50)
# Ordenado por valor descendente

ranking_premium = dict(
    sorted(
        {
            nombre: unidades * precio
            for nombre, _, unidades, precio in productos
            if precio > 50
        }.items(),
        key=lambda elemento: elemento[1],
        reverse=True
    )
)

print("\nRanking Premium:")
print(ranking_premium)

# 5. Set comprehension

categorias_unicas = {
    categoria
    for _, categoria, _, _ in productos
}

productos_baratos = {
    nombre
    for nombre, _, _, precio in productos
    if precio <= 50
}

print("\nCategorías únicas:")
print(categorias_unicas)

print("\nProductos baratos:")
print(productos_baratos)

# 6. Resumen formateado + gran total

resumen_formateado = [
    f"{nombre}: {unidades} unidades - ${precio} c/u - Total ${unidades * precio}"
    for nombre, _, unidades, precio in productos
]

gran_total = sum(unidades * precio for _, _, unidades, precio in productos)

print("\n===== RESUMEN =====")
for linea in resumen_formateado:
    print(linea)

print(f"\nGran Total del Inventario: ${gran_total}")