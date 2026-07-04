hora = int(input("Introduce la hora (0-23): "))

if 6 <= hora < 12:
    print("Es de día")
elif 12 <= hora < 20:
    print("Es de tarde")
else:
    print("Es de noche")