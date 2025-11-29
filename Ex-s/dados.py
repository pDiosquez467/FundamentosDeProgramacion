import random

def contar_resultados_dados(n):
    '''
    Simula tirar un dado de seis caras n veces y cuenta la frecuencia de cada resultado.
    '''
    resultados = {}
    for _ in range(n):
        tirar_dado_y_actualizar_resultados(resultados)
    return resultados

def tirar_dado_y_actualizar_resultados(resultados: dict) -> None:
    '''
    Simula una tirada de dado y actualiza el diccionario de resultados.
    '''
    tirada = random.randint(1, 6)
    actualizar_diccionario(tirada, resultados)

def actualizar_diccionario(clave, diccionario: dict) -> None:
    '''
    Actualiza el diccionario con el nuevo resultado del dado.
    '''
    if clave in diccionario:
        diccionario[clave] += 1
    else:
        diccionario[clave] = 1

print(contar_resultados_dados(1000))
