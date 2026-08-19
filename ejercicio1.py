# Ejercicio 1 - Caja del Kiosco

nombre = input("Ingrese el nombre del cliente: ").strip()
while nombre == "" or not nombre.isalpha():
    print("Error: el nombre no puede estar vacío y debe contener solo letras.")
    nombre = input("Ingrese el nombre del cliente: ").strip()

cantidad_str = input("Ingrese la cantidad de productos a comprar: ").strip()
while not cantidad_str.isdigit() or int(cantidad_str) <= 0:
    print("Error: debe ingresar un número entero positivo.")
    cantidad_str = input("Ingrese la cantidad de productos a comprar: ").strip()
cantidad = int(cantidad_str)

total_sin_descuento = 0
total_con_descuento = 0.0

for i in range(1, cantidad + 1):
    precio_str = input(f"Producto {i} - Precio: ").strip()
    while not precio_str.isdigit():
        print("Error: el precio debe ser un número entero.")
        precio_str = input(f"Producto {i} - Precio: ").strip()
    precio = int(precio_str)

    descuento = input(f"Producto {i} - Descuento (S/N): ").strip().lower()
    while descuento != "s" and descuento != "n":
        print("Error: ingrese S o N.")
        descuento = input(f"Producto {i} - Descuento (S/N): ").strip().lower()

    if descuento == "s":
        precio_final = precio * 0.9
    else:
        precio_final = float(precio)

    total_sin_descuento += precio
    total_con_descuento += precio_final

ahorro = total_sin_descuento - total_con_descuento
promedio = total_con_descuento / cantidad
print(f"Cliente:{nombre}")
print(f"Cantidad de productos:{cantidad}")
print(f"Total sin descuentos: ${total_sin_descuento}")
print(f"Total con descuentos: ${total_con_descuento:.2f}")
print(f"Ahorro: ${ahorro:.2f}")
print(f"Promedio por producto: ${promedio:.2f}")
