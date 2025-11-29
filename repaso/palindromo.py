# Escribir una función recursiva que reciba una cadena (sin espacios), y devuelva un booleano indicando si la cadena es o no un palíndromo.

def es_palindromo(cadena: str) -> bool:
    '''
    Verifica si la cadena recibida es un palíndromo.

    Un palíndromo es una palabra o frase que se lee igual de izquierda a derecha 
    que de derecha a izquierda, ignorando espacios y diferencias entre mayúsculas 
    y minúsculas.

    Parámetros:
    cadena (str): La cadena de entrada, sin espacios o con espacios que se ignoran.

    Retorna:
    bool: True si la cadena es un palíndromo, False en caso contrario.

    Ejemplo:
    >>> es_palindromo('Anilina')
    True
    >>> es_palindromo('Hola')
    False
    '''
    cadena = normalizar_cadena(cadena)
    return _es_palindromo(cadena, 0, len(cadena) - 1)

def _es_palindromo(cadena: str, inicio: int, fin: int) -> bool:
    '''
    Función auxiliar recursiva que verifica si una cadena es un palíndromo entre 
    los índices dados.

    Parámetros:
    cadena (str): La cadena normalizada que se evalúa.
    inicio (int): El índice inicial de la porción de cadena que se evalúa.
    fin (int): El índice final de la porción de cadena que se evalúa.

    Retorna:
    bool: True si la subcadena entre los índices inicio y fin es un palíndromo, 
    False en caso contrario.
    '''
    if inicio >= fin:
        return True  
    return cadena[inicio] == cadena[fin] and _es_palindromo(cadena, inicio + 1, fin - 1)

def normalizar_cadena(cadena: str) -> str:
    '''
    Normaliza la cadena de entrada.

    Convierte la cadena a minúsculas y elimina los espacios en blanco para realizar 
    la verificación del palíndromo de manera insensible a mayúsculas y sin tener 
    en cuenta los espacios.

    Parámetros:
    cadena (str): La cadena de entrada a normalizar.

    Retorna:
    str: La cadena normalizada, sin espacios y en minúsculas.
    
    Ejemplo:
    >>> normalizar_cadena('Anita lava la tina')
    'anitalavalatina'
    '''
    return ''.join([c.lower() for c in cadena if c.isalnum()])  # Solo letras y números