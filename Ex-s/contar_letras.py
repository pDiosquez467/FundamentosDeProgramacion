def tiene_mas_letra_a(cadena: str) -> bool: 
    '''
    Indica si en la cadena dada hay más letras 'A' que letras 'E'.
    '''
    return contar_letra(cadena, 'A') > contar_letra(cadena, 'E')


def contar_letra(cadena: str, letra: str) -> int:
    'Devuelve la cantidad de apariciones de "letra" en la cadena dada'
    if not cadena:
        return 0
    return uno_si_cero_sino(cadena[0] in [letra.lower(), letra.upper()]) + contar_letra(cadena[1:], letra)


def uno_si_cero_sino(condición):
    'Si se cumple la condición dada devuelve 1. En caso contrario, devuelve 0.'
    if condición:
        return 1
    return 0

assert tiene_mas_letra_a('hola')
assert not tiene_mas_letra_a('ayer')
assert not tiene_mas_letra_a('jueves')
