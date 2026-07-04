class ListaVaciaError(Exception):
    pass

def promedio(lista):
    try:
        if len(lista) == 0:
            raise ListaVaciaError("La lista está vacía")
        return sum(lista) / len(lista)
    except ListaVaciaError as e:
        return str(e)