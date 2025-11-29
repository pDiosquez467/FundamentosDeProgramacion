# Implementar una función recursiva que dada una cadena, devuelva la cantidad de veces que aparece el primer caracter (sin contar la primera aparición), en las posiciones pares de la cadena. Ej:

# Para "No es tan fácil, que todo te salga bien" debe devolver 2.
# Para "No es tan fácil que todo te salga bien" debe devolver 1.

def contar_apariciones_en_pares(cadena: str) -> int:
    '''
    Cuenta la cantidad de veces que aparece el primer carácter (sin contar la primera aparición) 
    en las posiciones pares de la cadena.
    '''
    if not cadena:
        return 0
    return _contar_apariciones_en_pares_desde(cadena, cadena[0], 1)

def _contar_apariciones_en_pares_desde(cadena: str, caracter: str, indice: int) -> int:
    '''
    Función auxiliar que cuenta las apariciones de un carácter en posiciones pares 
    de la cadena, comenzando desde un índice específico.
    '''
    if indice == len(cadena):
        return 0
    cant_apariciones = _contar_apariciones_en_pares_desde(cadena, caracter, indice + 1)
    if indice % 2 == 0 and cadena[indice].lower() == caracter.lower():
        return 1 + cant_apariciones
    return cant_apariciones
