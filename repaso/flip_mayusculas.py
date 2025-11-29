# Escribir una función recursiva que dada una cadena le haga un "flip" de mayúsculas, es decir, que devuelva una nueva cadena con los caracteres en minúscula transformados a mayúscula y los caracteres en mayúscula transformados en minúscula.

# flip_mayusculas('AlgoRitmOs Y ProGramAcion 1') ==> 'aLGOrITMoS y pROgRAMaCION 1'

def flip_mayusculas(cadena: str) -> str:
    '''
    Realiza un "flip" de mayúsculas en una cadena de caracteres.
    
    Recibe una cadena de caracteres y devuelve una nueva cadena donde los 
    caracteres en minúscula son transformados a mayúscula y los caracteres en 
    mayúscula son transformados a minúscula. Los caracteres que no sean letras 
    (como números o símbolos) permanecen sin cambios.

    Parámetros:
    cadena (str): La cadena de entrada a la cual se le aplicará el flip.

    Retorna:
    str: Una nueva cadena con el flip de mayúsculas aplicado.
    
    Ejemplo:
    >>> flip_mayusculas('AlgoRitmOs Y ProGramAcion 1')
    'aLGOrITMoS y pROgRAMaCION 1'
    '''
    return flip_mayusculas_desde(cadena, 0)

def flip_mayusculas_desde(cadena: str, indice: int) -> str:
    '''
    Función auxiliar que realiza el flip de mayúsculas de manera recursiva.

    Parámetros:
    cadena (str): La cadena de entrada.
    indice (int): El índice actual desde donde aplicar el flip.

    Retorna:
    str: Una nueva cadena con el flip de mayúsculas aplicado desde el índice dado.
    '''
    if indice == len(cadena):
        return ''
    return flip(cadena[indice]) + flip_mayusculas_desde(cadena, indice + 1)

def flip(caracter: str) -> str:
    '''
    Realiza un flip en el caso del carácter dado.

    Si el carácter está en minúscula, lo convierte a mayúscula. Si está en 
    mayúscula, lo convierte a minúscula. Los caracteres no alfabéticos se devuelven 
    sin cambios.

    Parámetros:
    caracter (str): El carácter a convertir.

    Retorna:
    str: El carácter con el caso cambiado.
    
    Ejemplo:
    >>> flip('a')
    'A'
    >>> flip('A')
    'a'
    '''
    if caracter.islower():
        return caracter.upper()
    return caracter.lower()
    
