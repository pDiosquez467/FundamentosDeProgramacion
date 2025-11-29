# Escribir un programa que le pida al usuario que ingrese un número entero positivo n y una cadena, e imprima la misma cadena pero con un guión (-) cada n lugares.

# Ejemplo: n = 2, cadena = Esto es un ejemplo.; debe imprimir Es-to- e-s -un- e-je-mp-lo-.

def separar(cadena: str, n: int) -> str:
    '''
    Inserta un guión (-) en la cadena cada n caracteres.
    '''
    res = []
    i = 0
    temp = ''
    for c in cadena:
        if i > 0 and not i % n:
            res.append(temp)
            temp = ''
        temp += c
        i += 1
    res.append(temp)  # Añadir el último fragmento que quedó en `temp`.
    return '-'.join(res)


def separar_v(cadena: str, n: int) -> str:
    '''
    Inserta un guión (-) en la cadena cada n caracteres utilizando una técnica basada en cortes.

    Divide la cadena `cadena` en fragmentos de tamaño `n` y los une con guiones (-).
    '''
    separados = []
    for i in range(0, len(cadena), n):
        separados.append(cadena[i:i+n])  
    return '-'.join(separados) 

        


print(separar_v('Esto es un ejemplo', 2))
