from functools import reduce

def concatenar_palabras(lista):
    return reduce(lambda x, y: x + y, lista)