tareas = []

while True:
print("\n1. Ver tareas | 2. Agregar | 3. Salir")
opcion = input("Elige: ")

if opcion == "1":
print("Tareas:", tareas if tareas else "Vacía")
elif opcion == "2":
tareas.append(input("Nueva tarea: "))
elif opcion == "3":
break