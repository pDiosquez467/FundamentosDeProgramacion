from random import choice

def obtener_datos(ruta_frase: str, ruta_palabras: str) -> dict:
    '''
    Recibe dos rutas de archivos. La primera de un archivo donde buscar frases y la segunda uno donde buscar palabras.
    Devuelve un diccionario que contiene la frase seleccionada, su autor y dentro otro diccionario con palabras para cruzar de acuerdo a los requerimientos solicitados, junto con sus sílabas y sus definiciones.
    Pre:
        - El archivo de frases debe contar con el formato:   'frase|columnas|autor'.
        - El archivo de palabras debe contar con el formato: 'palabra|sílabas|definición'. 
    '''
    dicc_frase = seleccionar_frase(ruta_frase)
    dicc_palabras = buscar_palabras(dicc_frase['frase'], dicc_frase['columnas'], ruta_palabras)
    return {
        'frase': dicc_frase['frase'],
        'autor': dicc_frase['autor'],
        'palabras': dicc_palabras
    }

def buscar_palabras(frase: str, columnas: tuple, ruta_palabras: str) -> dict:
    '''
    Recibe una una ruta de un archivo en el cual buscar palabras que se crucen con la frase recibida en las columnas indicadas.
    Devuelve un diccionario cuyas claves son las palabras adecuadas para cruzar y cuyos valores son tuplas con una lista de sílabas y las definiciones correspondientes.
    Pre:
        - El archivo cuya ruta fue recibida debe tener el siguiente formato: 'palabra|sílabas|definición'
    '''
    subfrase1, subfrase2 = partir_frase(cadena_normalizada(frase))
    palabras_cruzadas = {}
    lineas = []
    with open(ruta_palabras, 'r') as entrada:
        for linea in entrada:
            lineas.append(linea)
        for i in range(len(subfrase2)):
            for linea in lineas:
                palabra, silabas, definicion = linea.strip().split('|')
                silabas = silabas.split('-')
                if len(palabra) >= max(columnas[0], columnas[1]) and es_adecuada(
                        palabra, columnas[0], subfrase1[i], columnas[1], subfrase2[i]):
                    if palabra not in palabras_cruzadas:
                        palabras_cruzadas[palabra] = (silabas, definicion)
                    break
        if len(subfrase1) > len(subfrase2):
            for linea in lineas:
                palabra, silabas, definicion = linea.strip().split('|')
                silabas = silabas.split('-')
                if len(palabra) >= columnas[0] and es_adecuada(
                        palabra, columnas[0], subfrase1[-1], -1, ''):
                    if palabra not in palabras_cruzadas:
                        palabras_cruzadas[palabra] = (silabas, definicion)
                    break
    return palabras_cruzadas
    

def seleccionar_frase(ruta_frase: str) -> dict:
    '''
    Selecciona al azar una línea de un archivo que contiene frases de distintos autores, y devuelve un diccionario con la frase, las columnas, el autor como valores.
    Pre:
        - El archivo debe contar con el formato 'frase|columnas|autor'.
    '''
    frases = []
    with open(ruta_frase, 'r') as entrada:
        for linea in entrada:
            frase, columnas, autor = linea.strip().split('|')
            columnas = tuple(map(int, columnas.split(',')))
            frases.append({
                    'frase': frase,
                    'columnas': columnas,
                    'autor': autor 
                 })
    return choice(frases)
    
def es_adecuada(palabra: str, pos1: int, letra1: str, pos2: int, letra2: str):
    '''
    Indica si la palabra recibida tiene la letra "letra1" en la posición "pos1" y la letra "letra2" en la posición "pos2".
    '''
    if not (1 <= pos1 <= len(palabra) and palabra[pos1 - 1] == letra1):
        return False
    if pos2 != -1 and letra2 != '':
        return 1 <= pos2 <= len(palabra) and palabra[pos2 - 1] == letra2
    return True

def partir_frase(frase: str) -> tuple[str, str]:
    '''
    Recibe una frase y la parte a la mitad, devolviendo una tupla con las dos subfrases resultantes. Si la longitud de la frase es impar, la primera subfrase tendrá un caracter más que la segunda.
    '''
    medio = len(frase) // 2
    if len(frase) % 2 == 1:
        medio += 1
    return frase[:medio], frase[medio:]

def cadena_normalizada(cadena: str) -> str:
    '''
    Recibe una cadena de caracteres y devuelve una nueva cadena, en minúscula, que resulta de eliminar de la cadena original caracteres no alfabéticos y acentos. 
    '''
    normalizada = ""
    for c in cadena:
        if c.isalpha():
            c = quitar_acento(c) 
            normalizada += c
    return normalizada.lower()

def quitar_acento(caracter: str) -> str:
    '''
    Recibe un caracter y en caso de que esté acentuado elimina el acento.
    '''
    acentos = {
        'á': 'a', 'é': 'e', 'í': 'i', 'ó': 'o', 'ú': 'u',
        'Á': 'a', 'É': 'e', 'Í': 'i', 'Ó': 'o', 'Ú': 'u',
    }
    return acentos.get(caracter, caracter)

def palabras_a_minuscula(palabras: list) -> list:
    '''
    Recibe una lista de palabras y devuelve una nueva lista con cada una de las palabras de la original, en minúscula.
    '''
    palabras_en_minuscula = []
    for palabra in palabras:
        palabras_en_minuscula.append(palabra.lower())
    return palabras_en_minuscula