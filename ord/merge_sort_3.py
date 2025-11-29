def merge_sort_3(lista: list):
    """
    Ordena una lista de elementos en orden ascendente utilizando un algoritmo de 
    ordenación por mezcla que divide la lista en tres partes.
    """
    if len(lista) <= 1:
        return lista
    
    tercio = len(lista) // 3
    dos_tercios = 2 * tercio

    primera = merge_sort_3(lista[:tercio])
    segunda = merge_sort_3(lista[tercio:dos_tercios])
    tercera = merge_sort_3(lista[dos_tercios:])
    return merge(primera, segunda, tercera)


def merge(lista_1, lista_2, lista_3):
    """
    Combina tres listas ordenadas en una sola lista ordenada.
    """
    resultado = []
    i, j, k = 0, 0, 0  

    while i < len(lista_1) and j < len(lista_2) and k < len(lista_3):
        if lista_1[i] <= lista_2[j] and lista_1[i] <= lista_3[k]:
            resultado.append(lista_1[i])
            i += 1
        elif lista_2[j] <= lista_1[i] and lista_2[j] <= lista_3[k]:
            resultado.append(lista_2[j])
            j += 1
        else:
            resultado.append(lista_3[k])
            k += 1

    while i < len(lista_1) and j < len(lista_2):
        if lista_1[i] <= lista_2[j]:
            resultado.append(lista_1[i])
            i += 1
        else:
            resultado.append(lista_2[j])
            j += 1

    while i < len(lista_1) and k < len(lista_3):
        if lista_1[i] <= lista_3[k]:
            resultado.append(lista_1[i])
            i += 1
        else:
            resultado.append(lista_3[k])
            k += 1

    while j < len(lista_2) and k < len(lista_3):
        if lista_2[j] <= lista_3[k]:
            resultado.append(lista_2[j])
            j += 1
        else:
            resultado.append(lista_3[k])
            k += 1

    resultado.extend(lista_1[i:])
    resultado.extend(lista_2[j:])
    resultado.extend(lista_3[k:])

    return resultado