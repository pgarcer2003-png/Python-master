def frecuencias_letras(cadena):
    frecuencias = {}
    for caracter in cadena:
        if caracter != " ":
            frecuencias[caracter] = frecuencias.get(caracter, 0) + 1
    return frecuencias