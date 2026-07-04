def es_anagrama(palabra1, palabra2):
    return sorted(palabra1.lower()) == sorted(palabra2.lower()) and palabra1.lower() != palabra2.lower()