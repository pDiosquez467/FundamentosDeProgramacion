# Escribir una función recursiva que dado un número N genere una lista de enteros, con la forma [-N, -N+1, ..., -1, 0, 1, ..., N-1, N]. Por ejemplo para N = 2 debe devolver [-2, -1, 0, 1, 2]. Asumir que N >= 0.

def intervalo(n: int) -> list[int]:
    '''
    Recibe un número "n" y devuelve una lista de enteros, con la forma "[-n, ... , n]".
    Pre: El número "n" debe ser mayor o igual a cero.
    '''
    return _intervalo_desde(n, -n, [])

def _intervalo_desde(hasta, desde, intervalo: list[int]):
    '''
    Genera un intervalo de números enteros desde "desde" hasta "hasta".
    Pre: Debe ser "desde" <= "hasta"
     '''
    if desde > hasta:
        return intervalo
    intervalo.append(desde)
    return _intervalo_desde(hasta, desde+1, intervalo)
