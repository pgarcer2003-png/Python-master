from functools import reduce

def producto_total(lista):
    return reduce(lambda x, y: x * y, lista)