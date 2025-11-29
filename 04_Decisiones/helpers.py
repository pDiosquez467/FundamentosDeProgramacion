
def tiene_divisores_propios(numero: int) -> bool:
    """
    Indica si el número dado tiene divisores propios.

    Un divisor propio de un número entero 'n' es un número entero 'k' tal que 1 < k < n y k divide a n.

    Ejemplos:
    >>> tiene_divisores_propios(10)
    True
    >>> tiene_divisores_propios(19)
    False
    >>> tiene_divisores_propios(1)
    False
    >>> tiene_divisores_propios(6)
    True
    """
    for i in range(2, numero // 2 + 1):
        if es_divisible(numero, i):
            return True
    return False 

def es_divisible(numero: int, posible_divisor: int) -> bool:
    "Indica si el primer numero dado es divisible por el segundo número dado."
    if not posible_divisor:
        raise ValueError('No se puede dividir por cero.')
    return not numero % posible_divisor

def extremo_polinomio_grado_2(a: float, b: float, c: float) -> tuple[float, float]:
    """
    Retorna el vértice (extremo) de un polinomio de grado 2, a partir de sus coeficientes.

    Dado un polinomio cuadrático de la forma:
        f(x) = ax^2 + bx + c

    La función calcula el vértice (extremo) del polinomio, que es un punto (x, y) donde
    x es el valor de la variable para el cual el polinomio alcanza su valor máximo o mínimo
    y y es el valor del polinomio en ese punto.

    Parámetros:
    - a (float): Coeficiente del término cuadrático.
    - b (float): Coeficiente del término lineal.
    - c (float): Coeficiente constante.

    Retorna:
    - tuple (float, float): Una tupla que contiene dos valores flotantes:
      - El primer valor es la coordenada x del vértice.
      - El segundo valor es la coordenada y del vértice, calculada como f(x).

    Excepciones:
    - ValueError: Si el coeficiente 'a' es 0, se lanza una excepción porque el polinomio
      no sería de grado 2 en ese caso.

    Ejemplos:
    >>> extremo_polinomio_grado_2(1, -4, 4)
    (2.0, 0.0)
    >>> extremo_polinomio_grado_2(1, 0, -1)
    (0.0, -1.0)
    """
    if a == 0:
        raise ValueError('El coeficiente principal no puede ser 0.')

    # Coordenada x del vértice
    x_vertex = -b / (2 * a)
    # Coordenada y del vértice
    y_vertex = c - (b ** 2 / (4 * a))

    return (x_vertex, y_vertex)
        