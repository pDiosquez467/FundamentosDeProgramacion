# Escribir una función que reciba un texto y para cada caracter presente en el texto
# devuelva la palabra más larga en la que se encuentra ese caracter.
# En el caso de que haya más de una cadena posible para elegir, se debe seleccionar la última.

def obtener_cadenas_largas_por_caracter(texto: str) -> dict:
    '''
    DOC: Devuelve un diccionario donde las claves son caracteres individuales que aparecen en el texto dado, 
    y los valores son las cadenas más largas que contienen cada uno de esos caracteres.
    '''
    d = {}
    for palabra in texto.split():
        for caracter in set(palabra):  # Usar set para evitar procesamiento redundante de caracteres
            if len(palabra) >= len(d.get(caracter, '')):
                d[caracter] = palabra
    return d


texto = 'pero que hermoso dia hay'

d = obtener_cadenas_largas_por_caracter(texto)
print(d)