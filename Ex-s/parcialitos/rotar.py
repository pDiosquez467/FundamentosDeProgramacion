# Escribir una función que reciba una palabra y devuelva una lista con todas las rotaciones de esa palabra. Por ejemplo,
# si recibe 'rotar' debe devolver: ['rotar', 'otarr', 'tarro', 'arrot', 'rrota']

def rotar(palabra: str) -> list[str]:
    '''
    Genera todas las rotaciones posibles de una palabra.
    Una rotación se obtiene moviendo el primer carácter al final de la palabra repetidamente.

    '''
    
    # rotaciones = []
    # for _ in range(len(palabra)):
    #     rotada = palabra[1:] + palabra[0]
    #     rotaciones.append(rotada)
    #     palabra = rotada

    # return rotaciones

    rotaciones = []
    for _ in range(len(palabra)):
        rotada = palabra_rotada(palabra)
        rotaciones.append(rotada)
        palabra = rotada
    return rotaciones

def palabra_rotada(palabra) -> str:
    '''
    Genera una rotación de una palabra moviendo el primer carácter al final.
    '''
    rotada = ''
    for i in range(1, len(palabra)):
        rotada += palabra[i]
    return rotada + palabra[0]
