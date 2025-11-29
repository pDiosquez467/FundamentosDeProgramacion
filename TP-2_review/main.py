import argparse, datetime, random
from logica import obtener_datos, palabras_a_minuscula
from vista import crear_grilla, imprimir_solucion, imprimir_algogrilla, jugar_algogrilla

RUTA_FRASES = 'frases.csv'
RUTA_PALABRAS = 'palabras.csv'

def main():
    '''
    Función "main" del programa. Lanza el juego "Algogrilla".
    '''
    parser = argparse.ArgumentParser(description='Generador de Algogrillas')
    parser.add_argument('-s', '--solucion', action='store_true', help='imprimir la solución')
    parser.add_argument('-n', '--numero', help='número de algogrilla')
    args = parser.parse_args()

    if args.numero and args.numero.isdigit():
        numero_de_algogrilla = int(args.numero)
    else:
        numero_de_algogrilla = int(datetime.datetime.now().timestamp())
    random.seed(numero_de_algogrilla)

    try:
        datos = obtener_datos(RUTA_FRASES, RUTA_PALABRAS)
        palabras, silabas, definiciones = [], [], []
        for palabra, valores in datos['palabras'].items():
            palabras.append(palabra)
            silabas.append(valores[0])
            definiciones.append(valores[1])

        grilla = crear_grilla(palabras)

        if args.solucion:
            imprimir_solucion(numero_de_algogrilla, datos['frase'], datos['autor'], palabras, definiciones)
            return

        imprimir_algogrilla(numero_de_algogrilla, grilla, definiciones, silabas, datos['autor'])
        jugar_algogrilla(grilla, palabras_a_minuscula(palabras), definiciones, silabas, datos['autor'], datos['frase'])
    
    except FileNotFoundError as e:
        print("No se encontró uno de los archivos necesarios para poder jugar 'Algogrilla'.")
        print(f"Detalles del error: {e}")

main()