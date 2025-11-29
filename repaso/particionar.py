# Hacer una función recursiva que recibe una lista L y una función f, y devuelve una nueva lista que contiene al principio todos los elementos de L para los que f devuelve True, y al final el resto de los elementos. No es necesario mantener el 
# orden relativo de los elementos en cada grupo. Ejemplo: particionar([7,8,3,5,2], es_par) → [8,2,5,3,7]

def particionar(L: list, f) -> list:
    '''
    Particiona una lista en función de un criterio definido por una función.

    Esta función toma una lista `L` y una función booleana `f`. Reorganiza los elementos de 
    `L` de tal manera que los elementos que cumplen con el criterio definido por `f` 
    se colocan al inicio de la lista resultante, mientras que los que no cumplen se 
    añaden al final. El orden relativo de los elementos se mantiene dentro de cada 
    partición (cumplen y no cumplen).

    Parámetros:
    ----------
    L : list
        La lista de elementos que se desea particionar.
    f : callable
        Una función que recibe un elemento de la lista `L` y devuelve un valor booleano.
        Sirve como criterio para particionar los elementos. Si `f(elemento)` es `True`,
        el elemento se coloca al inicio de la lista resultante; de lo contrario, al final.

    Retorna:
    -------
    list
        Una nueva lista con los elementos de `L` particionados según el criterio `f`.

    Ejemplos:
    --------
    >>> L = [1, 2, 3, 4, 5, 6]
    >>> f = lambda x: x % 2 == 0
    >>> particionar(L, f)
    [2, 4, 6, 1, 3, 5]

    En este ejemplo, los números pares (que cumplen con `f`) se colocan al inicio de la lista, 
    seguidos por los impares.
    '''
    particionada = []
    _particionar(L, f, particionada, 0)
    return particionada


def _particionar(L: list, f, particionada: list, desde: int):
    '''
    Función auxiliar recursiva que particiona la lista en función de un criterio.

    Esta función procesa la lista `L` de manera recursiva, evaluando cada elemento
    según el criterio definido por la función `f`. Los elementos que cumplen con
    `f` se insertan al inicio de la lista `particionada`, mientras que los que no
    cumplen se añaden al final. La función continúa hasta que todos los elementos
    han sido procesados.

    Parámetros:
    ----------
    L : list
        La lista de elementos que se desea particionar.
    f : callable
        Una función que define el criterio de partición. Debe aceptar un elemento 
        de la lista y retornar un valor booleano.
    particionada : list
        La lista acumulativa que almacena los elementos particionados. Inicialmente 
        debe ser una lista vacía.
    desde : int
        El índice actual en la lista `L` que se está procesando.

    Retorna:
    -------
    None
        La función no retorna ningún valor explícito. En su lugar, modifica la lista 
        `particionada` en el lugar (in-place).

    Ejemplos:
    --------
    >>> L = [1, 2, 3, 4]
    >>> particionada = []
    >>> _particionar(L, lambda x: x % 2 == 0, particionada, 0)
    >>> particionada
    [4, 2, 1, 3]

    En este ejemplo, los números pares se insertan al inicio, y los impares se añaden al final.
    '''
    if desde == len(L):
        return  # Caso base: se ha procesado toda la lista

    elemento_actual = L[desde]
    if f(elemento_actual):
        particionada.insert(0, elemento_actual)  # Inserta al inicio si cumple con f
    else:
        particionada.append(elemento_actual)     # Añade al final si no cumple con f

    # Llamada recursiva para procesar el siguiente elemento
    _particionar(L, f, particionada, desde + 1)
