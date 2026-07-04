def buscar_empleado(nombre, empleados):
    for empleado in empleados:
        if empleado["nombre"] == nombre:
            return empleado["puesto"]
    return "La persona no trabaja aquí"