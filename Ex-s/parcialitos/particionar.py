# Hacer una función recursiva que recibe una lista L y una función f, y devuelve una nueva lista que contiene al principio todos los elementos de L para los que f devuelve True, y al final el resto de los elementos. No es necesario mantener el orden relativo de los elementos en cada grupo. Ejemplo: particionar([7,8,3,5,2], es_par) → [8,2,5,3,7]

# def particionar(L, f):
#     '''
#     Esta función recibe una lista L y una función f, y devuelve una nueva lista que contiene al principio 
#     todos los elementos de L para los que f devuelve True y al final el resto de los elementos.
#     '''
#     return particionar_desde(L, f, [], [], 0)

# def particionar_desde(L, f, primeros, ultimos, desde):
#     '''
#     Función auxiliar recursiva que particiona la lista L a partir de un índice dado.
        
#     Retorna:
#     list
#         La lista combinada de elementos de 'primeros' y 'ultimos' una vez que se ha procesado toda la lista.
#     '''
#     # Caso base: si hemos llegado al final de la lista L
#     if desde == len(L):
#         return primeros + ultimos
    
#     # Obtener el elemento actual
#     actual = L[desde]
    
#     # Evaluar el elemento actual con la función f
#     if f(actual):
#         primeros.append(actual)  # Agregar a la lista de 'primeros' si f devuelve True
#     else:
#         ultimos.append(actual)     # Agregar a la lista de 'ultimos' si f devuelve False
    
#     # Llamada recursiva para el siguiente elemento
#     return particionar_desde(L, f, primeros, ultimos, desde + 1)


def particionar(L, f):
    '''
    Esta función recibe una lista L y una función f, y devuelve una nueva lista que contiene al principio 
    todos los elementos de L para los que f devuelve True, y al final el resto de los elementos.

    Parámetros:
    L : list
        La lista de elementos que se desea particionar.
    f : function
        Una función que toma un elemento y devuelve True o False.
        
    Retorna:
    list
        Una nueva lista con los elementos de L organizados según la función f.
    
    Ejemplo:
    particionar([7, 8, 3, 5, 2], es_par) → [8, 2, 5, 3, 7]
    '''
    return particionar_desde(L, f, 0)

def particionar_desde(L, f, desde):
    '''
    Función auxiliar recursiva que particiona la lista L a partir de un índice dado.

    Parámetros:
    L : list
        La lista de elementos a particionar.
    f : function
        Una función que determina si un elemento debe ir en la primera parte de la lista.
    desde : int
        Índice actual en la lista L que se está evaluando.
        
    Retorna:
    list
        Una lista combinada de elementos para los que f devuelve True al principio 
        y los elementos para los que f devuelve False al final, desde el índice dado.
    '''
    # Caso base: si hemos llegado al final de la lista L
    if desde == len(L):
        return []
    
    # Llamada recursiva para procesar el resto de la lista
    particionados = particionar_desde(L, f, desde + 1)
    
    # Evaluar el elemento actual y construir la lista resultante
    if f(L[desde]):
        return [L[desde]] + particionados  # Agregar a la parte de 'primeros' si f devuelve True
    return particionados + [L[desde]]  # Agregar a la parte de 'ultimos' si f devuelve False


def es_par(n):
    '''Función que devuelve True si n es par, False si no lo es.'''
    return n % 2 == 0
