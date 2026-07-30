tareas = ["estudiar", "ejercicio"]
tareas.append("programar")         # añade al final
tareas.insert(0, "llamar médico")  # inserta al inicio
tareas.extend(["lavar ropa", "cocinar"])

# append vs extend — diferencia importante
a = [1, 2, 3]
a.append([4, 5])   # → [1, 2, 3, [4, 5]]  ← lista anidada
a = [1, 2, 3]
a.extend([4, 5])   # → [1, 2, 3, 4, 5]    ← elementos sueltos