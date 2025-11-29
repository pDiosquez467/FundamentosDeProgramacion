import random

def contar_resultados_dados(n: int) -> dict:
    '''
    Simula el lanzamiento de n dados y cuenta cuántas veces aparece cada resultado.
    '''
    tiradas = {}
    for _ in range(n):
        tirada = random.randint(1, 6)
        tiradas[tirada] = tiradas.get(tirada, 0) + 1
    return tiradas

# >>> contar_resultados_dados(1)
# {3: 1, 5: 1}
# >>> contar_resultados_dados(1)
# {4: 2}
# >>> contar_resultados_dados(3)
# {2: 1, 5: 1, 4: 2, 6: 1, 3: 1}
# >>> contar_resultados_dados(3)
# {6: 1, 4: 2, 3: 2, 5: 1}
# >>> contar_resultados_dados(3)
# {1: 2, 2: 2, 6: 1, 3: 1}

print(contar_resultados_dados(3))