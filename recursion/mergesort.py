def mergesort(lista: list) -> list:
    '''
    Recibe una lista de elementos comparables y la ordena de menor a mayor.
    '''
    if not lista:
        return []
    
    mid = len(lista) // 2

    izq = mergesort(lista[:mid])
    der = mergesort(lista[mid:])

    return merge(izq, der)

def merge(lista1: list, lista2: list) -> list:
    '''
    Recibe dos listas ordenadas y devuelve una única lista con los elementos 
    de ambas listas juntos ordenados de menor a mayor.
    '''
    mergeados = []
    _merge(lista1, lista2, mergeados, 0, 0)
    return mergeados

def _merge(lista1: list, lista2: list, mergeados: list, s: int, e: int):
    '''
    Función auxiliar para fusionar dos listas ordenadas.
    '''
    if s == len(lista1) or e == len(lista2):
        mergeados.extend(lista1[s:])
        mergeados.extend(lista2[e:])
        return 
    
    if lista1[s] <= lista2[e]:
        mergeados.append(lista1[s])
        _merge(lista1, lista2, mergeados, s + 1, e)
    else:
        mergeados.append(lista2[e])
        _merge(lista1, lista2, mergeados, s, e + 1)