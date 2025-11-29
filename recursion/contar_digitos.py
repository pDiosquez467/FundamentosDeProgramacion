def contar_digitos(n):
    '''
    Recibe un número entero positivo y devuelve la cantidad de dígitos que tiene.
    '''
    assert n >= 0, "El número recibido debe ser un entero mayor o igual a cero."
    if n <= 9:
        return 1
    return 1 + contar_digitos(n // 10)
