# Realizar una función recursiva en Python que reciba un número entero y devuelva el producto de sus dígitos. Ejemplo: producto_digital(356) → 90.

def producto_digital(n: int) -> int:
    '''
    Recibe un número entero positivo y devuelve el producto de sus dígitos.
    '''
    if n <= 9:
        return n
    return n % 10 * producto_digital(n // 10)
