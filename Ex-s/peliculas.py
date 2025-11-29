def cargar_datos(nombre_archivo):
    '''
    Recibe el nombre de un archivo, cuyo contenido tiene el formato "clave,valor" y devuelve un diccionario con el primer campo como clave y el segundo como lista.
    '''
    peliculas = {}
    with open(nombre_archivo, 'r') as f:
        for linea in f:
            pelicula, genero = tuple(linea.rstrip().split(','))
            peliculas[pelicula] = peliculas.get(pelicula, []) + [genero]

    return peliculas

def guardar_datos(datos, nombre_archivo):
    '''
    Recibe un diccionario (con el mismo formato que la función anterior) y un nombre de archivo y guarda el contenido del diccionario en el archivo, en formato "clave,valor".
    '''
    with open(nombre_archivo, 'w') as f:
        for clave, valores in datos.items():
            for valor in valores:
                f.write(f'{clave},{valor}\n')

datos = cargar_datos('peliculas.txt')
guardar_datos(datos, 'datos_sobre_pelis.txt')