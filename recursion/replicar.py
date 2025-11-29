# Escribir una función recursiva para replicar los elementos de una lista una can-
# tidad n de veces. Por ejemplo:

# replicar([1, 3, 3, 7], 2) -> ([1, 1, 3, 3, 3, 3, 7, 7])

# def replicar(elementos: list[any], n: int) -> list[any]:
#     '''
#     Devuelve una lista con los elementos de la lista recibida replicados "n" veces.
#     Pre: El número recibido debe ser mayor o igual a cero.
#     '''
#     if not elementos:
#         return []
#     return [elementos[0]] * n + replicar(elementos[1:], n)


# def replicar_v(elementos: list[any], n: int) -> list[any]:
#     '''
#     Devuelve una lista con los elementos de la lista recibida replicados "n" veces.
#     Pre: El número recibido debe ser mayor o igual a cero.
#     '''
#     if not elementos:
#         return []
#     return _replicar_v(elementos, n, 0)

# def _replicar_v(elementos: list[any], n: int, desde: int) -> list[any]:
#     '''
#     Devuelve una lista con los elementos de la lista recibida replicados "n" veces desde "desde".
#     Pre: 
#     El número recibido "n" debe ser mayor o igual a cero.
#     Debe ser 0 <= "desde" < len("elementos")
#     '''
#     if desde == len(elementos):
#         return []
#     return [elementos[desde]] * n + _replicar_v(elementos, n, desde+1)


def replicar(arr, n):
    ''' 
    Toma una lista de elementos (arr) y un número entero (n),
    y devuelve una nueva lista donde cada elemento de arr
    se repite n veces.

    Retorna:
    Una lista con los elementos de arr, cada uno replicado n veces.
    '''
    return replicar_desde(arr, [], n, 0)

def replicar_desde(arr, replicados, n, desde):
    ''' 
    Función auxiliar que replica los elementos de arr desde un índice específico.

    Retorna:
    La lista replicados con los elementos replicados hasta el índice actual.
    '''
    if desde == len(arr):
        return replicados
    agregar_n_veces(replicados, arr[desde], n)
    return replicar_desde(arr, replicados, n, desde + 1)

def agregar_n_veces(arr, elem, n):
    '''
    Agrega un elemento (elem) a la lista arr n veces.

    Retorna:
    Ninguno; modifica arr en su lugar.
    '''
    if n == 0:
        return  
    arr.append(elem)
    agregar_n_veces(arr, elem, n - 1)
