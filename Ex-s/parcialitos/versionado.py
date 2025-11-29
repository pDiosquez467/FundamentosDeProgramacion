# Se cuenta con un sistema de versionado de software que identifica a cada versión con tres números mayores o iguales a cero, (x, y, z) de la forma x.y.z. A mayor valor de x, más reciente es la versión. En caso de igualdad en x, el mayor valor de y determina la más reciente y, si el valor de y también coincide, el valor a considerar es el z.

# Se pide realizar una función que, dadas dos versiones representadas como cadenas de caracteres devuelva 1 si la primera versión recibida es mayor, 0 si son iguales y -1 si la segunda es mayor. Ejemplo:

# >>> comparar_versiones(“0.1.1”, “1.0.4”)
# -1
# >>> comparar_versiones(“1.10.4”, “1.2.4”)
# 1
# >>> comparar_versiones(“1.1.4”, “1.1.4”)

def comparar_versiones(version1: str, version2: str) -> int:
    """
    Compara dos versiones de software representadas como cadenas en formato x.y.z.

    La función evalúa la versión más reciente basándose en el valor de cada componente
    en el orden: mayor versión principal (x), luego la secundaria (y), y finalmente el parche (z).
    """
    version1 = transformar_a_enteros(version1)
    version2 = transformar_a_enteros(version2)

    for i in range(len(version1)):
        if version1[i] > version2[i]:
            return 1
        elif version1[i] < version2[i]:
            return -1
    return 0


def transformar_a_enteros(version: str) -> tuple[int]:
    """
    Convierte una versión representada como una cadena en formato x.y.z a una tupla de enteros.

    La función divide la cadena de la versión en sus componentes separados por puntos y 
    los convierte en enteros, retornando una tupla con estos valores.
    """
    return tuple([int(numero) for numero in version.split('.')])

print(comparar_versiones("0.1.1", "1.0.4"))
#-1
print(comparar_versiones("1.10.4", "1.2.4"))
#1
print(comparar_versiones("1.1.4", "1.1.4"))
#0
