# Escribir una función que reciba una lista de números enteros y devuelva la cantidad de números negativos pares en ella.

# def cantidad_negativos_pares(numeros: list[int]) -> int:
#     '''
#     Recibe una lista de números enteros y devuelve la cantidad de números negativos pares en la misma.
#     '''
#     cant = 0
#     for numero in numeros:
#         if numero < 0 and not numero % 2:
#             cant += 1
#     return cant 

def cantidad_negativos_pares(numeros: list[int]) -> int:
    '''
    Recibe una lista de números enteros y devuelve la cantidad de números negativos pares en la misma.
    '''
    return cantidad_negativos_pares_desde(numeros, 0)

def cantidad_negativos_pares_desde(numeros, desde):
    '''
    Recibe una lista de números enteros y devuelve la cantidad de números negativos pares en la misma desde la posición
    "desde".
    '''
    if desde == len(numeros):
        return 0
    
    cant_negativos_pares = cantidad_negativos_pares_desde(numeros, desde+1)
    return 1 + cant_negativos_pares if (numeros[desde] < 0 and es_par(numeros[desde])) else cant_negativos_pares

def es_par(numero) -> bool:
    'Indica si el número dado es par.'
    return not numero % 2
