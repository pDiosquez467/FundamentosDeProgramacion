# Escribir una función, llamada grep, que reciba una cadena y un archivo e imprima
# las líneas del archivo que contienen la cadena recibida.

def grep(nombre_archivo, cadena):
    '''
    Recibe un archivo y una cadena de caracteres e imprime las líneas del archivo que contienen la cadena recibida.
    '''
    with open(nombre_archivo, 'r') as f:
        for linea in f:
            if cadena in linea:
                print(linea.rstrip())