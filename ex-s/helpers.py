def factorial(n: int) -> int:
    """
    Calcula el factorial de un número entero no negativo.

    El factorial de un número entero no negativo `n` se define como el producto 
    de todos los enteros positivos menores o iguales a `n`. Se denota como `n!`.
    
    Ejemplo:
    >>> factorial(5)
    120
    
    >>> factorial(0)
    1

    Parámetros:
    n (int): Un número entero no negativo del cual se calculará el factorial.

    Retorna:
    int: El factorial de `n`.

    Levanta:
    ValueError: Si `n` es un número entero negativo.
    """
    if n < 0:
        raise ValueError("El número debe ser no negativo.")
    
    fact = 1
    for i in range(1, n + 1):
        fact *= i
    return fact

def sumatoria_hasta(hasta: int) -> int:
    """
    Calcula la suma de todos los números enteros desde 0 hasta el número especificado inclusive.

    La suma se calcula como la suma de todos los enteros desde 0 hasta `hasta` (ambos inclusive).
    Esta es una suma aritmética simple.

    Ejemplo:
    >>> sumatoria_hasta(5)
    15
    
    >>> sumatoria_hasta(0)
    0

    Parámetros:
    hasta (int): El número entero hasta el cual se sumarán todos los números desde 0.
    
    Retorna:
    int: La suma de todos los números enteros desde 0 hasta `hasta` inclusive.

    Levanta:
    ValueError: Si `hasta` es un número entero negativo.
    """
    if hasta < 0:
        raise ValueError("El número debe ser no negativo.")
    return sum(range(hasta + 1))
 