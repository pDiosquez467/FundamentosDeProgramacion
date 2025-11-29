# Se tiene un archivo de texto que contiene un díálogo entre una cantidad de personas
# desconocida, de manera que cada línea del archivo tiene este formato

# Persona1: una frase de cierta cantidad de palabras
# Persona2: otra frase de cierta cantidad de palabras
# Persona1: volviendo a hablar
# PersonaN: apareciendo con una frase de cierta cantidad de palabras

# (asumir que las frases contienen únicamente palabras, no contienen signos de puntuacion,
# ni numeros, ni ningun caracter que no sean letras o espacios).

# Escribir una funcion que reciba la ruta a un archivo de este tipo y devuelva
# cuantas veces dijo cada palabra cada una de las personas involucradas en el díalogo
# (es decir, debe devolver un diccionario con el siguiente formato:

# { Persona1: { palabra_1: cant_1, palabra_2: cant_2 }, Persona2: { ... } .. }

# Nota: al finalizar la ejecución de la función (haya ocurrido un error o no), todos los archivos abiertos deben quedar cerrados.

def leer_dialogo(nombre_archivo):
    '''
    Recibe la ruta a un archivo de este tipo de texto que contiene un diálogo entre una cantidad de personas desconocida, de manera que cada línea del archivo tiene el siguiente formato: "Personai: otra frase de cierta cantidad de palabras" y devuelva cuántas veces dijo cada palabra cada una de las personas involucradas en el díalogo.
    '''
    d = {}
    with open(nombre_archivo, 'r') as f:
        for linea in f:
            persona, palabras = linea.split(':')
            palabras = palabras.rstrip().split()
            frecuencias = d.get(persona, {})
            for palabra in palabras:
                frecuencias[palabra] = frecuencias.get(palabra, 0) + 1
            d[persona] = frecuencias
    return d

d = leer_dialogo('dialogo.txt')
print(d)