# Implementar una función que reciba una cadena y que cuente en la misma la cantidad de palabras que empiezan y terminan con la misma letra, indistintamente de si alguna de éstas es mayúscula y la otra minúscula.

# Aclaración: el texto solo contiene palabras separadas por espacios. No contiene signos de puntuación de ningún tipo.

def cantidad_palabras_cerradas(cadena) -> int:
    '''
    Devuelve la cantidad de palabras cerradas de la cadena recibida.

    Pre: La cadena recibida sólo debe contener palabras separadas por espacios, sin signos de puntuación de ningún tipo.
    '''
    cant = 0
    for palabra in cadena.split():
        if es_cerrada(palabra):
            cant += 1
    return cant 


def es_cerrada(palabra: str) -> bool:
    '''
    Indica si la palabra recibida es cerrada.

    Una palabra es cerrada si empieza y termina con la misma letra, indistintamente de si alguna de éstas es mayúscula y la otra minúscula.
    '''
    if not palabra:
        return False 
    return palabra[0].lower() == palabra[-1].lower()