from helpers import sumatoria_hasta

def imprimir_numeros_triangulares(cantidad: int) -> None:
    """
    Imprime los primeros `cantidad` números triangulares junto con su valor calculado.

    Un número triangular para un valor `i` se define como la suma de los primeros `i` números enteros.
    Por ejemplo, el 3er número triangular es 1 + 2 + 3 = 6.

    Parámetros:
    cantidad (int): El número de números triangulares a imprimir.

    Imprime:
    La función imprime cada número triangular junto con su valor calculado.
    """
    for i in range(1, cantidad + 1):
        valor_triangulor = sumatoria_hasta(i)
        print(f'{i} - {valor_triangulor}')

def main() -> None:
    """
    Solicita al usuario un número entero `n` y luego imprime los primeros `n` números triangulares.
    
    Captura:
    ValueError: Si el valor ingresado no es un número entero válido.
    """
    try:
        cantidad = int(input('Ingrese un número entero "n". Se imprimirán los primeros "n" números triangulares: '))
        if cantidad < 1:
            raise ValueError('El número debe ser un entero positivo.')
    except ValueError as e:
        print(f'Error: {e}')
        return
    
    imprimir_numeros_triangulares(cantidad)

if __name__ == '__main__':
    main()
