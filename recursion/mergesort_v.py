def mergesort(L: list) -> list:
    """
    Ordena una lista de elementos comparables en orden ascendente 
    utilizando el algoritmo de Merge Sort.

    Args:
        L (list): La lista de elementos a ordenar.

    Returns:
        list: Una nueva lista con los elementos ordenados de menor a mayor.
    """
    if len(L) <= 1:
        return L
    
    med = len(L) // 2

    izq = L[:med]
    der = L[med:]

    izq = mergesort(izq)
    der = mergesort(der)

    return merge(izq, der)

def merge(L1: list, L2: list) -> list:
    """
    Fusiona dos listas ordenadas en una única lista ordenada.

    Pre:
        Las listas dadas deben estar ordenadas de menor a mayor.

    Returns:
        list: Una nueva lista que contiene todos los elementos de L1 y L2,
        ordenados en orden ascendente.
    """
    i, j = 0, 0
    R = []

    while i < len(L1) and j < len(L2):
        if L1[i] < L2[j]:
            R.append(L1[i])
            i += 1
        else:
            R.append(L2[j])
            j += 1

    R += L1[i:]
    R += L2[j:]

    return R