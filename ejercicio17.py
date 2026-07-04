from functools import reduce

def lista_a_numero(digitos):
    return reduce(lambda acc, d: acc * 10 + d, digitos)