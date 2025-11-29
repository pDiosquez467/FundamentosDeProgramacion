# Implementar la función merge que recibe dos listas ordenadas y devuelve una lista con los elementos intercalados ordenadamente.

def merge(lista1, lista2) -> list:
    '''
    Recibe dos listas ordenadas de elementos comparables y devuelve una nueva lista con los elementos intercalados
    ordenadamente.
    '''
    s, e = 0, 0
    intercalados = []
    while s < len(lista1) and e < len(lista2):
        if lista1[s] <= lista2[e]:
            intercalados.append(lista1[s])
            s += 1
        else:
            intercalados.append(lista2[e])
            e += 1

    intercalados += lista1[s:]
    intercalados += lista2[e:]

    return intercalados
