# Un bigrama es una secuencia de dos palabras contiguas dentro de un texto. Escribir una función que reciba un texto y devuelva una lista con todos sus bigramas. Los mismos deberán estar representados con una tupla (, ). Ejemplo:

# >>> obtener_bigramas("Uno se alegra de resultar útil")
# [('Uno', 'se'), ('se', 'alegra'), ('alegra', 'de'), ('de', 'resultar'), ('resultar', 'útil')]

def obtener_bigramas(texto: str) -> list[tuple]:
    '''
    Recibe un texto y devuelve una lista de tuplas con todos sus bigramas.
    Un bigrama es una secuencia de dos palabras contiguas dentro de un texto.
    '''
    palabras = texto.split()
    bigramas = []
    d = 1
    while d < len(palabras):
        bigramas.append((palabras[d-1], palabras[d]))
        d += 1
    return bigramas 
