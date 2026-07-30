# 1. Definir las tiendas como conjuntos (sets)

tienda_centro = {"Laptop", "Mouse", "Teclado", "Monitor", "Impresora"}
tienda_norte = {"Laptop", "Mouse", "Auriculares", "Webcam", "Monitor"}
tienda_sur = {"Teclado", "Mouse", "Parlantes", "Monitor", "Disco SSD"}

# 2. Catálogo completo y productos comunes

catalogo_completo = (
    tienda_centro
    .union(tienda_norte)
    .union(tienda_sur)
)

productos_comunes = (
    tienda_centro
    .intersection(tienda_norte)
    .intersection(tienda_sur)
)

print("=== Catálogo completo ===")
print(catalogo_completo)

print("\nProductos comunes a todas las tiendas:")
print(productos_comunes)

# 3. Productos exclusivos y comprobación de solapamientos

exclusivos_centro = tienda_centro.difference(tienda_norte.union(tienda_sur))
exclusivos_norte = tienda_norte.difference(tienda_centro.union(tienda_sur))
exclusivos_sur = tienda_sur.difference(tienda_centro.union(tienda_norte))

print("\n=== Productos exclusivos ===")
print("Centro:", exclusivos_centro)
print("Norte :", exclusivos_norte)
print("Sur   :", exclusivos_sur)

print("\n¿Centro y Norte no comparten productos?",
      tienda_centro.isdisjoint(tienda_norte))

print("¿Centro y Sur no comparten productos?",
      tienda_centro.isdisjoint(tienda_sur))

print("¿Norte y Sur no comparten productos?",
      tienda_norte.isdisjoint(tienda_sur))

# 4. Preferencias de géneros cinematográficos

usuario1 = {"Acción", "Drama", "Ciencia Ficción", "Comedia"}
usuario2 = {"Acción", "Terror", "Drama", "Animación"}
usuario3 = {"Acción", "Drama"}

# 5. Operadores de conjuntos

comunes = usuario1 & usuario2
universo = usuario1 | usuario2 | usuario3
exclusivos = usuario1 - usuario2
diferencias = usuario1 ^ usuario2

# 6. Verificar subconjunto

es_subconjunto = usuario3 <= usuario1

print("\n=== Preferencias cinematográficas ===")
print("Géneros comunes:", comunes)
print("Universo de géneros:", universo)
print("Exclusivos de Usuario 1:", exclusivos)
print("Diferencias simétricas:", diferencias)
print("¿Usuario 3 es subconjunto de Usuario 1?:", es_subconjunto)

# Resumen final

print("\n========== RESUMEN FINAL ==========")
print(f"Catálogo completo: {len(catalogo_completo)} productos")
print(f"Productos comunes en las tres tiendas: {productos_comunes}")
print(f"Exclusivos Centro: {exclusivos_centro}")
print(f"Exclusivos Norte: {exclusivos_norte}")
print(f"Exclusivos Sur: {exclusivos_sur}")
print(f"Géneros compartidos por Usuario 1 y Usuario 2: {comunes}")
print(f"Total de géneros registrados: {len(universo)}")
print(f"Usuario 3 es subconjunto de Usuario 1: {es_subconjunto}")