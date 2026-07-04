def primer_duplicado(lista):
    vistos = set()
    for x in lista:
        if x in vistos:
            return x
        vistos.add(x)
    return None