def posiciones_de(a: str, b: str) -> list[int]:
    '''
    Encuentra todas las posiciones de la subcadena `b` dentro de la cadena `a`.
    '''
    return _posiciones_de(a, b, 0)

def _posiciones_de(a: str, b: str, desde: int) -> list[int]:
    '''
    Encuentra todas las posiciones de la subcadena `b` en `a`,comenzando desde el índice `desde`.
    '''
    index = a.find(b, desde)
    if index == -1:
        return []
    return [index] + _posiciones_de(a, b, index+len(b))

# posiciones_de("Un tete a tete con Tete", "te") -> [3, 5, 10, 12, 21]
print(posiciones_de("Un tete a tete con Tete", "te"))