# Escribir una función recursiva para replicar los elementos de una lista una cantidad n de veces. Por ejemplo:

# replicar([1, 3, 3, 7], 2) -> ([1, 1, 3, 3, 3, 3, 7, 7])

def replicar(lista: list, replicas: int) -> list:
    '''
    '''
    if not lista:
        return lista
    primer_elemento = lista[0]
    return [primer_elemento]*replicas + replicar(lista[1:], replicas)

print(replicar([1, 3, 3, 7], 2))