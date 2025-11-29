def maximo(numeros):
    '''
    Devuelve el valor máximo de la lista de números
    '''
    return maximo_desde(numeros, 0)

def maximo_y_posicion(numeros):
    '''
    Devuelve una tupla con el valor máximo de la lista de números y su posición
    '''
    return maximo_y_posicion_desde(numeros, 0) 
    

def maximo_desde(elementos: list, desde: int):
    '''
    Devuelve el máximo de la lista recibida desde "desde".
    En caso de que la lista esté vacía, devuelve None.
    '''
    if not elementos:
        return None

    if desde == len(elementos) - 1:
        return elementos[desde]
    maximo_actual = maximo_desde(elementos, desde+1)
    return elementos[desde] if elementos[desde] >= maximo_actual else maximo_actual

def maximo_y_posicion_desde(elementos: list, desde: int):
    '''
    Encuentra el valor máximo y su posición en la lista `elementos` a partir del índice `desde`.
    Si la lista está vacía, devuelve None.
    '''
    if not elementos:
        return None

    if desde == len(elementos) - 1:
        return elementos[desde], desde

    maximo_actual, pos_max = maximo_y_posicion_desde(elementos, desde + 1)

    if elementos[desde] >= maximo_actual:
        return elementos[desde], desde
    return maximo_actual, pos_max
 