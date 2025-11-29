# Escribir una función recursiva que dado un número N genere una lista de enteros, con la forma [-N, -N+1, ..., -1, 0, 1, ..., N-1, N]. Por ejemplo para N = 2 debe devolver [-2, -1, 0, 1, 2]. Asumir que N >= 0.

def generar_lista(N: int) -> list[int]:
    '''
    Genera una lista de enteros en el formato [-N, -N+1, ..., -1, 0, 1, ..., N-1, N].

    Parámetros:
    N : int
        Un número entero no negativo que define el rango de la lista a generar.
        
    Retorna:
    list[int]
        Una lista de enteros desde -N hasta N.
        
    Ejemplo:
    generar_lista(2) → [-2, -1, 0, 1, 2]
    '''
    return generar_lista_desde_hasta(-N, N, [])

def generar_lista_desde_hasta(desde: int, hasta: int, lista_enteros: list[int]) -> list[int]:
    '''
    Función auxiliar recursiva que genera la lista de enteros desde un valor inicial hasta un valor final.
    '''
    if desde > hasta:
        return lista_enteros
    
    lista_enteros.append(desde) 
    return generar_lista_desde_hasta(desde + 1, hasta, lista_enteros)  
