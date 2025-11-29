def bigramas(cadena: str) -> list[tuple]:
    '''
    Genera una lista de bigramas (pares de palabras consecutivas) a partir de una cadena de texto.

    Un bigrama es un par de palabras adyacentes en la cadena de texto. Esta función divide la cadena en palabras, 
    y luego utiliza una función auxiliar para generar todos los pares de palabras consecutivas.

    Ejemplo:
        >>> bigramas("esto es un ejemplo")
        [('esto', 'es'), ('es', 'un'), ('un', 'ejemplo')]
    '''
    return _bigramas_desde(cadena.split(), [], 0)


def _bigramas_desde(palabras: list[str], bigramas: list[tuple], desde: int) -> list[tuple]:
    '''
    Función recursiva auxiliar que genera los bigramas a partir de una lista de palabras, comenzando desde un índice dado.
    '''
    if desde == len(palabras) - 1:
        return bigramas
    bigramas.append((palabras[desde], palabras[desde+1]))
    return _bigramas_desde(palabras, bigramas, desde+1)
