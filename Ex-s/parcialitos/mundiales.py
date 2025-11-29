# a. Escribir una función que dada una lista de tuplas, con el el año en el que se disputó un mundial de fútbol y el equipo campeón de ese año, devuelva un diccionario con la cantidad de mundiales ganados por cada equipo. Un ejemplo de la lista de tuplas: [(1930, 'Uruguay'), (1934, 'Italia'), (1938, 'Italia'), ...] b. Escribir otra función que reciba el diccionario generado en el punto anterior y devuelva una lista con el/los paises que ganaron más mundiales.

# a.

def cant_mundiales(mundiales: list[tuple]) -> dict:
    '''
    Recibe una lista de tuplas con el año en que se disputó un mundial y el equipo campeón de ese año, y devuelve
    un diccionario con la cantidad de mundiales ganados por cada equipo.
    '''
    ganadores = {}
    for _, pais in mundiales:
        ganadores[pais] = ganadores.get(pais, 0) + 1
    return ganadores 

# b.

def maximos_ganadores(ganadores: dict) -> list[str]:
    '''
    Reciba un diccionario generado por la función del punto anterior y devuelve una lista con el/los paises que ganaron más mundiales.
    '''
    # max_ganadores = []
    # max_cant = 0
    # for pais, cant in ganadores.items():
    #     if cant > max_cant:
    #         max_ganadores = [pais]
    #         max_cant = cant
    #     elif cant == max_cant:
    #         max_ganadores.append(pais)

    # return max_ganadores

    if not ganadores:
        return []
    
    max_cant = max(ganadores.values())
    return [pais for pais, cant in ganadores.items() if cant == max_cant]
