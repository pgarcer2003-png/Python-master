def buscar_nombre():
    nombres = input("Introduce los nombres separados por comas: ").split(",")
    nombres = [nombre.strip() for nombre in nombres]
    nombre = input("Nombre a buscar: ").strip()
    if nombre in nombres:
        print("Nombre encontrado")
    else:
        raise Exception("Nombre no encontrado")