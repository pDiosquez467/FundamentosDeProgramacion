# Escribir una función que dada una práctica y una lista de alumnos y su práctica asignada, devuelva todos los nombres de los alumnos asignados a la práctica recibido. Ejemplo: Dada la práctica "Grace" y los alumnos: [(103456, "Juan", "Pérez", "Grace"), (103333, "Marta", "López", "Bárbara"), (103692, "Diana", "Rodríguez", "Grace"), (99264, "Pepito", "Martínez", "Alan")]

# Debe devolver: ["Juan Pérez", "Diana Rodríguez"]

def obtener_alumnos_practica(practica: str, alumnos: list[tuple]) -> list[str]:
    '''
    Recibe el nombre de una práctica y una lista de alumnos con su práctica asignada, devuelve todos los nombres de los alumnos asignados a la práctica recibida.
    '''
    return [f'{nombre} {apellido}' for _, nombre, apellido, pract_asignada in alumnos if pract_asignada == practica]

alumnos = [(103456, "Juan", "Pérez", "Grace"), (103333, "Marta", "López", "Bárbara"), (103692, "Diana", "Rodríguez", "Grace"), (99264, "Pepito", "Martínez", "Alan")]

print(obtener_alumnos_practica('Grace', alumnos))
