# Escribir una función llamada filter, que reciba una función y una lista y devuelva una
# lista con los elementos de la lista recibida para los cuales la función recibida devuelve un
# valor verdadero.

def filter(f, elementos: list) -> list:
    '''
    Recibe una función booleana (predicado) y una lista y devuelve una nueva lista con los elementos de la lista recibida para los cuales la función recibida es verdadera.
    '''
    return [elemento for elemento in elementos if f(elemento)]
