from functools import reduce

def diferencia_total(lista):
    return reduce(lambda x, y: x - y, lista)