# Escribir una función recursiva que recibe una cadena s y un caracter c, y devuelve la cantidad de apariciones de c en s.

def cantidad_apariciones(s, c):
    '''
    Devuelve la cantidad total de apariciones del carácter "c" en la cadena "s".
    
    Parámetros:
    s (str): La cadena en la que se buscará el carácter.
    c (str): El carácter cuyo número de apariciones se quiere contar.
    
    Retorna:
    int: La cantidad de veces que "c" aparece en "s", ignorando mayúsculas y minúsculas.
    
    Llama a la función auxiliar "cantidad_apariciones_desde" que realiza la recursión.
    '''
    return cantidad_apariciones_desde(s, c, 0)

def cantidad_apariciones_desde(s, c, desde):
    '''
    Función auxiliar recursiva que cuenta las apariciones del carácter "c" en "s" 
    comenzando desde la posición "desde".
    
    Parámetros:
    s (str): La cadena en la que se busca.
    c (str): El carácter cuyo número de apariciones se cuenta.
    desde (int): El índice desde el cual comenzar la búsqueda en la cadena "s".
    
    Retorna:
    int: La cantidad de veces que "c" aparece en "s" desde la posición "desde", 
         ignorando mayúsculas y minúsculas.
    
    Precondiciones:
    - 0 <= "desde" <= len(s)
    '''
    if desde == len(s):
        return 0
    
    cant = cantidad_apariciones_desde(s, c, desde + 1)
    
    return 1 + cant if s[desde].lower() == c.lower() else cant