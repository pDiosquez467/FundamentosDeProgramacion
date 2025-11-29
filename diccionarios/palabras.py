# Escribir una función que reciba por parámetro una cadena y devuelva un diccionario cuyas claves sean las longitudes de cada palabra y cuyo valor asociado sea una lista de palabras con la longitud indicada. Ejemplo:

# longitudes('Este es el parcial de algoritmos')
# -> {2:['es', 'el', 'de'], 4:['Este'], 6:['parcial'], 10:['algoritmos']}

def longitudes(cadena: str) -> dict:
    '''
    Recibe una cadena y devuelve un diccionario cuyas claves son las longitudes de cada palabra y cuyo valor asociado es una
    lista de palabras con la longitud indicada.
    '''
    longs = {}
    for palabra in cadena.split():
        longs[len(palabra)] = longs.get(len(palabra), []) + [palabra]
    return longs 
