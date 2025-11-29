def menor(lista: list[any]) -> any:
    '''
    Devuelve el menor elemento de la lista dada.
    Pre:
    La lista dada no debe ser vacía.
    Los elementos deben ser comparables.
    '''
    assert lista, 'No se puede encontrar el menor elemento de una lista vacía'

    if len(lista) == 1:
        return lista[0]
    
    mid = len(lista) // 2
    menor_izq = menor(lista[:mid])
    menor_der = menor(lista[mid:])
    return menor_entre(menor_izq, menor_der)

def menor_entre(primer_elemento, segundo_elemento):
    '''
    Recibe dos elementos comparables y devuelve el menor.
    '''
    return primer_elemento if primer_elemento <= segundo_elemento else segundo_elemento
