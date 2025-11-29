# Escribir una función que dado un número entero n mayor a 0 y una lista de números enteros, devuelva una nueva lista con los divisores de n que se encuentren en la primera. Si n no cumple las condiciones pedidas, debe devolver una lista vacía. Ejemplo: f([1, 7, 2, -4, 6, 9], 8) → [1, 2, -4]

def divisores_en_de(numeros: list[int], n: int) -> list[int]:
    '''
    Recibe un número n mayor a cero, y una lista de números, y devuelve una nueva lista con los divisores de n
    que se encuentren en la primera. Si n no cumple con las condiciones pedidas, devuelve una lista vacía.
    '''
    if not n > 0:
        return []
    divisores = []
    for pos, numero in enumerate(numeros):
        if not numero:
            print(f'0 detectado en la posición {pos} de la lista.\nNo se puede dividir por cero.')
            continue
        if not n % numero:
            divisores.append(numero)
    return divisores
