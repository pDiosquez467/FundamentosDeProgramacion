def suma_matrices(m1, m2):
    '''
    Devuelve la suma de las matrices dadas por parámetro
    Pre: Las matrices dadas deben poder sumarse.
    '''
    if not len(m1) == len(m2):
        raise ValueError('Las matrices dadas no pueden sumarse.')
    suma = crear_matriz_vacia(len(m1), len(m1[0]))
    for fila in range(len(m1)):
        for col in range(len(m1[fila])):
            suma[fila][col] = m1[fila][col] + m2[fila][col]
    return suma 

def crear_matriz_vacia(nro_filas: int, nro_cols: int) -> list[list]:
    'Crea una matriz vacía de las dimensiones dadas por parámetro.'
    matriz = []
    for _ in range(nro_filas):
        fila = []
        for _ in range(nro_cols):
            fila.append(None)
        matriz.append(fila)
    return matriz 

m1 = [
    [2, 3, 5], 
    [-1, 4, 10]
]

m2 = [
    [1, 4, -5], 
    [1, -4, 5]
]

print(suma_matrices(m1, m2))