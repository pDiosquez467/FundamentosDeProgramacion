# Escribir una función que reciba una cadena y devuelva una tupla con la palabra que tuvo mayor cantidad de apariciones, y la cantidad de apariciones que tuvo. Si hay dos o más palabras con máxima cantidad de apariciones, devolver cualquiera de ellas. La cadena contiene únicamente palabras y espacios. Ejemplo: "la cama la silla y la mesa." → ("la", 3).

def mayor_cant_apariciones(cadena: str) -> tuple:
    '''
    Recibe una cadena y devuelve una tupla con la palabra que tuvo la mayor cantidad de apariciones, y la cantidad de
    apariciones que tuvo. Si hay dos o más palabras con máxima cantidad de apariciones, devolver cualquiera de ellas.
    Pre: La cadena debe contener únicamente palabras y espacios. 
    '''
    apariciones = {}
    for palabra in cadena.split():
        apariciones[palabra] = apariciones.get(palabra, 0) + 1
    return obtener_mayor_valor_dicc(apariciones)

def obtener_mayor_valor_dicc(dicc) -> tuple:
    '''
    Recibe una diccionario en el cual los valores son números y devuelve una tupla de la forma (clave, numero)
    en donde "numero" es el mayor de los números encontrados. 
    '''
    clave_mayor, numero_mayor = None, None

    for clave, numero in dicc.items():
        if clave_mayor is None and numero_mayor is None:
            clave_mayor, numero_mayor = clave, numero

        if numero > numero_mayor:
            clave_mayor, numero_mayor = clave, numero
    return clave_mayor, numero_mayor 
