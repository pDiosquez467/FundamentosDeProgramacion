def buscar_primera_aparicion(lista, elemento):
    '''
    Devuelve la primera aparición del elemento dado en la lista.
    Si no lo encuentra, devuelve -1.
    '''
    for pos, item in enumerate(lista):
        if item == elemento:
            return pos
    return -1

def buscar_apariciones(lista, elemento):
    '''COMPLETAR DOCUMENTACION'''
    apariciones = []
    desde = 0
    while True:
        pos = buscar_primera_aparicion(lista[desde:], elemento)
        if pos == -1:
            return apariciones
        apariciones.append(pos+desde)
        desde += pos + 1

L = [1, 8, 5, 4, 8, 3, 2, 8]
print(buscar_apariciones(L, 8))