from random import shuffle

def crear_grilla(palabras: list) -> list:
    """
    Recibe una lista de palabras y devuelve una lista con asteriscos del largo de cada palabra.
    """
    grilla = []
    for palabra in palabras:
        grilla.append(['*'] * len(palabra))
    return grilla

def imprimir_solucion(numero_algogrilla: int, frase: str, autor: str, palabras: list, definiciones: list):
    """
    Recibe una lista de palabras junto con una lista de definiciones e imprime por consola la grilla resuelta, con la frase 
    buscada y su correspondiente autor.
    Pre:
        - Las definiciones dadas deben coincidir uno a uno con las palabras dadas.
    """
    solucion = crear_grilla(palabras)
    for indice_palabra_actual, palabra in enumerate(palabras):
        actualizar_grilla(solucion, palabra, indice_palabra_actual)

    print(f"Número de Algogrilla: {numero_algogrilla}")
    print(f"Frase: {frase}")
    print(f'Autor: {autor}')
    print("\nSolución de la Algogrilla:")
    for fila in solucion:
        print(' '.join(fila))
    
    print("\nDefiniciones:")
    for i, definicion in enumerate(definiciones, 1):
        print(f"{i}. {definicion}")
    print()

def imprimir_algogrilla(numero_grilla: int, grilla: list, definiciones: list, silabas: list, autor: str):
    """
    Imprime por pantalla la Algogrilla completa.
    """
    imprimir_numero(numero_grilla)
    imprimir_grilla(grilla)
    imprimir_definiciones(definiciones, [])
    imprimir_silabas(silabas)
    imprimir_autor(autor)

def imprimir_numero(numero_algogrilla: int):
    """
    Recibe el número de grilla e imprime por pantalla el encabezado de la misma.
    """
    print(f"ALGOGRILLA NÚMERO {numero_algogrilla}\n")

def imprimir_grilla(grilla: list):
    """
    Recibe una grilla y la imprime por pantalla de manera legible.
    """
    for indice, fila in enumerate(grilla):
        indice = f'{indice + 1} '
        print(indice,' '.join(fila))

def imprimir_definiciones(definiciones: list, indices_palabras_resueltas):
    """
    Recibe una lista de definiciones y una de índices de palabras resueltas e imprime aquellas definiciones de las palabras que todavía no han sido resueltas, es decir, aquellas cuyos índices no estén en 'indices_palabras_resueltas'.
    """
    print("\nDEFINICIONES")
    for i, definicion in enumerate(definiciones, 1):
        if (i-1) not in indices_palabras_resueltas:
            print(f"{i} {definicion}")

def mezclar_silabas(silabas: list) -> str:
    '''
    Recibe una lista de listas de sílabas, mezcla todas las sílabas y devuelve una cadena con las sílabas separadas por un guion.
    '''
    todas_las_silabas = []
    for sublista in silabas:
        for silaba in sublista:
            todas_las_silabas.append(silaba)
    shuffle(todas_las_silabas)
    return '-'.join(todas_las_silabas)

def imprimir_silabas(lista_silabas: list):
    """
    Imprime por pantalla las sílabas disponibles.
    """
    silabas_mezcladas = mezclar_silabas(lista_silabas)
    print("\nSÍLABAS DISPONIBLES:")
    print(silabas_mezcladas)

def imprimir_autor(autor: str):
    """
    Imprime por consola al autor de la frase buscada.
    """
    print(f"\nAl finalizar leerá una frase de {autor}\n")

def jugar_algogrilla(grilla: list, palabras: list, definiciones: list, silabas: list, autor: str, frase: str):
    """
    Se encarga de la interacción del usuario con la grilla. Recibe todos los datos necesarios para poder construir la Algogrilla y permite, al usuario, interactuar con la misma, validando las entradas de datos y actualizando la grilla para mostrar cuando una palabra es adivinada.
    """
    en_juego = True
    indices_palabras_resueltas = []
    while en_juego:
        num_palabra = input("Ingrese un número de palabra o 0 para terminar: ").strip()

        if num_palabra == '0':
            print("Juego terminado.")
            break
        
        if num_palabra.isdigit() and 1 <= int(num_palabra) <= len(palabras):
            indice_palabra_actual = int(num_palabra) - 1
            
            if indice_palabra_actual in indices_palabras_resueltas:
                print("Ya adivinaste esta palabra. Elegí otra!!")
                continue
            
            palabra_correcta = palabras[indice_palabra_actual] 
            palabra = input("Ingrese la palabra: ").strip()
            
            if palabra.lower() == palabras[indice_palabra_actual].lower():
                print("¡Correcto!")
                indices_palabras_resueltas.append(indice_palabra_actual) 
                actualizar_grilla(grilla, palabra_correcta, indice_palabra_actual)  
                imprimir_grilla(grilla)
                imprimir_definiciones(definiciones, indices_palabras_resueltas)
                imprimir_silabas(silabas)
                
                if len(indices_palabras_resueltas) == len(palabras):
                    print("\n¡Algogrilla resuelta! ¡Ganaste!")
                    print(f"{frase} - {autor}")
                    break
            else:
                print("¡Incorrecto! Intenta nuevamente.")
        else:
            print("Número de palabra inválido. Intente nuevamente.")

def actualizar_grilla(grilla: list, palabra: str, indice_palabra_actual: int):
    """
    Actualiza la grilla para imprimir la palabra adivinada por el jugador.
    """
    for indice_caracter in range(len(palabra)):  
        grilla[indice_palabra_actual][indice_caracter] = palabra[indice_caracter]