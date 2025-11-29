def leer_primera_linea(nombre_archivo):
    '''
    Devuelve el contenido de la primer línea del archivo dado, sin el salto de línea, si lo tiene.
    '''
    with open(nombre_archivo, 'r') as f:
        return f.readline().rstrip()


def escribir_en_archivo(contenido, nombre_archivo):
    '''
    Escribe el contenido dado en el archivo dado, reemplazando su contenido previo.
    '''
    with open(nombre_archivo, 'w') as f:
        f.write(contenido)

escribir_en_archivo('Hola!!', 'saludo.txt')
print(leer_primera_linea('saludo.txt'))