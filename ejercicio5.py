# Ejercicio 5 - Escape Room: La Arena del Gladiador

nombre_jugador = input("Nombre del Gladiador: ").strip()
while not nombre_jugador.isalpha():
    print("Error: Solo se permiten letras.")
    nombre_jugador = input("Nombre del Gladiador: ").strip()

vida_jugador = 100
vida_enemigo = 100
pociones = 3
dano_pesado = 15
dano_enemigo = 12
juego_activo = True

print("=== INICIO DEL COMBATE ===")

while juego_activo:
    print(
        f"\n{nombre_jugador} (HP: {vida_jugador}) vs Enemigo (HP: {vida_enemigo}) | Pociones: {pociones}"
    )
    print("Elige acción:")
    print("1. Ataque Pesado")
    print("2. Ráfaga Veloz")
    print("3. Curar")

    opcion_str = input("Opción: ").strip()
    if not opcion_str.isdigit():
        print("Error: Ingrese un número válido.")
        continue
    opcion = int(opcion_str)

    if opcion < 1 or opcion > 3:
        print("Error: Ingrese un número válido.")
        continue

    if opcion == 1:
        if vida_enemigo < 20:
            dano_final = float(dano_pesado * 1.5)
            vida_enemigo -= int(dano_final)
            print(f"¡Golpe crítico! Atacaste al enemigo por {dano_final} puntos de daño!")
        else:
            vida_enemigo -= dano_pesado
            print(f"¡Atacaste al enemigo por {dano_pesado} puntos de daño!")
    elif opcion == 2:
        print(">> ¡Inicias una ráfaga de golpes!")
        for _ in range(3):
            vida_enemigo -= 5
            print("> Golpe conectado por 5 de daño")
    elif opcion == 3:
        if pociones > 0:
            vida_jugador += 30
            pociones -= 1
            print("Te has curado 30 puntos de vida.")
        else:
            print("¡No quedan pociones!")

    if vida_enemigo > 0:
        vida_jugador -= dano_enemigo
        print(f">> ¡El enemigo contraataca por {dano_enemigo} puntos!")

    if vida_jugador <= 0 or vida_enemigo <= 0:
        juego_activo = False

print("\n=== FIN DEL JUEGO ===")
if vida_jugador > 0:
    print(f"¡VICTORIA! {nombre_jugador} ha ganado la batalla.")
else:
    print("DERROTA. Has caído en combate.")
