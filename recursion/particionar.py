# Hacer una función recursiva que recibe una lista L y una función f, y devuelve una nueva lista que contiene al principio todos los elementos de L para los que f devuelve True, y al final el resto de los elementos. No es necesario mantener el orden relativo de los elementos en cada grupo. Ejemplo: particionar([7,8,3,5,2], es_par) → [8,2,5,3,7]

def particionar(L: list, f) -> list:
    '''
    Divide una lista en dos sublistas basadas en una función de filtro.

    Ejemplo:
    >>> particionar([1, 2, 3, 4, 5], lambda x: x % 2 == 0)
    [2, 4, 1, 3, 5]
    '''
    return _particionar(L, f, [], [], 0)

def _particionar(L: list, f, primeros: list, segundos: list, desde: int) -> list:
    '''
    Función auxiliar que divide recursivamente una lista en dos sublistas basadas en una función de filtro.
    '''
    if desde == len(L):
        return primeros + segundos
    
    if f(L[desde]):
        primeros.append(L[desde])
    else:
        segundos.append(L[desde])

    return _particionar(L, f, primeros, segundos, desde+1)

print(particionar([7,8,3,5,2], lambda x: not x % 2))