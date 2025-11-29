# Escribir una función empaquetar para una lista, donde epaquetar significa indicar
# la repetición de valores consecutivos mediante una tupla (valor, cantidad de repeticiones). Por
# ejemplo, empaquetar([1, 1, 1, 3, 5, 1, 1, 3, 3]) debe devolver [(1, 3), (3, 1), (5, 1)
# , (1, 2), (3, 2)].

def empaquetar(lista: list) -> list[tuple]:
    '''
    Devuelve una lista de tuplas de la forma (elemento, número de apariciones consecutivas) para cada elemento de
    la lista dada.
    '''
    if not lista:
        return []

    empaquetados = []
    desde = 0
    while desde < len(lista):
        apariciones = 1
        while desde + 1 <= len(lista) - 1 and lista[desde] == lista[desde+1]:
            apariciones += 1
            desde += 1
        empaquetados.append((lista[desde], apariciones))
        desde += 1

    return empaquetados
