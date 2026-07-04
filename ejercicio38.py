nota = int(input("Introduce la calificación: "))

if 0 <= nota <= 69:
    print("insuficiente")
elif 70 <= nota <= 79:
    print("bien")
elif 80 <= nota <= 89:
    print("muy bien")
elif 90 <= nota <= 100:
    print("excelente")
else:
    print("Calificación no válida")