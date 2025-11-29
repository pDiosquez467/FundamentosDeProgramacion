# Escribir una función que reciba una tupla de elementos e indique si se encuentran
# ordenados de menor a mayor o no.

def estan_ordenados(elementos: tuple) -> bool:
    'Indica si la tupla de elementos dada está ordenada de menor a mayor.'
    if len(elementos) <= 1:
        return True
    return elementos[0] < elementos[1] and estan_ordenados(elementos[1:])

def estan_ordenados_v(elementos: tuple) -> bool:
    'Indica si la tupla de elementos dada está ordenada de menor a mayor.'
    if len(elementos) <= 1:
        return True
    for i in range(len(elementos)-1):
        if elementos[i] >= elementos[i+1]:
            return False 
    return True 
