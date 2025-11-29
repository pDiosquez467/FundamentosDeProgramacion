# Escribir una funcion recursiva que reciba como parámetros dos cadenas a y b, y
# devuelva una lista con las posiciones en donde se encuentra b dentro de a.
# Ejemplo:
# posiciones_de("Un tete a tete con Tete", "te") -> [3, 5, 10, 12, 21]

def posiciones_de(cadena: str, subcadena: str) -> list[int]:
    '''
    Recibe como parámetros dos cadenas y devuelve una lista con las posiciones en donde se encuentra
    la segunda cadena dentro de la primera.
    '''
    return posiciones_de_desde(cadena, subcadena, 0)

def posiciones_de_desde(cadena, subcadena, desde: int) -> list[int]:
    '''
    Recibe como parámetros dos cadenas y devuelve una lista con las posiciones en donde se encuentra
    la segunda cadena dentro de la primera desde "desde".
    Pre: El parámetro "desde" debe ser mayor o igual a cero.
    '''
    if subcadena not in cadena[desde:]:
        return []
    pos = cadena.index(subcadena, desde)
    return [pos] + posiciones_de_desde(cadena, subcadena, pos+len(subcadena))

print(posiciones_de("Un tete a tete con Tete", "te"))