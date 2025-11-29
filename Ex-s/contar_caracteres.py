def contar_caracteres(cadena):
    '''
    Devuelve un diccionario con la cantidad de apariciones de cada caracter de la cadena de texto dada.
    '''
    cs = [c for c in cadena if c != ' ']
    apariciones = {}
    for c in cs:
        if c in apariciones:
            apariciones[c] += 1
        else:
            apariciones[c] = 1
    return apariciones

def contar_caracteres_v(cadena: str) -> dict:
    '''
    Devuelve un diccionario que cuenta la cantidad de apariciones de cada carácter en la cadena dada.
    '''
    apariciones = {}
    for caracter in cadena:
        apariciones[caracter] = apariciones.get(caracter, 0) + 1  
    return apariciones


print(contar_caracteres_v('qué lindo día hace hoy'))