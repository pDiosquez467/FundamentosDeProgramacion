def agregar_separador_miles(numero: str) -> str:
    '''
    DOCU: Completar
    '''
    separada = ''
    contador = 0
    for i in range(len(numero)-1, -1, -1):
        if contador == 3:
            separada = numero[i] + '.' + separada 
            contador = 1
        else:
            separada = numero[i] + separada
            contador += 1
    return separada
        