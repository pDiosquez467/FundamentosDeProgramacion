def fibo(n: int) -> int:
    """
    Devuelve el enésimo número de la secuencia de Fibonacci.

    Args:
        n (int): El índice del número de Fibonacci que se desea calcular.

    Returns:
        int: El número de Fibonacci correspondiente al índice n.
    """
    return _fibo(n, {})

def _fibo(n: int, fibonacci: dict) -> int:
    """
    Calcula el número de Fibonacci para el valor dado de n usando memoización en un diccionario.

    Args:
        n (int): El índice del número de Fibonacci a calcular.
        fibonacci (dict): Diccionario para almacenar resultados de Fibonacci ya calculados.

    Returns:
        int: El número de Fibonacci correspondiente al índice n.
    """
    if n in fibonacci:
        return fibonacci[n]
    if n <= 1:
        fibonacci[n] = n
    else:
        fibonacci[n] = _fibo(n-1, fibonacci) + _fibo(n-2, fibonacci)
    return fibonacci[n]
