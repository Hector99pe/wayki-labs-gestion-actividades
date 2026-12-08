actividades = []

# 1. ENTRADA DE DATOS AL SISTEMA

cantidad = int(input("Cantidad de actividades: "))

for i in range(cantidad):
    print("\nActividad", i + 1)

    proyecto = input("Nombre del proyecto: ")
    nombre = input("Nombre de la actividad: ")
    fecha = int(input("Fecha de vencimiento (AAAAMMDD): "))

    print("1. Pendiente")
    print("2. En proceso")
    print("3. Completada")

    opcion = int(input("Seleccione el estado: "))

    while opcion < 1 or opcion > 3:
        opcion = int(input("Estado inválido. Intente nuevamente: "))

    if opcion == 1:
        estado = "Pendiente"
    elif opcion == 2:
        estado = "En proceso"
    else:
        estado = "Completada"

    actividades.append([proyecto, nombre, fecha, estado])