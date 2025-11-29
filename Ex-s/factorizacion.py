
def descomposicion_factores_primos(k):
    '''
    Recibe un número entero k e imprime su descomposición en factores primos.
    '''
    if k <= 1 or es_primo(k):
        print(k)
        return
    for p in divisores_primos(k):
        n = k
        while not n % p:
            print(p)
            n = n // p


def divisores_primos(k: int) -> list[int]:
    'Devuelve una lista con los divisores primos del número dado.'
    return [p for p in range(2, k // 2 + 1) if not k % p and es_primo(p)]
    
def es_primo(k: int) -> bool:
    '''
    Indica si el número dado es primo.
    '''
    if k <= 1:
        return False
    if k <= 3:
        return True
    for d in range(2, int(k**0.5) + 1):
        if not k % d:
            return False
    return True