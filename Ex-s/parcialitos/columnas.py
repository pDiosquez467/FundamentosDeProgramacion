# Escribir una función que reciba una lista de números y un número n e imprima todos los números de la lista en n columnas ordenados por fila.

# Por ejemplo, si recibe: [1,2,3,4,5,6] y 3 Debe imprimir:

# 1 2 3
# 4 5 6

def imprimir_numeros(numeros: list[int], numero_cols: int) -> None:
    '''
    Imprime los números de la lista en un formato de columnas.
    '''
    for i in range(len(numeros)):
        if i > 0 and not i % numero_cols:
            print()
        print(numeros[i], end=' ')
    print()