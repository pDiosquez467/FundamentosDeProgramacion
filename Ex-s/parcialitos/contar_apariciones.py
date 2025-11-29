# Escribir una función recursiva que recibe una cadena s y un caracter c, y devuelve la cantidad de apariciones de c en s.

# Nota: La solución no debe utilizar funciones como find() o rindex()

def contar_apariciones(s, c):
    '''
    Devuelve la cantidad de apariciones del caracter recibido en la cadena recibida.
    '''
    return _contar_apariciones(s, c, 0)

def _contar_apariciones(s, c, desde):
    '''
    Devuelve la cantidad de apariciones del caracter recibido en la cadena recibida desde "desde".
    '''
    if desde == len(s):
        return 0
    apariciones_desde = _contar_apariciones(s, c, desde+1)
    return 1 + apariciones_desde if s[desde] == c else apariciones_desde
