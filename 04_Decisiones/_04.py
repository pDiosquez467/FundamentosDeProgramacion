from helpers import extremo_polinomio_grado_2
from cmath import sqrt

# a.

def calcular_extremo_polinomio_segundo_grado(a: float, b: float, c: float) -> str:
    """
    Retorna una cadena indicando el máximo o el mínimo de un polinomio de segundo grado,
    dado por sus coeficientes a, b y c.

    El polinomio tiene la forma:
        f(x) = ax^2 + bx + c

    El vértice del polinomio representa el punto máximo o mínimo dependiendo del signo del
    coeficiente principal 'a':
    - Si a > 0, el vértice es un mínimo.
    - Si a < 0, el vértice es un máximo.

    Parámetros:
    - a (float): Coeficiente del término cuadrático.
    - b (float): Coeficiente del término lineal.
    - c (float): Coeficiente constante.

    Retorna:
    - str: Una cadena que indica si el vértice es un máximo o un mínimo, junto con
      las coordenadas del vértice en formato (x, y).

    Excepciones:
    - ValueError: Si el coeficiente 'a' es 0, se lanza una excepción porque el polinomio
      no sería de segundo grado.

    Ejemplos:
    >>> calcular_extremo_polinomio_segundo_grado(1, -4, 4)
    'Mínimo: (2.0, 0.0)'
    >>> calcular_extremo_polinomio_segundo_grado(-1, 2, -1)
    'Máximo: (1.0, 0.0)'
    """
    if a == 0:
        raise ValueError('El coeficiente principal no puede ser 0.')

    # Obtener el vértice del polinomio
    x_vertex, y_vertex = extremo_polinomio_grado_2(a, b, c)

    # Determinar si es un mínimo o un máximo
    if a > 0:
        return f'Mínimo: ({x_vertex:.2f}, {y_vertex:.2f})'
    return f'Máximo: ({x_vertex:.2f}, {y_vertex:.2f})'

# b.

def calcular_raices_polinomio_segundo_grado(a: float, b: float, c: float) -> tuple[complex, complex]:
    """
    Calcula las raíces de un polinomio de segundo grado ax^2 + bx + c = 0.
    
    Parámetros:
    - a (float): Coeficiente del término cuadrático.
    - b (float): Coeficiente del término lineal.
    - c (float): Coeficiente constante.

    Retorna:
    - tuple[complex, complex]: Una tupla con dos valores que representan las raíces del polinomio.
      Las raíces pueden ser reales o complejas. Si las raíces son iguales, ambos valores en la tupla serán idénticos.

    Excepciones:
    - ValueError: Si el coeficiente 'a' es 0, se lanza una excepción porque el polinomio no sería de segundo grado.
    """
    if a == 0:
        raise ValueError('El coeficiente principal no puede ser 0, ya que el polinomio no sería de segundo grado.')

    discriminante = b**2 - 4*a*c

    # Calculamos las raíces usando cmath.sqrt para manejar discriminantes negativos
    raiz_discriminante = sqrt(discriminante)
    x1 = (-b + raiz_discriminante) / (2 * a)
    x2 = (-b - raiz_discriminante) / (2 * a)

    return x1, x2

# c.

def interseccion_de_rectas(recta1: tuple[float, float], recta2: tuple[float, float]) -> tuple[float, float]:
    """
    Calcula la intersección de dos rectas dadas sus pendientes y ordenadas al origen.

    Las rectas tienen la forma:
        y = m1 * x + b1  (para la primera recta)
        y = m2 * x + b2  (para la segunda recta)

    Donde m1 y m2 son las pendientes y b1 y b2 son las ordenadas al origen.

    Parámetros:
    - recta1 (tuple[float, float]): Tupla (m1, b1) donde m1 es la pendiente de la primera recta y b1 es su ordenada al origen.
    - recta2 (tuple[float, float]): Tupla (m2, b2) donde m2 es la pendiente de la segunda recta y b2 es su ordenada al origen.

    Retorna:
    - tuple[float, float]: Una tupla (x, y) que representa las coordenadas de la intersección de las dos rectas.

    Excepciones:
    - ValueError: Si las rectas son paralelas (tienen la misma pendiente), se lanza una excepción.

    Ejemplos:
    >>> interseccion_de_rectas((2, 3), (-1, 1))
    (2.0, 7.0)
    >>> interseccion_de_rectas((1, 0), (1, 1))
    ValueError: Las rectas son paralelas.
    """
    pendiente1, ordenada1 = recta1
    pendiente2, ordenada2 = recta2

    # Validar que las rectas no sean paralelas
    if pendiente1 == pendiente2:
        raise ValueError('Las rectas son paralelas y no tienen una intersección única.')

    # Cálculo de la intersección
    x_intersec = (ordenada2 - ordenada1) / (pendiente1 - pendiente2)
    y_intersec = pendiente1 * x_intersec + ordenada1

    return x_intersec, y_intersec
 