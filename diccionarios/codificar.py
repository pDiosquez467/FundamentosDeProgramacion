# Se propone implementar un sistema de criptografía sencillo en dónde cada carácter del texto a codificar sea reemplazado por otro. Por ejemplo, un esquema posible sería transformar todas las letras "a" en "b", todas las "b" en "c", etc. Implementar una función que dada una cadena y un diccionario que represente la tabla de transformación, devuelva la cadena codificada. Por ejemplo: si la cadena es 'Hola' y el diccionario contiene {'H': 'e', 'o': 'b', 'l':'m'}, debe devolver 'ebma'.

def codificar(cadena: str, traductor: dict[str, str]) -> str:
    '''
    Codifica una cadena de texto usando un diccionario de transformación.
    
    Cada carácter en la cadena es reemplazado por el carácter correspondiente en el diccionario de transformación.
    Si un carácter no se encuentra en el diccionario, se mantiene sin cambios.
    '''
    return ''.join(traductor.get(caracter, caracter) for caracter in cadena)
