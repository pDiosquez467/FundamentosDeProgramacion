def buscar_primera_aparicion(lista, elemento):
    '''
    Busca la primera aparición del elemento recibido en la lista dada y devuelve su posición. 
    Si el elemento no se encuentra en la lista, devuelve el -1. 
    '''
    for indice, valor in enumerate(lista):
        if valor == elemento:
            return indice
    return -1


def buscar_apariciones(lista, elemento):
    '''
    Busca todos los elementos que coincidan con el pasado por parámetro y devuelve una lista con las posiciones.
    '''
    apariciones = []
    desde = 0
    while True:
        pos = buscar_primera_aparicion(lista[desde:], elemento)
        if pos == -1:
            return apariciones
        apariciones.append(desde + pos)
        desde += pos + 1
