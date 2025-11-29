# Escribir una función que realice lo siguiente: - Le pida al usuario que ingrese una contraseña. Luego debe validar que la misma: - Tenga al menos dos numeros, pero no tenga más números que letras (a-z, A-Z, no es necesario incluir letras acentuadas o especiales de otros idiomas que no sea el ingles). - Tenga alguno de estos caracteres ("!", "@", "~", "/", "#") pero no más de tres. - Si no ingresa una contraseña válida debe volver a preguntarle hasta quedarse sin intentos. - Cuando sea válida, se deben devolver la cantidad de intentos restante. Si se acaban los intentos, debe mostrar un mensaje por pantalla y devolver -1. La cantidad de intentos es recibida por parametro.

from string import ascii_lowercase, ascii_uppercase

def solicitar_password(intentos: int) -> int:
    '''
    Solicita al usuario una contraseña y valida que cumpla con los requisitos establecidos.
    '''
    intentos_restantes = intentos

    while True:
        if intentos_restantes == 0:
            print('Se agotaron los intentos.')
            return -1

        password = input('Ingrese password: ')
        if es_password_valido(password):
            print('Password válido')
            return intentos_restantes

        intentos_restantes -= 1
        print(f'Password inválido. Intentos disponibles: {intentos_restantes}')

def es_password_valido(password: str) -> bool:
    '''
    Valida que la contraseña cumpla con los requisitos:
    - Al menos dos números, pero no más que letras.
    - Al menos un carácter especial y no más de tres.
    '''
    cant_letras = cant_letras_en_cadena(password)
    cant_numeros = cant_numeros_en_cadena(password)
    cant_carac_especiales = cant_caracteres_especiales(password)

    return (2 <= cant_numeros <= cant_letras and
            0 < cant_carac_especiales <= 3)

def cant_letras_en_cadena(cadena: str) -> int:
    '''
    Cuenta la cantidad de letras (a-z, A-Z) en la cadena proporcionada.
    '''
    return sum(1 for c in cadena if c in ascii_lowercase or c in ascii_uppercase)

def cant_numeros_en_cadena(cadena: str) -> int:
    '''
    Cuenta la cantidad de dígitos (0-9) en la cadena proporcionada.
    '''
    return sum(1 for c in cadena if c.isdigit())

def cant_caracteres_especiales(cadena: str) -> int:
    '''
    Cuenta la cantidad de caracteres especiales permitidos en la cadena.
    '''
    CARACTERES_ESPECIALES = ("!", "@", "~", "/", "#")
    return sum(1 for c in cadena if c in CARACTERES_ESPECIALES)
