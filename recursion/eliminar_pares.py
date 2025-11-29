# Realizar una función recursiva que elimine los números pares de una lista de Python que contiene únicamente números.

def eliminar_pares_in_place(numeros: list[int]) -> list[int]:
    '''
    Elimina los números pares de la lista original in-place.
    '''
    _eliminar_pares_in_place_hasta(numeros, len(numeros)-1)

def _eliminar_pares_in_place_hasta(numeros, hasta):
    '''
    Función auxiliar de la función "eliminar_pares_in_place"
    '''
    if hasta == -1:
        return 
    if es_par(numeros[hasta]):
        numeros.pop(hasta)
    _eliminar_pares_in_place_hasta(numeros, hasta-1) 


def eliminar_pares(numeros: list[int]) -> list[int]:
    '''
    Recibe una lista que contiene únicamente números enteros y devuelve una nueva lista que resulta de eliminar los números pares de la lista original.
    '''
    return _eliminar_pares_desde(numeros, [], 0)

def _eliminar_pares_desde(numeros: list[int], impares: list[int], desde: int) -> list[int]:
    '''
    Función auxiliar de la función "eliminar_pares".
    '''
    if desde == len(numeros):
        return impares
    if es_impar(numeros[desde]):
        impares.append(numeros[desde])
    return _eliminar_pares_desde(numeros, impares, desde+1)

def es_par(numero: int) -> bool:
    '''
    Indica si el número recibido es par.
    '''
    return not numero % 2

def es_impar(numero: int) -> bool:
    'Indica si el número recibido es impar.'
    return not es_par(numero)
