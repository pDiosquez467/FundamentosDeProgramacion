# Escribir una función que reciba el nombre de un archivo, el cual en cada línea tiene un nombre y una
# edad, separados por una coma. Devolver en forma de tupla la edad más alta y una lista de nombres de todas
# las personas que tienen dicha edad. Se puede abrir y recorrer el archivo sólo una vez y el mismo no entra en memoria.

# Nota: al finalizar la ejecución de la función (haya ocurrido un error o no), todos los archivos abiertos
# deben quedar cerrados.

def buscar_nombres_de_mayores(nombre_archivo):
    '''
    Recibe el nombre de un archivo, el cual tiene en cada línea un nombre y una edad, separados por una coma. Devuelve una 
    tupla con la edad más alta, y una lista de nombres de todas las personas que tienen dicha edad.
    '''
    with open(nombre_archivo, 'r') as f:
        nombres = []
        edad_mas_alta = None
        for linea in f:
            linea = linea.rstrip().split(',')
            nombre = linea[0]
            edad = int(linea[1])
            
            if edad_mas_alta is None:
                edad_mas_alta = edad

            if edad > edad_mas_alta:
                edad_mas_alta = edad
                nombres = [nombre]
            elif edad == edad_mas_alta:
                nombres.append(nombre)
    return edad_mas_alta, nombres

