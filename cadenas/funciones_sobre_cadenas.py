def primeros_dos_c(cadena):
    '''
    Devuelve los dos primeros caracteres de la cadena dada.
    '''
    return cadena[:2]


def ultimos_tres_c(cadena):
    '''
    Devuelve los tres últimos caracteres de la cadena dada.
    '''
    return cadena[-3:]


def cada_dos_c(cadena):
    '''
    Devuelve solo cada dos caracteres de la cadena dada.
    '''
    return cadena[::2]


def sentido_inverso(cadena):
    '''
    Devuelve la cadena en sentido inverso.
    '''
    return cadena[::-1]


def normal_e_inversa(cadena):
    '''
    Devuelve la cadena dada en sentido normal seguida de la misma en sentido inverso.
    '''
    return cadena + cadena[::-1]
