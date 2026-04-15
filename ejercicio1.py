#ejercicio 1 caja de kiosco
total_con_descuento = 0
total_sin_descuento = 0
promedio_por_producto = 0
descuento = 10
ahorro = 0

print("Bienvenido al kioscoo")

nombre = input("¿Cuál es tu nombre? ")
while not nombre.isalpha() or nombre == "":
    print("Por favor, introduce un nombre válido.")
    nombre = input("¿Cuál es tu nombre? ")

cantidad_productos = input("¿Cuántos productos vas a comprar? ")
while not cantidad_productos.isdigit() or int(cantidad_productos) <= 0:
    print("Por favor, introduce una cantidad válida.")
    cantidad_productos = input("¿Cuántos productos vas a comprar? ")
cantidad_productos = int(cantidad_productos)

for i in range(cantidad_productos):
    precio = input("¿Cual es el valor del producto? ")
    while not precio.isdigit() or float(precio) <=0:
        print("Valor incorrecto, ingres un precio correcto")
        precio = input("¿Cual es el valor del producto? ")
    precio = float(precio)
    
    tieneDescuento = input("¿El producto tiene descuento? Ingrese s/n ")
    while not tieneDescuento.isalpha() or (tieneDescuento.lower() != "s" and tieneDescuento.lower() != "n"):
        print("Ingrese s o n para indicar si tiene descuento...")
        tieneDescuento = input("¿El producto tiene descuento? Ingrese s/n ")
    
    if tieneDescuento.lower() == "s":
        # precio - (descuento / 100)
        ahorro = ahorro + (precio * (descuento / 100))
        precio = precio - (precio * (descuento / 100))
        total_con_descuento = total_con_descuento + precio
    else:
        total_sin_descuento = total_sin_descuento + precio


promedio_por_producto = float((total_con_descuento + total_sin_descuento) / cantidad_productos)

print(f"Total sin descuentos: {total_sin_descuento}")
print(f"Total con descuentos: {total_con_descuento}")
print(f"Ahorro total: {ahorro:.2f}")
print(f"Promedio por productos: {promedio_por_producto:.2f}")

# comentario para probar USO DE giu