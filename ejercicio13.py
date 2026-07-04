def mayus_minus(caracteres):
    return list(map(lambda c: (c.upper(), c.lower()), set(caracteres)))