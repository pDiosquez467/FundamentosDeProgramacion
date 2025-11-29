def insercion(lista):
    '''
    Ordena una lista de elementos en orden ascendente utilizando el algoritmo de ordenación
    por inserción.
    '''
    for i in range(1, len(lista)):
        if lista[i] < lista[i-1]:
            reubicar(lista, i)
        print("DEBUG: ", lista)

def reubicar(lista: list, i: int):
    '''
    Reubica un elemento en su posición correcta dentro de la lista, hacia la izquierda, 
    si es necesario.
    '''
    while True:
        if i == 0 or lista[i] >= lista[i-1]:
            return
        lista[i-1], lista[i] = lista[i], lista[i-1]
        i -= 1
     