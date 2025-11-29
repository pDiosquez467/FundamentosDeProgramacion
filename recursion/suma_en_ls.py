# Escribir una función recursiva que dadas dos listas de enteros devuelva una nueva lista donde cada i-ésimo elemento representa la suma de los i-ésimos elementos de cada lista. Si no cuentan con la misma cantidad de elementos, la lista resultante deberá tener la misma cantidad de elementos que la menor de las listas. Por ejemplo, para las listas [3, 4, 1, 0, 4] y [0, 2, 7] debe devolverse [3, 6, 8]

def suma(numeros1, numeros2) -> list[int]:
    '''
    Dadas dos listas de enteros devuelve una nueva lista donde cada i-ésimo elemento representa la suma de los i-ésimos elementos de cada lista.
    '''
    return _suma_desde(numeros1, numeros2, 0, [])

def _suma_desde(numeros1, numeros2, desde, suma):
    '''
    Función auxiliar para la función "suma".
    '''
    if desde == len(numeros1) or desde == len(numeros2):
        return suma

    suma.append(numeros1[desde] + numeros2[desde])
    return _suma_desde(numeros1, numeros2, desde+1, suma) 
