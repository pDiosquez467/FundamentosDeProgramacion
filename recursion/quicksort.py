
def quicksort(L: list) -> list:
    """
    Ordena una lista de elementos comparables en orden ascendente 
    utilizando el algoritmo de Quick Sort.
    """
    if len(L) <= 1:
        return L

    menores, pivot, mayores = particionar(L)

    return quicksort(menores) + [pivot] + quicksort(mayores)

def particionar(L: list) -> tuple:
    """
    Particiona una lista en tres partes: elementos menores al pivote, 
    el pivote y elementos mayores al pivote.
    """
    pivot = L[0]
    menores, mayores = [], []

    for x in L[1:]:
        if x < pivot:
            menores.append(x)
        else:
            mayores.append(x)

    return menores, pivot, mayores
