def map(funcion, elementos: list) -> list:
    '''
    Devuelve la lista que resulta de aplicar la función recibida a los elementos de la lista recibida.
    '''
    return [funcion(elemento) for elemento in elementos]

def map_v(f, elementos: list) -> list:
    'Devuelve la lista que resulta de aplicar la función recibida a los elementos de la lista recibida.'
    if not elementos:
        return []
    return [f(elementos[0])] + map_v(f, elementos[1:])
