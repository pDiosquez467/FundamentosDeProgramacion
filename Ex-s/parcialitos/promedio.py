# Escribir una funcion que dado un número K y una matriz de números representada como una lista de listas devuelva los números de filas (empezando del 0) cuyos promedios (de los números de esa fila) sean mayores a K.

# Ejemplo: si la función recibe un K = 5 y la matriz:

# [
#     [7, 6, 5],
#     [10, -6, 5],
#     [9, 8, 4],
# ]

# Entonces debe devolver [0, 2], pues el promedio de la fila 0 es 6 y de la fila 2 es 7, mientras que el de la fila 1 es 3.

def promedios_de_filas_mayores_a(matriz: list[list[int]], K: int) -> list[int]:
    '''
    Devuelve los índices de las filas cuya media es mayor que K.
    '''
    filas = []
    for i in range(len(matriz)):
        if obtener_promedio(matriz[i]) > K:
            filas.append(i)
    return filas 

def obtener_promedio(numeros: list[int]) -> float:
    '''
    Devuelve el promedio de una lista de números enteros.
    '''
    if not numeros:
        return 0
    return sum(numeros) / len(numeros) 
