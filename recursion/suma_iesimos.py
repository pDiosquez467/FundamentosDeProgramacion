# Escribir una función recursiva que dadas dos listas de enteros devuelva una nueva lista donde cada i-ésimo elemento representa la suma de los i-ésimos elementos de cada lista. Si no cuentan con la misma cantidad de elementos, la lista resultante deberá tener la misma cantidad de elementos que la menor de las listas. Por ejemplo, para las listas [3, 4, 1, 0, 4] y [0, 2, 7] debe devolverse [3, 6, 8]

def suma_elementos_iguales_posiciones(lista1, lista2):
    """
    Suma los elementos en las mismas posiciones de dos listas.

    Ejemplo:
    >>> suma_elementos_iguales_posiciones([3, 4, 1, 0, 4], [0, 2, 7])
    [3, 6, 8]
    """
    return suma_elementos_desde(lista1, lista2, 0, [])

def suma_elementos_desde(lista1, lista2, indice, suma_acumulada):
    """
    Función auxiliar recursiva para sumar elementos de las listas desde un índice dado.

    Retorna:
    List[int]: Una lista con la suma de los elementos en las mismas posiciones 
               de las listas de entrada hasta el índice especificado.
    """
    if indice >= len(lista1) or indice >= len(lista2):
        return suma_acumulada
    suma_acumulada.append(lista1[indice] + lista2[indice])
    return suma_elementos_desde(lista1, lista2, indice + 1, suma_acumulada)


if __name__ == "__main__":
    resultado = suma_elementos_iguales_posiciones([3, 4, 1, 0, 4], [0, 2, 7])
    print(resultado)  # Debería imprimir [3, 6, 8]