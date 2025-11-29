# Ya sabemos que la implementación recursiva del cálculo del número de Fibo-
# nacci (Fn = Fn−1 + Fn−2, F0 = 0, F1 = 1) es ineficiente porque muchas de las ramas calculan

# reiteradamente los mismos valores.

# Escribir una función fibonacci(n) que calcule el enésimo número de Fibonacci de forma re-
# cursiva pero que utilice un diccionario para almacenar los valores ya computados y no compu-
# tarlos más de una vez.

# Nota: Será necesario implementar una función wrapper para cumplir con la firma de la fun-
# ción pedida.

def fibo(n: int) -> int:
    '''
    Devuelve el enésimo número de Fibonacci.
    Pre: El número recibido debe ser un número mayor o igual a cero.
    '''
    assert n >= 0, 'El número recibido debe ser mayor o igual a cero.'
    return _fibo(n, {})

def _fibo(n: int, fibonacci: dict) -> int:
    '''
    Devuelve el nésimo número de Fibonacci usando un diccionario para almacenar los valores ya computados
    y no computarlos más de una vez.
    '''
    if n in fibonacci:
        return fibonacci[n]
    if n <= 1:
        fibonacci[n] = n
    else:
        fibonacci[n] = _fibo(n-1, fibonacci) + _fibo(n-2, fibonacci)
    return fibonacci[n]
