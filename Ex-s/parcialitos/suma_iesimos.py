def suma_iesimos(primer_lista, segunda_lista) -> list:
    '''
    Devuelve una lista donde cada i-ésimo elemento es la suma de los i-ésimos elementos de las listas de entrada.
    La longitud de la lista resultante es igual a la longitud de la lista más corta.
    '''
    return _suma_iesimos(primer_lista, segunda_lista, 0)

def _suma_iesimos(primer_lista, segunda_lista, desde):
    '''
    Función recursiva auxiliar que suma los elementos de las dos listas a partir del índice 'desde'.
    '''
    if desde == len(primer_lista) or desde == len(segunda_lista):
        return []
    return [primer_lista[desde] + segunda_lista[desde]] + _suma_iesimos(primer_lista, segunda_lista, desde + 1)
