def contar_palabras(texto):
    resultado = {}
    for palabra in texto.split():
        resultado[palabra] = resultado.get(palabra, 0) + 1
    return resultado

def reemplazar_palabras(texto, palabra_original, palabra_nueva):
    return texto.replace(palabra_original, palabra_nueva)

def eliminar_palabra(texto, palabra):
    return " ".join([p for p in texto.split() if p != palabra])

def procesar_texto(texto, opcion, *args):
    if opcion == "contar":
        return contar_palabras(texto)
    elif opcion == "reemplazar":
        return reemplazar_palabras(texto, *args)
    elif opcion == "eliminar":
        return eliminar_palabra(texto, *args)
    else:
        raise ValueError("Opción no válida")

texto = "hola mundo hola python"

print(procesar_texto(texto, "contar"))
print(procesar_texto(texto, "reemplazar", "hola", "adios"))
print(procesar_texto(texto, "eliminar", "hola"))