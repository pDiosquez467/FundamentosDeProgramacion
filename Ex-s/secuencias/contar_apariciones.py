def contar_apariciones(lista,elemento):
    '''
    Devuelve la cantidad de apariciones del elemento dado en la lista dada.
    '''
    if not lista:
        return 0
    apariciones_en_resto = contar_apariciones(lista[1:], elemento)
    return 1 + apariciones_en_resto if lista[0] == elemento else apariciones_en_resto

def contar_apariciones_v(lista: list,elemento: any):
    '''
    Devuelve la cantidad de apariciones del elemento dado en la lista dada.
    '''
    d = {}
    for item in lista:
        if item == elemento:
            d[elemento] = d.get(elemento, 0) + 1
    return d[elemento]
