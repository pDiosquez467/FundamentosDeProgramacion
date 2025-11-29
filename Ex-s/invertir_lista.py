
def invertir(lista: list[any]) -> list[any]:
    '''
    Devuelve una nueva lista cuyo contenido es igual al de la lista recibida pero invertido.
    '''
    return [lista[i] for i in range(len(lista)-1, -1, -1)]

# def invertida(lista: list[any]) -> None:
#     '''
#     Invierte los elementos de la lista dada.
#     '''
#     for i in range(len(lista)):
#         lista.insert(i, lista.pop())

def invertida(lista: list[any]) -> None:
    '''
    Invierte los elementos de la lista dada.
    '''
    _invertida(lista, 0, len(lista)-1)

def _invertida(lista: list[any], izq: int, der: int) -> None:
    '''
    Invierte los elementos de la lista dada desde "desde" hasta "hasta".
    Pre: 0 <= "desde", "hasta" <= len(lista)-1
    '''
    while izq < der:
        lista[izq], lista[der] = lista[der], lista[izq]
        izq += 1
        der -= 1
