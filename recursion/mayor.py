# Escribir una funcion recursiva que encuentre el mayor elemento de una lista.

def mayor(lista: list[any]) -> any:
    '''
    Devuelve el mayor elemento de la lista recibida.
    Pre: Los elementos de la lista deben ser "comparables".
    '''
    assert lista, "La lista recibida no debe ser vacía."
    if len(lista) == 1:
        return lista[0]
    return lista[0] if lista[0] >= mayor(lista[1:]) else mayor(lista[1:])

def mayor_v(lista: list[any]) -> any:
    '''
    Devuelve el mayor elemento de la lista recibida.
    Pre: Los elementos de la lista deben ser "comparables".
    '''
    assert lista, "La lista recibida no debe ser vacía."
    return _mayor_v(lista, len(lista)-1)

def _mayor_v(lista: list[any], hasta: int):
    '''
    Devuelve el mayor elemento de la lista recibida hasta "hasta".
    Pre: Los elementos de la lista deben ser "comparables".
    '''
    if hasta == 0:
        return lista[hasta]
    return lista[hasta] if lista[hasta] >= _mayor_v(lista, hasta-1) else _mayor_v(lista, hasta-1)
