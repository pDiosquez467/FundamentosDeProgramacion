# La suma digital de un número n es la suma de sus dígitos. Escribir la función recursiva suma_digital(n) que recibe un número entero positivo y devuelve su suma digital. No se permite convertir el número a cadena. Ejemplo: suma_digital(2019) → 12 (porque 2+0+1+9 = 12).

def suma_digital(n: int) -> int:
    '''
    Recibe un número entero positivo y devuelve su suma digital.
    '''
    if not n:
        return n
    return suma_digital(n // 10) + (n % 10) 