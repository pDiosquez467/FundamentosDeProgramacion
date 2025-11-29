# Realizar una función recursiva que elimine los números pares de una lista de Python que contiene únicamente números.

def eliminar_pares(numeros: list) -> list:
    '''
    Elimina todos los números pares de la lista "numeros".
    
    Parámetros:
    numeros (list): Lista de números enteros de la cual se eliminarán los números pares.
    
    Retorna:
    list: La lista modificada, sin los números pares.
    
    Llama a la función auxiliar recursiva "eliminar_pares_hasta" que realiza el proceso.
    '''
    eliminar_pares_hasta(numeros, len(numeros) - 1)
    return numeros

def eliminar_pares_hasta(numeros: list, hasta: int):
    '''
    Función auxiliar recursiva que elimina los números pares de la lista "numeros"
    hasta el índice "hasta".
    
    Parámetros:
    numeros (list): Lista de números enteros de la cual se eliminarán los números pares.
    hasta (int): El índice hasta el cual se realiza el proceso de eliminación.
    
    Precondiciones:
    - 0 <= "hasta" < len(numeros)
    
    Retorna:
    None: Esta función modifica la lista "numeros" directamente.
    '''
    # Caso base: si hasta llega a -1, se ha terminado la recursión
    if hasta == -1:
        return
    
    # Si el número en la posición "hasta" es par, se elimina
    if numeros[hasta] % 2 == 0:
        numeros.pop(hasta)
    
    # Llamada recursiva para procesar el siguiente número (hacia atrás)
    eliminar_pares_hasta(numeros, hasta - 1)

     