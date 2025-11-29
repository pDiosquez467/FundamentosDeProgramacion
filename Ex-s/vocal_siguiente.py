def avanzar_vocales(cadena):
    '''
    Reemplaza cada vocal por su siguiente vocal en la cadena dada.
    '''
    vocales = ['a', 'e', 'i', 'o', 'u']
    res = ''
    for letra in cadena:
        if es_vocal(letra):
            indice = vocales.index(letra)
            print(indice)
            res += vocales[(indice+1)%5]
        else:
            res += letra
    return res 

def es_vocal(letra: str) -> bool:
    'Indica si la letra dada es vocal.'
    return letra.isalpha() and letra.lower() in ['a', 'e', 'i', 'o', 'u']

print(avanzar_vocales('vestuario'))