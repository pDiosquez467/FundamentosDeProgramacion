# Sea la siguiente operación, aplicable a cualquier número entero positivo:

#     Si el número es par, se divide por 2.
#     Si el número es impar, se multiplica por 3 y se suma 1.

# La conjetura de Collatz dice que, para cualquier número con el que comencemos, si aplicamos la operación sucesivamente, siempre alcanzaremos el número 1. Escribir la función recursiva collatz(n) que imprime la secuencia de operaciones comenzando desde el número n, y terminando en el número 1.

# Ejemplo:

# >>> collatz(5)
# 5
# 16
# 8
# 4
# 2
# 1

def collatz(n):
    '''
    Imprime la secuencia de operaciones de la conjetura de Collatz comenzando desde el número recibido.
    Pre: El número recibido debe ser mayor a cero.
    '''
    assert n > 0, 'El número dado debe ser > 0'
    print(n)
    if n == 1:
        return 
    if not n % 2:
        return collatz(n // 2)
    return collatz(3 * n + 1)

collatz(5)