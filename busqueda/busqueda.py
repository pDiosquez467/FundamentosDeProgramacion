def busqueda_binaria(lista, elemento):
    """
    Recibe una lista ordenada y un elemento. Si el elemento se encuentra en la lista, devuelve su posición mediante búsqueda binaria. Si no se encuentra, lo agrega a la lista en la posición correcta y devuelve esa posición.
    """
    izq = 0
    der = len(lista) - 1

    while izq <= der:
        mid = izq + (der - izq) // 2
        if lista[mid] == elemento:
            return mid
        elif lista[mid] < elemento:
            izq = mid + 1
        else:
            der = mid -1
    lista.insert(izq, elemento)
    return izq
