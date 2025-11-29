# Implementar una función que recibe el nombre de un archivo, cuyo contenido esta en formato csv, con el ganador del torneo de water polo de cada año, y genere un nuevo archivo con la cantidad de veces que ganó cada equipo. El archivo que se recibe tiene los datos de la forma año,equipoCampeon, de a uno por línea.

# Nota: al finalizar la ejecución de la función (haya ocurrido un error o no), todos los archivos abiertos deben quedar cerrados.

def generar_archivo_equipos_cantidad_campeonatos(ruta_entrada: str, ruta_salida: str):
    '''
    Recibe la ruta a un archivo CSV con el ganador del torneo de waterpolo de cada año
    y genera un nuevo archivo con la cantidad de veces que cada equipo ganó el campeonato.
    
    Parámetros:
    ruta_entrada (str): Ruta del archivo CSV que contiene los ganadores del torneo por año.
    ruta_salida (str): Ruta donde se generará el nuevo archivo con la cantidad de campeonatos por equipo.

    Notas:
    - El archivo de entrada debe tener el formato 'año,equipoCampeon'.
    - Todos los archivos abiertos serán cerrados al finalizar la función, ocurra un error o no.
    '''
    try:
        equipos_campeonatos = contar_campeonatos_por_equipo(ruta_entrada)
        generar_archivo_cantidad_campeonatos_por_equipo(equipos_campeonatos, ruta_salida)
    except Exception as e:
        print(f"Error durante la ejecución: {e}")

def contar_campeonatos_por_equipo(ruta: str) -> dict:
    '''
    Recibe la ruta a un archivo CSV con el ganador del torneo de waterpolo de cada año 
    y devuelve un diccionario donde las claves son los nombres de los equipos y los valores
    son la cantidad de campeonatos que cada equipo ha ganado.
    '''
    equipos = {}
    try:
        with open(ruta, 'r') as archivo_entrada:
            for linea in archivo_entrada:
                _, campeon = linea.strip().split(',')
                equipos[campeon] = equipos.get(campeon, 0) + 1
    except FileNotFoundError:
        print(f"El archivo {ruta} no fue encontrado.")
        raise
    except Exception as e:
        print(f"Ocurrió un error leyendo el archivo: {e}")
        raise

    return equipos

def generar_archivo_cantidad_campeonatos_por_equipo(equipos: dict, ruta: str):
    '''
    Genera un nuevo archivo CSV con la cantidad de veces que cada equipo ha ganado 
    el campeonato de waterpolo a partir de un diccionario que contiene esta información.
    '''
    try:
        with open(ruta, 'w') as archivo_salida:
            for equipo, cantidad in equipos.items():
                archivo_salida.write(f'{equipo},{cantidad}\n')
    except Exception as e:
        print(f"Ocurrió un error al escribir el archivo: {e}")
        raise
   