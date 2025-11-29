# Dadas dos listas ordenadas de números, implementar una función que reciba estas dos listas y devuelva una nueva lista
# que tenga los elementos de ambas listas ordenados. El tiempo de ejecución de la función debe ser lineal (proporcional
# a la cantidad total de elementos de las dos listas). b. ¿En qué famoso algoritmo de ordenamiento se utiliza el algoritmo
# del punto anterior?

# Este enfoque se utiliza en el algoritmo de merge sort. Merge sort es un algoritmo de ordenación basado en el enfoque de
# "divide y vencerás", y el paso de combinar las dos listas ordenadas (lo que se muestra en la función merge_listas) es un
# paso clave en este algoritmo. Merge sort tiene una complejidad de O(nlog⁡n)O(nlogn), y su eficiencia en el paso de 
# combinación se debe al hecho de que se puede realizar en tiempo lineal O(n)O(n).

def merge(L1: list, L2: list):
    '''
    Recibe dos listas ordenadas y devuelve una nueva lista con todos sus elementos ordenados.
    '''
    i = j = 0
    res = []
    while i < len(L1) and j < len(L2):
        if L1[i] <= L2[j]:
            res.append(L1[i])
            i += 1
        else:
            res.append(L2[j])
            j += 1
    
    while i < len(L1):
        res.append(L1[i])
        i += 1

    while j < len(L2):
        res.append(L2[j])
        j += 1
    
    return res 
