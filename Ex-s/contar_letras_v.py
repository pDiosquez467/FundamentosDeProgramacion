def tiene_mas_letra_a(cadena: str) -> bool: 
    '''
    Indica si en la cadena dada hay más letras 'A' que letras 'E'.
    '''
    return _tiene_mas_letras_a(cadena, 0, 0)


def _tiene_mas_letras_a(cadena: str, cant_a: int, cant_e: int) -> bool:
    ''
    if not cadena:
        return cant_a > cant_e
    if cadena[0] in 'aáAÁ':
        cant_a += 1
    elif cadena[0] in 'eéEÉ':
        cant_e += 1
    return _tiene_mas_letras_a(cadena[1:], cant_a, cant_e)


assert tiene_mas_letra_a('Hola')
assert not tiene_mas_letra_a('jueves')
assert not tiene_mas_letra_a('ayer')

