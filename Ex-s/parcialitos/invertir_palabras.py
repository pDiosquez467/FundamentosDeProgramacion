# Escribir una función que reciba una cadena que contiene únicamente palabras separadas por espacios, y que devuelva una nueva cadena con las letras de cada una de las palabras invertidas.

# Ejemplo: invertir_palabras("Qué día tan bonito") --> "éuQ aíd nat otinob"

def invertir_palabras(cadena: str) -> str:
    '''
    Recibe una cadena y devuelve una nueva cadena con las letras de cada una de las palabras invertidas.
    Pre: La cadena recibida debe contener únicamente palabras separadas por espacios.
    '''
    # invertidas = []
    # for palabra in cadena.split():
    #     invertidas.append(palabra[::-1])
    return ' '.join([palabra[::-1] for palabra in cadena.split()])

print(invertir_palabras("Qué día tan bonito"))