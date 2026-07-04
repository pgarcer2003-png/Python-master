def tuplas_a_strings(lista_tuplas):
    return list(map(lambda t: ''.join(map(str, t)), lista_tuplas))