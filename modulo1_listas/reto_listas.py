# Inventario como lista de sublistas:
# [nombre, cantidad, precio]

inventario = [
    ["Laptop", 10, 2500],
    ["Mouse", 20, 50],
    ["Teclado", 15, 120]
]


def actualizar_precio(nombre, nuevo_precio):
    for producto in inventario:
        if producto[0].lower() == nombre.lower():
            producto[2] = nuevo_precio
            print(f"Precio de '{nombre}' actualizado a ${nuevo_precio}.")
            return
    print("Producto no encontrado.")


def registrar_venta(nombre, cantidad):
    for producto in inventario:
        if producto[0].lower() == nombre.lower():
            if producto[1] >= cantidad:
                producto[1] -= cantidad
                print(f"Venta registrada: {cantidad} unidades de '{nombre}'.")
            else:
                print("Stock insuficiente.")
            return
    print("Producto no encontrado.")


def añadir_producto(nombre, cantidad, precio):
    for producto in inventario:
        if producto[0].lower() == nombre.lower():
            producto[1] += cantidad
            print(f"Stock actualizado. Ahora hay {producto[1]} unidades de '{nombre}'.")
            return

    inventario.append([nombre, cantidad, precio])
    print(f"Producto '{nombre}' añadido al inventario.")


def mostrar_inventario():
    print("\n====   RETO 1 ====")
    print("\n=== INVENTARIO ===")
    print(f"{'Producto':<15}{'Cantidad':<10}{'Precio'}")
    print("-" * 35)
    for producto in inventario:
        print(f"{producto[0]:<15}{producto[1]:<10}${producto[2]:.2f}")


# Pruebas
actualizar_precio("Mouse", 60)
registrar_venta("Laptop", 3)
añadir_producto("Monitor", 8, 900)
añadir_producto("Teclado", 5, 120)

# Estado final
mostrar_inventario()