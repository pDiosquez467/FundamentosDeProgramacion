# Escribir una función que reciba una cadena y devuelva un diccionario cuyas claves sean las letras y cuyos valores sean la cantidad de apariciones de dicha letra. Por ejemplo, si recibe 'catamarca' debe devolver: {'c':2, 'a':4, 't':1, 'r':1, 'm':1}.

def apariciones_de_cada_letra(cadena: str) -> dict:
    '''Cuenta la cantidad de apariciones de cada letra en la cadena dada.

    Esta función toma una cadena de caracteres y devuelve un diccionario donde cada clave es una letra que aparece en la cadena, y el valor asociado a cada clave es el número de veces que esa letra aparece en la cadena.
    '''
    apariciones = {}
    for caracter in cadena:
        apariciones[caracter] = apariciones.get(caracter, 0) + 1
    return apariciones
