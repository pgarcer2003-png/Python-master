try:
    a = float(input())
    b = float(input())
    resultado = a / b
except ValueError:
    print("Entrada no numérica")
except ZeroDivisionError:
    print("No se puede dividir por cero")
else:
    print("División exitosa:", resultado)