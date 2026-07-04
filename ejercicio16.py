def palabras_largas(texto, n):
    return list(filter(lambda palabra: len(palabra) > n, texto.split()))