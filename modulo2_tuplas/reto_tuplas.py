# Catálogo como tupla de tuplas:
# (titulo, director, año, puntuacion)

catalogo = (
    ("Inception", "Christopher Nolan", 2010, 8.8),
    ("Interstellar", "Christopher Nolan", 2014, 8.7),
    ("Titanic", "James Cameron", 1997, 7.9),
    ("Avatar", "James Cameron", 2009, 7.8),
    ("Parasite", "Bong Joon-ho", 2019, 8.5)
)

# 2. Desempaquetar cada película e imprimir su información
print("=== Catálogo de películas ===")
for titulo, director, anio, puntuacion in catalogo:
    print(f"Título: {titulo}")
    print(f"Director: {director}")
    print(f"Año: {anio}")
    print(f"Puntuación: {puntuacion}")
    print("-" * 30)

# 3. Separar la primera película del resto usando *
primera_pelicula, *resto = catalogo

print("\nPrimera película:")
print(primera_pelicula)

print("\nResto del catálogo:")
for pelicula in resto:
    print(pelicula)


# 4. Buscar películas por director
def buscar_por_director(director):
    coincidencias = tuple(
        pelicula for pelicula in catalogo
        if pelicula[1].lower() == director.lower()
    )
    return coincidencias


# 5. Obtener estadísticas de las puntuaciones
def obtener_estadisticas():
    puntuaciones = [pelicula[3] for pelicula in catalogo]
    minimo = min(puntuaciones)
    maximo = max(puntuaciones)
    promedio = sum(puntuaciones) / len(puntuaciones)
    return minimo, maximo, promedio


# Prueba de búsqueda
print("\nPelículas dirigidas por Christopher Nolan:")
for pelicula in buscar_por_director("Christopher Nolan"):
    print(pelicula)

# 6. Desempaquetar el retorno de obtener_estadisticas()
minimo, maximo, promedio = obtener_estadisticas()

print("\n=== Estadísticas de puntuaciones ===")
print(f"Puntuación mínima : {minimo}")
print(f"Puntuación máxima : {maximo}")
print(f"Puntuación promedio: {promedio:.2f}")