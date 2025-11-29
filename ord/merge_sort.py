def mergesort(lista: list):
    '''
    Ordena la lista dada mediante el método de merge sort.
    PRE: La lista debe contener elementos comparables.
    
    Devuelve una lista ordenada.
    '''
    if len(lista) <= 1:
        return lista

    medio = len(lista) // 2
    izq = mergesort(lista[:medio])
    der = mergesort(lista[medio:])

    return merge(izq, der)

def merge(L1, L2):
    '''
    Intercala los elementos de la L1 y L2 de forma ordenada.
    PRE: Las listas dadas deben estar ordenadas.
    
    Devuelve una lista con los elementos de L1 y L2 ordenados intercaladamente.
    '''
    mergeados = []
    s = e = 0
    while s < len(L1) and e < len(L2):
        if(L1[s] <= L2[e]):
            mergeados.append(L1[s])
            s += 1
        else:
            mergeados.append(L2[e])
            e += 1
    
    mergeados += L1[s:]
    mergeados += L2[e:]
    
    return mergeados