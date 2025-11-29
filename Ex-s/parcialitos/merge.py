# Implementar la función merge en forma recursiva. La función recibe dos listas ordenadas y devuelve una lista con los elementos intercalados ordenadamente.

# Ejemplo:

# >>> merge([1, 2, 3, 4, 7], [5, 6])
# [1, 2, 3, 4, 5, 6, 7]

def merge(lista1, lista2) -> list:
    '''
    Recibe dos listas ordenadas y devuelve una lista con los elementos intercalados ordenadamente.
    '''
    return _merge(lista1, lista2, [], 0, 0)

def _merge(lista1, lista2, mergeados: list, s: int, e: int) -> list:
    '''
    Mezcla dos listas ordenadas en una lista ordenada combinada recursivamente.    
    '''
    if s == len(lista1):
        return mergeados + lista2[e:]
    if e == len(lista2):
        return mergeados + lista1[s:]
    
    if lista1[s] <= lista2[e]:
        mergeados.append(lista1[s])
        return _merge(lista1, lista2, mergeados, s+1, e)
    mergeados.append(lista2[e])
    return _merge(lista1, lista2, mergeados, s, e+1)

print(merge([1, 7], [2, 5, 9]))