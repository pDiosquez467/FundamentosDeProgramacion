# Se cuenta con un archivo en formato csv que guarda información de pasajes de avión, respetando la siguiente estructura: fecha,destino,precio. Escribir una función que dada la ruta del archivo, devuelva un diccionario cuyas claves sean cada uno de los destinos, y el valor asociado a cada clave una tupla (fecha, precio) con el pasaje más barato para el destino.

# Nota: al finalizar la ejecución de la función (haya ocurrido un error o no), todos los archivos abiertos deben quedar cerrados.

def obtener_destinos(ruta: str):
    '''
    Recibe una ruta de un archivo que guarda información de pasajes de avión, respetando la estructura "fecha,destino,precio" y devuelve un diccionario cuyas claves son cada uno de los destinos y el valor asociado a las mismas es una tupla (fecha, precio) con el pasaje más barato para el destino.
    '''
    destinos = {}
    try:
        with open(ruta, 'r') as entrada:
            for linea in entrada:
                linea = linea.strip()
                if not linea:
                    continue  

                try:
                    fecha, destino, precio = linea.split(',')
                    precio = int(precio)
                except ValueError:
                    raise ValueError(f'Formato incorrecto en la línea: {linea}')
                
                actualizar_destinos(destinos, destino, fecha, precio)
                
        return destinos
    
    except FileNotFoundError:
        raise FileNotFoundError('No se encontró el archivo.')
    
    except IOError as e:
        raise IOError(f'Se produjo un error inesperado: {e}')


def actualizar_destinos(destinos: dict, destino: str, fecha: str, precio: int):
    '''
    Actualiza el diccionario "destinos" para guardar el precio más barato asociado a cada destino.
    '''
    if destino not in destinos or precio < destinos[destino][1]:
        destinos[destino] = (fecha, precio) 
