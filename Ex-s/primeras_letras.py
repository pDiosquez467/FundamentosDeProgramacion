def primeras_letras(cadena):
    '''
    Devuelve una cadena formada por la primer letra de cada palabra de la cadena dada por parámetro.
    '''
    palabras = cadena.split()
    primeras_letras = ''
    for palabra in palabras:
        primeras_letras += palabra[0]
    return primeras_letras

print(primeras_letras('Universal Serial Bus'))