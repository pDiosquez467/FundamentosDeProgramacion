def par(n: int) -> bool:
    '''Indica si el número dado es par.
    Pre: El número recibido debe ser mayor o igual a cero.
    '''
    if n == 1:
        return False
    return impar(n-1) 

def impar(n: int) -> bool:
    '''Indica si el número dado es impar
    Pre: El número recibido debe ser mayor o igual a cero.
    '''
    if n == 1:
        return True
    return par(n-1)
