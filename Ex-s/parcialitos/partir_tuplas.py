# Escribir una función que reciba una lista de tuplas de la forma (n, m) y devuelva dos listas.

#     La primera tendrá los elementos de la primer posicion de las tuplas
#     La segunda, los que estén en la segunda posición.

# Ejemplo:

# >>> partir_tuplas([(1,2),(1,2),(1,2),(8,9)]
# ([1,1,1,8],[2,2,2,9])

def partir_tuplas(tuplas: list[tuple]) -> tuple[list]:
    '''
    Recibe una lista de tuplas de la forma (n, m) y devuelve dos listas. La primera con los elementos de 
    la primer posición de las tuplas. La segunda, con los que están en la segunda posición.
    '''
    # primeros = []
    # segundos = []
    # for n, m in tuplas:
    #     primeros.append(n)
    #     segundos.append(m)

    # primeros = [n for n, _ in tuplas]
    # segundos = [m for _, m in tuplas]

    return [n for n, _ in tuplas], [m for _, m in tuplas]

print(partir_tuplas([(1,2),(1,2),(1,2),(8,9)]))