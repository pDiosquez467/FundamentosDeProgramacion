def insertar_entre_letras(cadena, caracter):
    '''
    Inserta el caracter entre cada letra de la cadena original.
    '''
    return caracter.join([c for c in cadena])


def reemplazar_espacios(cadena, caracter):
    '''
    Reemplaza todos los espacios de la cadena dada por el caracter dado.
    '''
    return cadena.replace(' ', caracter)


def reemplazar_digitos(cadena, caracter):
    '''
    Reemplaza todos los dígitos de la cadena original por el caracter dado.
    '''
    
    return ''.join([caracter if c.isdigit() else c for c in cadena])

print(reemplazar_digitos('D1g12t0s', 'x'))


