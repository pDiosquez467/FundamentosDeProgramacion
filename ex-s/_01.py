from helpers import factorial

def factoriales(numeros: list[int]) -> None:
    """
    Imprime el factorial de cada número en la lista junto con su número de orden.

    Parámetros:
    numeros (list[int]): Una lista de números enteros para los cuales se calculará el factorial.
    
    Imprime:
    La función imprime el número de orden, el número original y su factorial.
    """
    for index, numero in enumerate(numeros):
        try:
            fact = factorial(numero)
            print(f'{index + 1}. Número: {numero} >> Fact: {fact}')
        except ValueError as e:
            print(f'Error al calcular el factorial de {numero}: {e}')

def main() -> None:
    """
    Solicita al usuario una cantidad de valores, recoge los valores, y luego imprime
    el factorial de cada uno de ellos.
    
    Captura:
    ValueError: Si el valor ingresado no es un entero.
    """
    m = int(input('Ingrese la cantidad de valores a procesar: '))
    numeros = []

    for _ in range(m):
        num = input('Ingrese el valor: ')
        try:
            numeros.append(int(num))
        except ValueError:
            print(f'Error: "{num}" no es un número entero válido.')
    
    print()
    factoriales(numeros)

if __name__ == '__main__':
    main()
       