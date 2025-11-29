# Escribir una función que reciba una cadena y un numero N y devuelva su encriptación en formato rotN. Para encriptar una cadena con rotN se debe reemplazar cada caracter por el caracter que se encuentra a N posiciones de distancia hacia la "derecha" en el abecedario. Asumir que la cadena incluye unicamente las 26 letras del alfabeto inglés en minúscula (la ñ no está incluída). N es un número entero que puede ser positivo o negativo. El abecedario es circular, es decir, luego de la "z" vuelva a empezar desde la "a" nuevamente. Ayuda: usar la constante ascii_lowercase del módulo string que contiene una cadena con las 26 letras en minúscula: "abcd...xyz". Ejemplos:

# rotN("abcde", 1)  == "bcdef"
# rotN("bcdef", -1)  == "abcde"
# rotN("zambia", 13) == "mnzovn"
# rotN("mnzovn", -13) == "zambia"
# rotN("mnzovn", 39) == "zambia"

from string import ascii_lowercase

def rotN(cadena: str, N: int) -> str:
    '''
    Recibe una cadena y un número entero "N" y devuelve su encriptación en formato rotN.
    '''
    return ''.join([encriptar_rotN(c, N) for c in cadena])

def encriptar_rotN(caracter: str, N: int) -> str:
    '''
    Reciba un caracter y un número entero "N" y devuelve su encriptación en formato rotN. Para encriptar una caracter con rotN se debe reemplazar por el caracter que se encuentra a "N" posiciones de distancia hacia la "derecha" en el abecedario.
    '''
    if caracter in ascii_lowercase:
        index = ascii_lowercase.index(caracter)
        return ascii_lowercase[(index + N) % len(ascii_lowercase)]
