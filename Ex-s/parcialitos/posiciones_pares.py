# Implementar una función recursiva que dada una cadena, devuelva la cantidad de veces que aparece el primer caracter (sin contar la primera aparición), en las posiciones pares de la cadena. Ej:

#     Para "No es tan fácil, que todo te salga bien" debe devolver 2
#     Para "No es tan fácil que todo te salga bien" debe devolver 1

def cantidad_de_veces_que_aparece_caracter_posiciones_pares_desde(cadena: str, caracter: str, desde: int) -> int:
    '''
    Función recursiva que cuenta cuántas veces aparece un caracter específico en las posiciones pares de una cadena, 
    comenzando desde una posición determinada.
    '''
    if desde == len(cadena):
        return 0 
    
    # Llamada recursiva para revisar el siguiente carácter
    cantidad_actual = cantidad_de_veces_que_aparece_caracter_posiciones_pares_desde(cadena, caracter, desde + 1)
    
    # Si la posición es par y el caracter coincide, incrementa el contador
    return 1 + cantidad_actual if not desde % 2 and cadena[desde].lower() == caracter else cantidad_actual

def cantidad_de_veces_que_aparece_primer_caracter_posiciones_pares(cadena: str) -> int:
    '''
    Función que cuenta cuántas veces aparece el primer caracter de una cadena en las posiciones pares,
    sin contar su primera aparición.
    '''
    if not cadena:
        raise ValueError('Cadena vacía.')
    
    # Comienza la búsqueda desde la posición 1, porque no se cuenta la primera aparición del primer caracter
    return cantidad_de_veces_que_aparece_caracter_posiciones_pares_desde(cadena, cadena[0].lower(), 1)
