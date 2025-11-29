# Realizar una función recursiva que reciba una lista de Python de números y devuelva una nueva lista eliminando los dígitos que son sucedidos por un número primo, devolviendo una lista igual a la recibida por parámetro pero sin los dígitos que cumplan la condición especificada. Nota: la función es_primo() ya se encuentra implementada.

# Ejemplo: eliminar_sucedidos_primo([4,7,6,11,13]) → [7,13]

def eliminar_sucedidos_primo(numeros: list[int]) -> list[int]:
    '''
    Elimina los números de una lista que son precedidos por un número primo.

    Esta función recibe una lista de enteros y devuelve una nueva lista
    que contiene los números de la lista original, excluyendo aquellos
    que son precedidos por un número primo.
    '''
    return _eliminar_sucedidos_primo_desde(numeros, [], 0)

def _eliminar_sucedidos_primo_desde(numeros, res, desde):
    '''
    Función auxiliar recursiva que construye la lista resultado.
    '''
    if desde == len(numeros)-1:
        res.append(numeros[desde])
        return res 
    if not es_primo(numeros[desde+1]):
        res.append(numeros[desde])
    return _eliminar_sucedidos_primo_desde(numeros, res, desde+1)


def es_primo(n: int) -> bool:
    'Indica si el número dado es primo.'
    return n > 1 and not tiene_divisores_propios(n)

def tiene_divisores_propios(n: int) -> bool:
    'Indica si el número dado tiene divisores propios.'
    return tiene_divisores_propios_desde(n, 2)

def tiene_divisores_propios_desde(n: int, desde: int) -> bool:
    '''
    Indica si el número dado tiene divisores propios desde "desde".
    Pre: Debe ser "desde" > 1.
    '''
    if desde == n:
        return False
    return not n % desde or tiene_divisores_propios_desde(n, desde+1)
