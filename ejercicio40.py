precio = float(input("Introduce el precio original: "))
cupon = input("¿Tienes un cupón de descuento? (si/no): ").lower()

if cupon == "si":
    descuento = float(input("Introduce el valor del cupón: "))
    if descuento > 0:
        precio -= descuento
        if precio < 0:
            precio = 0
    else:
        print("Cupón no válido")

print("Precio final:", precio)