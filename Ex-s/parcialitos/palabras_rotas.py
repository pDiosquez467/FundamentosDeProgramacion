# Escribir una función que pida cadenas al usuario hasta que ingrese una cadena vacía. Debe devolver una lista de las palabras ingresadas. Por ejemplo:

# Cadena: hola co
# Cadena: mo e
# Cadena: stas ?
# Cadena:

# Debe devolver: ['hola', 'como', 'estas', '?']

def solictar_palabras():
    '''
    Solicita al usuario que ingrese cadenas de texto repetidamente hasta que se ingrese una cadena vacía. 
    Luego, concatena todas las cadenas ingresadas en una sola cadena y la divide en una lista de palabras.
    '''
    resultado = ""
    while True:
        cadena = input('Cadena: ')
        if not cadena:
            break
        resultado += cadena
    return resultado.split()

palabras = solictar_palabras()
print(palabras)