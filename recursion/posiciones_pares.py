# Implementar una función recursiva que dada una cadena, devuelva la cantidad de veces que aparece el primer caracter (sin contar la primera aparición), en las posiciones pares de la cadena. Ej:

#     Para "No es tan fácil, que todo te salga bien" debe devolver 2
#     Para "No es tan fácil que todo te salga bien" debe devolver 1


def posiciones_pares(cadena: str) -> int:
    '''
    Devuelve la cantidad de veces que aparece el primer caracter (sin contar la primera aparición), en las posiciones
    pares de la cadena.
    Pre: La cadena recibida no debe ser vacía.
    '''
    if not cadena:
        raise ValueError('La cadena dada no debe ser vacía.')
    
    return _cantidad_apariciones_en_posiciones_pares_desde(cadena, cadena[0], 1)

def _cantidad_apariciones_en_posiciones_pares_desde(cadena: str, elemento: str, desde: int):
    '''
    Devuelve la cantidad de veces que aparece el elemento dado, en las posiciones pares de la cadena.
    Pre: La cadena recibida no debe ser vacía.
    '''
    if desde == len(cadena):
        return 0
    cant_apariciones = _cantidad_apariciones_en_posiciones_pares_desde(cadena, elemento, desde+1)
    if desde % 2 == 0 and cadena[desde].lower() == elemento.lower():
        return 1 + cant_apariciones
    return cant_apariciones
