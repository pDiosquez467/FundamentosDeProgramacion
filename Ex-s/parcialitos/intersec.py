# a. Escribir una función que reciba dos secuencias de elementos y devuelva una lista con los elementos
# que tienen en común, sin repetir ninguno.
# b. Escribir una función que reciba dos secuencias A y B como parémetros e indique si todos los elementos de A
# están en B.

# a.

def interseccion(seq1, seq2) -> list:
    '''
    Recibe dos secuencias de elementos y devuelve una lista con los elementos que tienen en común, sin repetir ninguno.
    '''
    intersec = []
    for elemento in seq1:
        if elemento in seq2 and elemento not in intersec:
            intersec.append(elemento)
    return intersec

# b.

def incluido(A, B) -> bool:
    '''
    Indica si todos los elementos de "A" están en "B"
    '''
    set_B = set(B)
    return all(x in set_B for x in A)