# Se tiene un diccionario donde cada clave es el título de una canción (cadena), y
# cada valor la duración de la canción (en segundos). Se tiene asimismo otro diccionario
# donde cada clave es el título de una lista de reproducción (cadena), y cada valor una
# lista con títulos de canción que la componen.

# Se pide implementar una función que reciba como parámetros ambos diccionarios, y devuelva en forma
# de diccionario las duraciones de cada lista de reproducción.

# (El diccionario devuelto debe tener como
# claves los títulos de lista, y como valor la duración en segundos.)

def obtener_duracion_listas(canciones: dict, listas_reproduccion: dict) -> dict:
    '''
    Recibe dos diccionarios, uno con títulos de canciones y sus duraciones, y otro con listas de reproducción y sus cancionesy devuelve un diccionario con las duraciones totales de cada lista de reproducción.
    '''
    dicc = {}
    for lista, titulos in listas_reproduccion.items():
        duracion_lista = 0
        for cancion in titulos:
            duracion_lista += canciones.get(cancion, 0)
        dicc[lista] = duracion_lista
    return dicc