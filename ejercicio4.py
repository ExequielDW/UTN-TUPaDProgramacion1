# Ejercicio 4 - Escape Room: La Bóveda

agente = input("Nombre del agente: ").strip()
while not agente.isalpha():
    agente = input("Nombre del agente: ").strip()

energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
intentos_forzar_seguidos = 0

while (
    energia > 0
    and tiempo > 0
    and cerraduras_abiertas < 3
    and not (alarma and tiempo <= 3)
):
    print(
        f"\n--- ESTADO --- Energia: {energia} | Tiempo: {tiempo} | Cerraduras: {cerraduras_abiertas}/3 | Alarma: {alarma}"
    )
    print("1. Forzar cerradura\n2. Hackear panel\n3. Descansar")

    op_str = input("Opción: ").strip()
    if not op_str.isdigit():
        print("Debe ingresar un número válido.")
        continue
    opcion = int(op_str)
    if opcion < 1 or opcion > 3:
        print("Opción fuera de rango.")
        continue

    if opcion == 1:
        energia -= 20
        tiempo -= 2
        intentos_forzar_seguidos += 1

        if intentos_forzar_seguidos >= 3:
            alarma = True
            print("¡La cerradura se trabó! Alarma activada.")
        else:
            if energia < 40:
                riesgo_str = input("Riesgo de alarma: ingrese un número (1-3): ").strip()
                while not riesgo_str.isdigit() or int(riesgo_str) < 1 or int(riesgo_str) > 3:
                    riesgo_str = input("Ingrese un número válido (1-3): ").strip()
                if int(riesgo_str) == 3:
                    alarma = True
                    print("¡Alarma activada!")
                else:
                    cerraduras_abiertas += 1
                    print("¡Cerradura abierta!")
            else:
                cerraduras_abiertas += 1
                print("¡Cerradura abierta!")
    else:
        intentos_forzar_seguidos = 0

        if opcion == 2:
            energia -= 10
            tiempo -= 3
            for paso in range(4):
                codigo_parcial += "A"
                print(f"Progreso hackeo paso {paso + 1}")
            if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
                cerraduras_abiertas += 1
                print("¡Hackeo exitoso! Se abrió una cerradura automáticamente.")
        elif opcion == 3:
            energia += 15
            if energia > 100:
                energia = 100
            tiempo -= 1
            if alarma:
                energia -= 10
                print("Descanso penalizado por alarma (-10 energía extra).")
            else:
                print("Descansaste recuperando energía.")

if cerraduras_abiertas == 3:
    print("VICTORIA")
elif alarma and tiempo <= 3:
    print("DERROTA (bloqueo por alarma)")
else:
    print("DERROTA. Has caído en combate.")
