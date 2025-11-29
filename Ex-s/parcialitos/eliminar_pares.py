# Realizar una función recursiva que elimine los números pares de una lista de Python que contiene únicamente números.

"""
def eliminar_pares(numeros: list[int]) -> list[int]:
    '''
    Recibe una lista de números y devuelve una nueva lista que resulta de eliminar los números pares de la lista dada.
    '''
    return _eliminar_pares_desde(numeros, 0)

def _eliminar_pares_desde(numeros: list[int], desde: int) -> list[int]:
    '''
    Recibe una lista de números y devuelve una nueva lista que resulta de eliminar los números pares de la lista dada,
    desde la posición "desde".
    '''
    if desde == len(numeros):
        return []
    lista_sin_pares = _eliminar_pares_desde(numeros, desde+1)
    if not numeros[desde] % 2:
        return lista_sin_pares
    return [numeros[desde]] + lista_sin_pares

# Alternativa: 

def eliminar_pares(numeros: list[int]) -> list[int]:
    return _eliminar_pares(numeros, 0, [])

def _eliminar_pares(numeros, desde, impares):
    if desde == len(numeros):
        return impares
    if numeros[desde] % 2:
        impares.append(numeros[desde])
    return _eliminar_pares(numeros, desde+1, impares)
"""

def eliminar_pares(numeros) -> None:
    '''
    Recibe una lista de números y elimina de la misma los números pares.
    '''
    _eliminar_pares_hasta(numeros, len(numeros)-1)
    
def _eliminar_pares_hasta(numeros, hasta):
    '''
    Recibe una lista de números y elimina de la misma los números pares hasta la posición "hasta".
    '''
    if hasta == -1:
        return
    if not numeros[hasta] % 2:
        numeros.pop(hasta)
    _eliminar_pares_hasta(numeros, hasta-1)
