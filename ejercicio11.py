try:
    edad = int(input())
    if edad < 0 or edad > 120:
        raise ValueError("Edad fuera de rango")
except ValueError:
    print("Entrada inválida")
else:
    print("Edad válida")