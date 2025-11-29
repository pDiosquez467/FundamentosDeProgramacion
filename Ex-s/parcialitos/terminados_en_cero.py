
def terminado_en(n: int, dig: int) -> int:
    '''
    Indica si el número recibido termina en el dígito recibido.
    '''
    return abs(n) % 10 == dig

def terminados_en_cero(numeros: list) -> list:
    '''
    '''
    res = []
    for numero in numeros:
        if terminado_en(numero, 0):
            res.append(numero)
    return res 
