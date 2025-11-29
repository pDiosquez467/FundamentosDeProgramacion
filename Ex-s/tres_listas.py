
def menores_iguales_mayores_a(numeros: list[int], k: int) -> tuple[list]:
    '''
    Devuelve tres listas. Una con los menores, otra con los mayores y otra con los
    iguales al número dado.
    '''
    return [n for n in numeros if n < k], [n for n in numeros if n == k], [n for n in numeros if n > k]

def multiplos_de(numeros: list[int], k: int) -> list[int]:
    '''
    Devuelve una lista con los números de la lista recibida que son múltiplos del número recibido.
    Pre: El número recibido debe ser distinto de cero.
    '''
    assert not k == 0, 'No se puede dividir por 0' 
    return [n for n in numeros if not n % k]