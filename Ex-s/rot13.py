# Escribir una función, llamada rot13, que reciba un archivo de texto de origen y uno de destino, de modo que para cada línea del archivo origen, se guarde una línea cifrada en el archivo destino.

# El algoritmo de cifrado a utilizar será muy sencillo: a cada caracter comprendido entre la a y la z, se le suma 13 (a su posición en el conjunto "a hasta la z") y luego se aplica el módulo 26, para obtener un nuevo caracter.

# Por ejemplo, el contenido del archivo origen es:

# escribir una funcion, rot13
# que reciba un archivo de texto

# El archivo destino debe tener:

# rfpevove han shapvba, ebg13
# dhr erpvon ha nepuvib qr grkgb

def rot13(archivo_origen, archivo_destino):
    '''
    Recibe un archivo de texto de origen y uno de destino, de modo que para cada línea del archivo de origen, se guarde una línea cifrada en el archivo de destino.
    '''
    with open(archivo_origen, 'r') as origen, open(archivo_destino, 'w') as destino:
        for linea in origen:
            destino.write(codificar_rot13(linea))

def codificar_rot13(cadena: str) -> str:
    '''
    Recibe una cadena de caracteres y devuelve una nueva cadena codificada, según el siguiente algoritmo:  
    A cada caracter comprendido entre la a y la z, se le suma 13 (a su posición en el conjunto "a hasta la z") y luego se aplica el módulo 26, para obtener un nuevo caracter.
    '''
    caracteres_codificados = []
    for c in cadena:
        if ord('a') <= ord(c) <= ord('z'):
            codificado = chr((ord(c) - ord('a') + 13) % 26 + ord('a'))
            caracteres_codificados.append(codificado)
        else:
            caracteres_codificados.append(c)
    return ''.join(caracteres_codificados)