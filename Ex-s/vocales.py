def vocales(cadena):
    'Devuelve sólo las vocales de la cadena dada.'
    palabras = cadena.split()
    vocales = ''
    for letra in cadena:
        if es_vocal(letra):
            vocales += letra
    return vocales

def es_vocal(letra: str) -> bool:
    'Indica si la letra dada es vocal.'
    return letra.isalpha() and letra.lower() in ['a', 'e', 'i', 'o', 'u']

print(vocales('sin consonantes'))