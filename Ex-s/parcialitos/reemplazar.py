# Escribir una función que reciba una cadena y devuelva el resultado de reemplazar todas las apariciones de la primera letra (ignorando mayúsculas o minúsculas) con un asterisco.

# Nota: no se puede usar la funcion str.replace() de Python.


def reemplazar_primera_letra(cadena: str) -> str:
    '''
    Recibe una cadena y devuelve el resultado de reemplazar todas las apariciones de la primera letra (ignorando mayúsculas o minúsculas) con un asterisco.
    '''
    if not cadena:
        return cadena
    
    return reemplazar_caracter(cadena, cadena[0], '*')
    


def reemplazar_caracter(cadena: str, carac_viejo: str, carac_nuevo: str) -> str:
    '''
    Devuelve una cadena que resulta de reemplazar todas las apariciones del caracter recibido en la cadena recibida.
    '''
    if len(carac_viejo) != 1 or len(carac_nuevo) != 1:
        return cadena
    
    return ''.join([carac_nuevo if c.lower() == carac_viejo.lower() else c for c in cadena])
