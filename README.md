# Python · Estructuras de Datos

Proyecto individual desarrollado para la actividad **Clase 3 - Fundamentos de Python: Estructuras de Datos en Python**. Contiene la réplica de los ejemplos y la solución de los retos propuestos en el recurso educativo del curso, organizados por módulo.

## Descripción del proyecto

El objetivo de este proyecto es afianzar el manejo de las estructuras de datos fundamentales de Python: **listas, tuplas, diccionarios, conjuntos y comprehensions**. Cada módulo contiene:

- `ejemplos.py`: réplica de los conceptos y ejemplos prácticos vistos en el material.
- `reto_*.py`: solución del reto de aprendizaje propuesto para ese módulo.

## Estructura del repositorio

```
python_estructuras_datos/
│── modulo1_listas/
│   │── ejemplos.py
│   └── reto_listas.py
│── modulo2_tuplas/
│   │── ejemplos.py
│   └── reto_tuplas.py
│── modulo3_diccionarios/
│   │── ejemplos.py
│   └── reto_diccionarios.py
│── modulo4_conjuntos/
│   │── ejemplos.py
│   └── reto_conjuntos.py
│── modulo5_comprehensions/
│   │── ejemplos.py
│   └── reto_comprehensions.py
│── images/
│── README.md
```
## Temas aprendidos

Durante el desarrollo de este proyecto se aplicaron y reforzaron los siguientes conceptos de Python:

- Manejo de listas y listas anidadas.
- Uso de tuplas y desempaquetado de datos.
- Creación y manipulación de diccionarios simples y anidados.
- Operaciones con conjuntos (sets).
- Definición y utilización de funciones.
- Uso de estructuras de control (`if`, `else` y `for`).
- Recorrido y procesamiento de colecciones.
- Comprensión de listas (List Comprehension).
- Comprensión de diccionarios (Dict Comprehension).
- Comprensión de conjuntos (Set Comprehension).
- Uso de funciones integradas como `sum()`, `max()`, `min()` y `sorted()`.
- Uso de expresiones `lambda` para ordenar datos.
- Aplicación de operaciones entre conjuntos (`union`, `intersection`, `difference` e `isdisjoint`).
- Cálculo de estadísticas y generación de reportes.
- Organización de la información mediante diferentes estructuras de datos.
- Desarrollo de la lógica de programación para resolver problemas utilizando Python.

## Evidencia de retos resueltos

### Reto Módulo 1: Listas
En este reto se trabajó con listas y sublistas para representar un inventario de productos. Se implementaron funciones para actualizar precios, registrar ventas, agregar nuevos productos y mostrar el estado final del inventario, reforzando el manejo de listas, ciclos y funciones.

![alt text](<images/reto 1.png>)

### Reto Módulo 2: Tuplas
Este reto se enfocó en el uso de tuplas como estructuras de datos inmutables. Se practicó el desempaquetado de valores, la búsqueda de información mediante funciones y el cálculo de estadísticas (mínimo, máximo y promedio) utilizando los datos almacenados.

![alt text](<images/reto 2.png>)

### Reto Módulo 3: Diccionarios
En este ejercicio se utilizaron diccionarios anidados para almacenar las ventas por región y trimestre. Se calcularon totales, porcentajes y reportes ordenados, aplicando métodos como items(), values(), sorted() y funciones como sum() y max().

![alt text](<images/reto 3.png>)

### Reto Módulo 4: Conjuntos
Este reto permitió practicar el uso de conjuntos (set) para comparar colecciones de datos. Se realizaron operaciones de unión, intersección, diferencia y diferencia simétrica, además de verificar subconjuntos y elementos exclusivos entre diferentes conjuntos.

![alt text](<images/reto 4.png>)

### Reto Módulo 5: Comprehensions
En este reto se aplicaron las comprensiones (comprehensions) de Python para crear listas, diccionarios y conjuntos de forma más eficiente y legible. También se utilizó sum() para calcular el valor total del inventario y sorted() para organizar la información, optimizando el procesamiento de datos.

![alt text](<images/reto 5.png>)

## Cómo ejecutar el proyecto

Cada archivo es independiente y se ejecuta con Python 3:

```bash
python3 modulo1_listas/ejemplos.py
python3 modulo1_listas/reto_listas.py
# ... y así con cada módulo
```

No se requieren dependencias externas; todos los ejemplos usan únicamente la biblioteca estándar de Python.

## Reflexión personal del aprendizaje

Desarrollar este proyecto permitió comprender de forma práctica en qué se diferencian las estructuras de datos de Python y, sobre todo, **cuándo usar cada una**. Antes de esta actividad tendía a resolver casi todo con listas; ahora es más claro que una tupla comunica mejor la intención cuando los datos no deben cambiar, que un diccionario es la forma natural de modelar entidades con atributos, que un conjunto simplifica enormemente problemas de duplicados y comparación entre grupos, y que las comprehensions permiten escribir soluciones más cortas y legibles una vez se entiende bien la lógica de filtrado y transformación que hay detrás. El reto que más aportó fue el de comprehensions, porque obligó a combinar varias estructuras (listas, diccionarios y conjuntos) en un mismo problema, reforzando la idea de que en la práctica estas estructuras no se usan de forma aislada, sino combinadas según la necesidad del problema.
