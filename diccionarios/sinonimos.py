# Dado un diccionario cuyas claves son palabras y sus valores son listas de sinónimos para esas palabras (ejemplo: { "caminar": ["andar", "pasear"] } ), escribir una función que determine si dos strings son equivalentes. Es decir, que palabra a palabra signifiquen lo mismo (misma palabra o un sinónimo).

# Nota: si una palabra no está como clave en el diccionario, no tiene sinónimos.

def equivalentes(dicc: dict[str, list[str]], palabra1: str, palabra2: str) -> bool:
    '''
    Determina si dos palabras son equivalentes en base a un diccionario de sinónimos.
    '''
    if palabra1 == palabra2:
        return True
    
    sinonimos1 = obtener_sinonimos(dicc, palabra1)
    sinonimos2 = obtener_sinonimos(dicc, palabra2)
    
    if es_sinonimo(sinonimos1, palabra2) or es_sinonimo(sinonimos2, palabra1):
        return True
    
    return False 

def obtener_sinonimos(dicc: dict[str, list[str]], palabra: str) -> list[str]:
    '''
    Devuelve la lista de sinónimos de una palabra dada.
    '''
    return dicc.get(palabra, [])

def es_sinonimo(sinonimos: list[str], palabra: str) -> bool:
    '''
    Indica si la palabra dada pertenece a la lista de sinónimos recibida.
    '''
    return palabra in sinonimos