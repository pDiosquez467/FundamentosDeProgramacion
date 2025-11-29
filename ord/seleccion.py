def seleccion(lista):
    '''
    Ordena una lista de elementos según el método de selección.
    PRE:
        - Los elementos de la lista deben ser comparables.
    POST:
        - La lista está ordenada.
    '''
    n = len(lista) - 1
    while n > 0:
        p = buscar_max(lista, 0, n)
        lista[n], lista[p] = lista[p], lista[n]
        print("DEBUG: ", p, n, lista)
        n -= 1

def buscar_max(lista: list, a: int , b: int):
    '''
    Devuelve la posición del máximo elemento en un segmento de lista de elementos comparables.
    PRE: 
        - La lista no debe ser vacía.
        - a y b son las posiciones inicial y final del segmento respectivamente.
    '''
    pos_max = a
    for i in range(a+1, b+1):
        if lista[i] > lista[pos_max]:
            pos_max = i
    return pos_max