# La suma digital de un número n es la suma de sus dígitos. Escribir la función recursiva suma_digital(n) que recibe un número entero positivo y devuelve su suma digital. No se permite convertir el número a cadena. Ejemplo: suma_digital(2019) → 12 (porque 2+0+1+9 = 12).

def suma_digital(n: int) -> int:
    '''
    Recibe un número entero positivo y devuelve su suma digital, es decir, la suma de sus dígitos.
    '''
    assert n >= 0, 'El número recibido debe ser mayor o igual a cero.'
    if n == 0:
        return 0
    return n % 10 + suma_digital(n // 10)
