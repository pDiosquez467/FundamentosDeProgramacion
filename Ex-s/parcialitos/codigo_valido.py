# Se quiere implementar un algoritmo simple de código de control que haga lo siguiente: a partir de un número de N dígitos, y separado por un guión al final se encuentra el dígito verificador. El mismo se obtiene a partir de hacer la suma de los dígitos previos al - y a esa suma aplicarle módulo 10.

# Por ejemplo para el código '4597-5' el número es '4597' y el verificador es 5. Para validarlo, se suman los dígitos del número resultando en 25, y el módulo 10 del mismo da 5. Como obtuvimos el mismo valor que el dígito verificador, el código es válido.

# Escribir una función que dado un código indique si es válido. Ejemplos:

# '4597-5' -> Valido
# '4597-6' -> Invalido
# '12345-5' -> Valido

def codigo_valido(codigo: str) -> bool:
    '''
    Valida si el código tiene el formato correcto y si el dígito verificador es válido.
    '''
    digitos, verificador = tuple(codigo.split('-'))
    return _codigo_valido(digitos, verificador)

def _codigo_valido(digitos: str, verificador: str) -> bool:
    '''
    Verifica si el dígito verificador coincide con el módulo 10 de la suma de los dígitos.
    '''
    if len(verificador) != 1 or not verificador.isdigit():
        raise ValueError('El verificador debe ser un dígito.')
    
    return sum(int(digito) for digito in digitos if digito.isdigit()) % 10 == int(verificador)

assert codigo_valido('12345-5')