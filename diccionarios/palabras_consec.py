# Dada una cadena, escribir una función que cuente la cantidad de apariciones de cada par de palabras consecutivas, devolviendo un diccionario donde las claves son tuplas y el valor un entero. Por ejemplo, para la cadena "muy pero muy pero muy buen dia" debe devolverse el siguiente diccionario:

# { ('muy', 'pero'): 2, ('pero', 'muy'): 2, ('muy', 'buen'): 1, ('buen', 'dia'): 1 }

def apariciones_palabras_consecutivas(cadena: str) -> dict[tuple, int]:
    '''
    Cuenta las apariciones de pares de palabras consecutivas en una cadena.
    '''
    apariciones = {}
    for par in obtener_pares_consec_palabras(cadena):
        apariciones[par] = apariciones.get(par, 0) + 1
    return apariciones

def obtener_pares_consec_palabras(cadena: str) -> list[tuple]:
    '''
    Devuelve una lista de tuplas formadas por pares consecutivos de palabras en la cadena.
    '''
    consecutivas = []
    palabras = cadena.split()
    for i in range(len(palabras) - 1):
        consecutivas.append((palabras[i], palabras[i + 1]))
    return consecutivas
