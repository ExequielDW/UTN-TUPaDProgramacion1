# Ejercicio 3 - Agenda de Turnos con Nombres
operador = input("Ingrese nombre del operador: ").strip()
while not operador.isalpha():
    print("Error: Solo se permiten letras.")
    operador = input("Ingrese nombre del operador: ").strip()

lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""

martes1 = ""
martes2 = ""
martes3 = ""

while True:
    print("\n--- MENÚ AGENDA ---")
    print("1. Reservar turno")
    print("2. Cancelar turno")
    print("3. Ver agenda del día")
    print("4. Ver resumen general")
    print("5. Cerrar sistema")

    op_str = input("Opción: ").strip()
    if not op_str.isdigit():
        print("Error: ingrese un número válido.")
        continue
    opcion = int(op_str)

    if opcion == 1:
        dia_str = input("Elija día (1=Lunes, 2=Martes): ").strip()
        if dia_str != "1" and dia_str != "2":
            print("Error: día inválido.")
            continue
        dia = int(dia_str)

        paciente = input("Nombre del paciente: ").strip()
        if not paciente.isalpha():
            print("Error: Solo se permiten letras.")
            continue

        if dia == 1:
            if (
                paciente == lunes1
                or paciente == lunes2
                or paciente == lunes3
                or paciente == lunes4
            ):
                print("Error: El paciente ya tiene turno asignado este día.")
                continue
            if lunes1 == "":
                lunes1 = paciente
            elif lunes2 == "":
                lunes2 = paciente
            elif lunes3 == "":
                lunes3 = paciente
            elif lunes4 == "":
                lunes4 = paciente
            else:
                print("No hay cupos disponibles para el Lunes.")
                continue
            print("Turno reservado con éxito.")
        else:
            if paciente == martes1 or paciente == martes2 or paciente == martes3:
                print("Error: El paciente ya tiene turno asignado este día.")
                continue
            if martes1 == "":
                martes1 = paciente
            elif martes2 == "":
                martes2 = paciente
            elif martes3 == "":
                martes3 = paciente
            else:
                print("No hay cupos disponibles para el Martes.")
                continue
            print("Turno reservado con éxito.")

    elif opcion == 2:
        dia_str = input("Elija día (1=Lunes, 2=Martes): ").strip()
        if dia_str != "1" and dia_str != "2":
            print("Error: día inválido.")
            continue
        dia = int(dia_str)

        paciente = input("Nombre del paciente a cancelar: ").strip()
        if not paciente.isalpha():
            print("Error: Solo se permiten letras.")
            continue

        if dia == 1:
            encontrado = False
            if lunes1 == paciente:
                lunes1 = ""
                encontrado = True
            elif lunes2 == paciente:
                lunes2 = ""
                encontrado = True
            elif lunes3 == paciente:
                lunes3 = ""
                encontrado = True
            elif lunes4 == paciente:
                lunes4 = ""
                encontrado = True

            if encontrado:
                print("Turno cancelado correctamente.")
            else:
                print("Paciente no encontrado en el día Lunes.")
        else:
            encontrado = False
            if martes1 == paciente:
                martes1 = ""
                encontrado = True
            elif martes2 == paciente:
                martes2 = ""
                encontrado = True
            elif martes3 == paciente:
                martes3 = ""
                encontrado = True

            if encontrado:
                print("Turno cancelado correctamente.")
            else:
                print("Paciente no encontrado en el día Martes.")

    elif opcion == 3:
        dia_str = input("Elija día a ver (1=Lunes, 2=Martes): ").strip()
        if dia_str != "1" and dia_str != "2":
            print("Error: día inválido.")
            continue
        dia = int(dia_str)

        if dia == 1:
            print("--- Agenda Lunes ---")
            print(f"Turno 1: {lunes1 if lunes1 != '' else '(libre)'}")
            print(f"Turno 2: {lunes2 if lunes2 != '' else '(libre)'}")
            print(f"Turno 3: {lunes3 if lunes3 != '' else '(libre)'}")
            print(f"Turno 4: {lunes4 if lunes4 != '' else '(libre)'}")
        else:
            print("--- Agenda Martes ---")
            print(f"Turno 1: {martes1 if martes1 != '' else '(libre)'}")
            print(f"Turno 2: {martes2 if martes2 != '' else '(libre)'}")
            print(f"Turno 3: {martes3 if martes3 != '' else '(libre)'}")

    elif opcion == 4:
        ocupados_lunes = (
            (1 if lunes1 != "" else 0)
            + (1 if lunes2 != "" else 0)
            + (1 if lunes3 != "" else 0)
            + (1 if lunes4 != "" else 0)
        )
        disponibles_lunes = 4 - ocupados_lunes

        ocupados_martes = (
            (1 if martes1 != "" else 0)
            + (1 if martes2 != "" else 0)
            + (1 if martes3 != "" else 0)
        )
        disponibles_martes = 3 - ocupados_martes

        print("--- Resumen General ---")
        print(f"Lunes - Ocupados: {ocupados_lunes}, Disponibles: {disponibles_lunes}")
        print(
            f"Martes - Ocupados: {ocupados_martes}, Disponibles: {disponibles_martes}"
        )

        if ocupados_lunes > ocupados_martes:
            print("Día con más turnos ocupados: Lunes")
        elif ocupados_martes > ocupados_lunes:
            print("Día con más turnos ocupados: Martes")
        else:
            print("Empate en turnos ocupados entre ambos días.")

    elif opcion == 5:
        break
