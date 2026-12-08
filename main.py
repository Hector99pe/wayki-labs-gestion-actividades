from datetime import datetime, date

actividades = []
estados = ["Pendiente", "En proceso", "Completada", "Vencida"]
contadores = [0, 0, 0, 0]

fecha_actual = date.today()

print("======================================")
print(" SISTEMA DE ACTIVIDADES - WAYKI LABS")
print("======================================")
print("Fecha actual:", fecha_actual)

# Validar cantidad de actividades
while True:
    try:
        cantidad = int(input("Cantidad de actividades: "))

        if cantidad > 0:
            break

        print("Ingrese una cantidad mayor a cero.")

    except ValueError:
        print("Ingrese un número entero.")

# 1. INGRESO DE DATOS

for i in range(cantidad):

    print("\nActividad", i + 1)

    proyecto = input("Nombre del proyecto: ")
    actividad = input("Nombre de la actividad: ")
    responsable = input("Responsable: ")

    # Validar fecha de vencimiento
    while True:

        fecha_texto = input("Fecha de vencimiento (DD/MM/AAAA): ")

        try:
            vencimiento = datetime.strptime(
                fecha_texto, "%d/%m/%Y"
            ).date()
            break

        except ValueError:
            print("Ingrese una fecha válida.")

    # Validar estado
    while True:

        print("1. Pendiente")
        print("2. En proceso")
        print("3. Completada")

        opcion = input("Seleccione el estado: ")

        if opcion in ["1", "2", "3"]:
            estado = estados[int(opcion) - 1]
            break

        print("Opción incorrecta.")

    # Almacenar datos en la lista
    actividades.append([
        proyecto,
        actividad,
        responsable,
        vencimiento,
        estado
    ])

# 2. PROCESAMIENTO DE LA INFORMACIÓN

for registro in actividades:

    vencimiento = registro[3]
    estado = registro[4]

    # Identificar actividades vencidas
    if estado != "Completada" and vencimiento < fecha_actual:
        registro[4] = "Vencida"

    # Contabilizar según el estado actualizado
    if registro[4] == "Pendiente":
        contadores[0] += 1

    elif registro[4] == "En proceso":
        contadores[1] += 1

    elif registro[4] == "Completada":
        contadores[2] += 1

    else:
        contadores[3] += 1

# 3. PRESENTACIÓN DE RESULTADOS

print("\n======================================")
print(" REPORTE DE ACTIVIDADES")
print("======================================")

for registro in actividades:

    print("\nProyecto:", registro[0])
    print("Actividad:", registro[1])
    print("Responsable:", registro[2])
    print("Vencimiento:", registro[3].strftime("%d/%m/%Y"))
    print("Estado actualizado:", registro[4])
    print("--------------------------------------")

# 4. RESUMEN ESTADÍSTICO

print("\n======================================")
print(" RESUMEN GENERAL")
print("======================================")

total = len(actividades)

print("Total de actividades:", total)

for i in range(len(estados)):

    porcentaje = contadores[i] / total * 100

    print(f"{estados[i]}: {contadores[i]} ({porcentaje:.2f}%)")

# Indicadores de gestión

print("\nPorcentaje de cumplimiento:",
      round(contadores[2] / total * 100, 2), "%")

print("Porcentaje de actividades vencidas:",
      round(contadores[3] / total * 100, 2), "%")

if contadores[3] > 0:
    print("\nALERTA: Existen actividades vencidas.")
else:
    print("\nNo existen actividades vencidas.")