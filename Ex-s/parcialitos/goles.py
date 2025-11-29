# Escribir una función que le pida al usuario un resultado de un partido hasta que ingrese uno válido. Un resultado se escribe como <Pais>:<Pais>-<Goles>:<Goles> donde el país es una cadena y goles es un número positivo. La función debe devolver los cuatro campos del resultado. En el caso que el formato sea inválido, se le deberá mostrar al usuario un mensaje de error y volver a preguntarle. Ejemplos:

#     "Argentina:Arabia Saudita-3:0" es un resultado valido, entonces la función devuelve "Argentina", "Arabia Saudita", 3 y 0.
#     "Uruguay vs Portugal 1/1" no es un resultado valido, entonces la función vuelve a pedirle al usuario otro resultado.

# Ayuda: El método de cadenas isdigit() indica si la cadena es un número válido.

def solicitar_resultado():
    """Solicita al usuario un resultado de un partido hasta que se ingrese uno válido.
    """
    while True:
        resultado = input('Ingrese resultado "<Pais>:<Pais>-<Goles>:<Goles>": ')
        if es_formato_valido(resultado):
            # Separa las partes del resultado
            paises, resultados = resultado.split('-')
            pais1, pais2 = paises.split(':')
            goles1, goles2 = resultados.split(':')
            return pais1.strip(), pais2.strip(), int(goles1), int(goles2)
        
        print('El formato del resultado ingresado no es válido. Intente de nuevo!') 
        

def es_formato_valido(resultado: str) -> bool:
    ''' 
    Indica si el formato del resultado recibido es válido.
    El formato debe ser "<Pais>:<Pais>-<Goles>:<Goles>"
    '''
    if not resultado:
        return False

    partes = resultado.split('-')
    if len(partes) != 2:
        return False
     
    paises = partes[0].split(':')
    if len(paises) != 2 or not paises[0] or not paises[1]:
        return False 

    goles = partes[1].split(':')
    if len(goles) != 2 or not goles[0].isdigit() or not goles[1].isdigit() or int(goles[0]) < 0 or int(goles[1]) < 0:
        return False 
    
    return True
