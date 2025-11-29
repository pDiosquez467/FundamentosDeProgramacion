# Escribir una función recursiva que reciba una lista de enteros y devuelva una nueva donde cada k-ésimo elemento representa el producto entre todos los elementos entre las posiciones 0 y k de la lista original. Por ejemplo, para [3, 4, 2, 1, 0, 6], debe devolverse [3, 12, 24, 24, 0, 0]. El primer elemento queda en 3, el segundo es 3 * 4, el tercero es 3 * 4 * 2, y así sucesivamente.

def producto_acumulado(numeros: list[int]) -> list[int]:
    '''
    Calcula el producto acumulado de una lista de enteros.

    Esta función recibe una lista de enteros y devuelve una nueva lista
    donde cada k-ésimo elemento representa el producto de todos los
    elementos desde la posición 0 hasta la posición k de la lista original.
    '''
    return _producto_acumulado_hasta(numeros, [], len(numeros)-1)

def _producto_acumulado_hasta(numeros, acumulados, hasta):
    '''
    Función auxiliar recursiva que calcula el producto acumulado
    hasta la posición especificada.
    '''
    if hasta == -1:
        return acumulados
    prod = producto_hasta(numeros, hasta)
    acumulados.insert(0, prod)
    return _producto_acumulado_hasta(numeros, acumulados, hasta-1)
    
def producto_hasta(numeros, hasta):
    '''
    Calcula el producto de los elementos de la lista hasta la posición especificada.
    '''
    return _producto_hasta_desde(numeros, hasta, 0)

def _producto_hasta_desde(numeros, hasta, desde):
    '''
    Función auxiliar recursiva que calcula el producto de los elementos
    desde una posición inicial hasta una posición final.
    '''
    if desde > hasta:
        return 1
    prod_acumulado = _producto_hasta_desde(numeros, hasta, desde+1)
    return numeros[desde] * prod_acumulado
