# Escribir una función, llamada cp, que copie todo el contenido de un archivo llamado archivo_origen (sea de texto o binario) a otro llamado archivo_destino, de modo que quede exactamente igual.

# Nota: utilizar archivo.read(bytes) para leer como máximo una cantidad de bytes.

def cp(archivo_origen, archivo_destino):
    '''
    Copia todo el contenido de "archivo_origen" en "archivo_destino", de modo que queda exactamente igual.
    '''
    with open(archivo_origen, 'rb') as origen, open(archivo_destino, 'bw') as destino:
        for linea in origen:
            destino.write(linea)
