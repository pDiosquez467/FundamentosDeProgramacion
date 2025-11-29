# Implementar el algoritmo de búsqueda binaria de manera recursiva.

def busqueda_binaria(lista: list, target) -> int:
    '''
    Recibe una lista y un elemento y devuelve la posición de este último en la lista dada. En caso de no encontrarlo, devuelve -1.
    '''
    return _busqueda_binaria(lista, target, 0, len(lista)-1)

def _busqueda_binaria(lista: list, target, desde: int, hasta: int) -> int:
    '''
    Recibe una lista y un elemento y devuelve la posición de este último en la lista dada, tomando como rango de 
    búsqueda el intervalo ["desde", "hasta"]. En caso de no encontrarlo, devuelve -1.
    '''
    if desde > hasta:
        return -1
    mid = desde + (hasta-desde) // 2
    if lista[mid] == target:
        return mid
    if lista[mid] < target:
        return _busqueda_binaria(lista, target, mid+1, hasta)
    return _busqueda_binaria(lista, target, desde, mid-1)
