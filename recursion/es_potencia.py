def es_potencia(n, b):
    '''
    Recibe dos números enteros e indica si el primero es potencia del segundo. 
    '''
    if n <= 1:
        return n 
    return not n % b and es_potencia(n // b, b)
