# Realizar una función recursiva que reciba una lista de Python de números y devuelva una nueva lista eliminando los dígitos que son sucedidos por un número primo, devolviendo una lista igual a la recibida por parámetro pero sin los dígitos que cumplan la condición especificada. Nota: la función es_primo() ya se encuentra implementada.

# Ejemplo: eliminar_sucedidos_primo([4,7,6,11,13]) → [7,13]

def eliminar_sucedidos_primo(numeros: list) -> list:
    '''
    Elimina los números que son seguidos por un número primo en una lista.
    '''
    lista = []
    _eliminar_sucedidos_primo_desde(numeros, lista, 0)
    return lista


def _eliminar_sucedidos_primo_desde(numeros: list, sucedidos: list, desde: int) -> None:
    '''
    Función auxiliar recursiva para eliminar números seguidos por un número primo.

    Esta función procesa la lista `numeros` de manera recursiva, comenzando desde
    el índice `desde`. Si el número en la posición `desde` es seguido por un número primo,
    no lo añade a la lista `sucedidos`. Si no, lo añade a la lista `sucedidos`.
    El último número de la lista siempre se añade, ya que no tiene un sucesor.

    Parámetros:
    ----------
    numeros : list
        La lista de números enteros que se está procesando.
    sucedidos : list
        La lista acumulativa que almacena los números que no son seguidos por un número primo.
    desde : int
        El índice actual en la lista `numeros` que se está evaluando.

    Retorna:
    -------
    None
        La función no retorna ningún valor. Modifica la lista `sucedidos` en el lugar.
    
    Ejemplos:
    --------
    >>> lista_resultante = []
    >>> _eliminar_sucedidos_primo_desde([4, 7, 6, 11, 13], lista_resultante, 0)
    >>> lista_resultante
    [7, 13]
    
    >>> lista_resultante = []
    >>> _eliminar_sucedidos_primo_desde([2, 3, 5, 7, 11], lista_resultante, 0)
    >>> lista_resultante
    [11]
    '''
    if desde == len(numeros) - 1:
        sucedidos.append(numeros[-1])
        return

    if not es_primo(numeros[desde + 1]):
        sucedidos.append(numeros[desde])

    _eliminar_sucedidos_primo_desde(numeros, sucedidos, desde + 1)


def es_primo(n: int) -> bool:
    '''
    Indica si el número dado es primo.
    '''
    return n > 1 and not tiene_divisores_propios(n)

def tiene_divisores_propios(n: int) -> bool:
    '''
    Indica si el número dado tiene divisores propios.
    '''
    return tiene_divisores_propios_desde(n, 2)

def tiene_divisores_propios_desde(n, desde):
    '''
    Función auxiliar de "tiene_divisores_propios"
    '''
    if desde == n:
        return False 
    return not n % desde or tiene_divisores_propios_desde(n, desde+1)