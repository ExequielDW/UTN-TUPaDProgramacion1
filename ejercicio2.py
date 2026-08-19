# Ejercicio 2 - Acceso al Campus y Menú Seguro

usuario_correcto = "alumno"
clave_correcta = "python123"
intentos = 3
acceso_concedido = False

while intentos > 0:
    usuario = input(f"Intento {4 - intentos}/3 - Usuario: ").strip()
    clave = input("Clave: ").strip()

    if usuario == usuario_correcto and clave == clave_correcta:
        print("Acceso concedido.")
        acceso_concedido = True
        break
    else:
        intentos -= 1
        print("Error: credenciales inválidas.")

if not acceso_concedido:
    print("Cuenta bloqueada")
else:
    while True:
        opcion_str = input("1) Estado 2) Cambiar clave 3) Mensaje 4) Salir\nOpción: ").strip()
        if not opcion_str.isdigit():
            print("Error: ingrese un número válido.")
            continue

        opcion = int(opcion_str)
        if opcion < 1 or opcion > 4:
            print("Error: opción fuera de rango.")
            continue

        if opcion == 1:
            print("Inscripto")
        elif opcion == 2:
            nueva_clave = input("Nueva clave: ").strip()
            if len(nueva_clave) < 6:
                print("Error: mínimo 6 caracteres.")
                continue
            confirmacion = input("Confirme la nueva clave: ").strip()
            if nueva_clave == confirmacion:
                clave_correcta = nueva_clave
                print("Clave cambiada con éxito.")
            else:
                print("Error: las claves no coinciden.")
        elif opcion == 3:
            print("El éxito es la suma de pequeños esfuerzos repetidos día tras día.")
        elif opcion == 4:
            break
