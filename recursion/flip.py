
# Escribir una función recursiva que dada una cadena le haga un "flip" de mayúsculas, es decir, que devuelva una nueva cadena con los caracteres en minúscula transformados a mayúscula y los caracteres en mayúscula transformados en minúscula.

# flip_mayusculas('AlgoRitmOs Y ProGramAcion 1') ==> 'aLGOrITMoS y pROgRAMaCION 1'

def flip_cadena(cadena: str) -> str:
    '''
    Recibe una cadena de caracteres y devuelve una nueva cadena con los caracteres en minúscula transformados a mayúscula y viceversa.
    '''
    return _flip_cadena_desde(cadena, 0)

def _flip_cadena_desde(cadena: str, desde: int) -> str:
    '''
    Recibe una cadena de caracteres y devuelve una nueva cadena con los caracteres en minúscula transformados a mayúscula y viceversa desde la posición "desde".
    '''
    if desde == len(cadena):
        return ''
    return flip(cadena[desde]) + _flip_cadena_desde(cadena, desde+1)

def flip(caracter: str) -> str:
    '''
    Devuelve un nuevo caracter en minúscula si estaba en mayúscula o en mayúscula transformados si estaba en minúscula. 
    Pre: El caracter dado no debe ser vacío.
    '''
    if not caracter:
        raise ValueError('El caracter dado no debe ser vacío')
    
    return caracter.upper() if caracter.lower() == caracter else caracter.lower()
