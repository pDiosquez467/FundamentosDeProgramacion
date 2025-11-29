def busqueda_binaria(lista, elemento):
    """
    Devuelve la posición del elemento dado en la lista dada. Si no lo encuentra, debe agregarlo a la lista en la posición correcta y devolver esa nueva posición.
    Pre: 
    >> La lista debe estar ordenada.
    """
    return _busqueda_binaria(lista, elemento, 0, len(lista)-1)

def _busqueda_binaria(lista, elemento, desde, hasta):
    """
    Realiza una búsqueda binaria en una lista ordenada e inserta el elemento si no se encuentra, devolviendo su posición.
    Pre: 
    >> La lista debe estar ordenada.
    """
    if desde > hasta:
        lista.insert(desde, elemento)
        return desde
    mid = desde + (hasta-desde) // 2
    if lista[mid] == elemento:
        return mid
    elif lista[mid] > elemento:
        return _busqueda_binaria(lista, elemento, desde, mid-1)
    return _busqueda_binaria(lista, elemento, mid+1, hasta)
