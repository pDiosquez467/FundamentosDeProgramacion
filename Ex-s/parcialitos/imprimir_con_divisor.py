# Escribir un programa que le pida al usuario que ingrese un número entero positivo n y una cadena, e imprima la misma cadena pero con un guión (-) cada n lugares.

# Ejemplo: n = 2, cadena = Esto es un ejemplo.; debe imprimir Es-to- e-s -un- e-je-mp-lo-.

# Ingrese una frecuencia: 2
# Ingrese una frase: Esto es un ejemplo.
# Es-to- e-s -un- e-je-mp-lo-.

# Otro ejemplo: n = 1, cadena = Otra frase devuelta; debe imprimir O-t-r-a- -f-r-a-s-e- -d-e-v-u-e-l-t-a

# Ingrese una frecuencia: 1
# Ingrese una frase: Otra frase devuelta
# O-t-r-a- -f-r-a-s-e- -d-e-v-u-e-l-t-a

def insertar_divisor(n: int, cadena: str) -> str:
    '''
    Devuelve una nueva cadena con un guión (-) insertado cada n lugares.
    '''
    caracteres_modificados = []
    for i in range(0, len(cadena)):
        if i > 0 and not i % n:
            caracteres_modificados.append('-')
        caracteres_modificados.append(cadena[i])
    return ''.join(caracteres_modificados)

def main():
    frecuencia = int(input('Ingrese una frecuencia: '))
    frase = input('Ingrese una frase: ')
    print(insertar_divisor(frecuencia, frase)) 

main()