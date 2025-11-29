# Escribir una función que traduce una oración en español (formada por palabras en minúsculas, separadas por espacios) a latín de los cerdos. Cada palabra se traduce moviendo la primera letra al final y agregando "ay". 
# Ejemplo: f("hola mundo") → "olahay undomay"

def traducir_latin_cerdos(oracion: str) -> str:
    '''
    Recibe una oración en español (formada por palabras en minúsculas, separadas por espacios) y devuelve una nueva oración
    que resulta la traducción al latín de los cerdos de la oración recibida.
    En el latín de los cerdos, cada palabra se traduce moviendo la primera letra al final y agregando "ay".
    '''
    return ' '.join([traducir(palabra) for palabra in oracion.split()])

def traducir(palabra: str) -> str:
    '''
    Traduce la palabra recibida al latín de los cerdos.
    Pre: La palabra recibida no debe ser vacía.
    '''
    assert palabra, 'La palabra recibida no debe ser vacía.'
    letras = list(palabra)
    letras.append(letras.pop(0) + 'ay')
    return ''.join(letras)
