# Escribir un programa que pida dos números enteros al usuario (a y b) e imprima los primeros a múltiplos de b.

# El programa debe validar que cada número que ingrese el usuario sea un entero positivo y, en caso de que no lo sea, solicitarlo nuevamente (hasta que se ingrese algo correcto).

# Ejemplo:

# Ingrese el número 'a': 4
# Ingrese el número 'b': 6
# 6
# 12
# 18
# 24

# Ejemplo con números inválidos. Notar que no se pregunta por el número b hasta que a sea válido:

# Ingrese el número 'a': -7
# Ingrese el número 'a': hola
# Ingrese el número 'a': 3
# Ingrese el número 'b': 0
# Ingrese el número 'b': 8
# 8
# 16
# 24

def primeros_multiplos_de(a: int, b: int) -> None:
    '''
    Imprime los primeros "a" múltiplos del número "b" recibido.
    Pre: Los números recibidos deben ser enteros positivos.
    '''
    for i in range(1, a+1):
        print(b * i)

def validar_entero_positivo(etiqueta: str) -> int:
    '''
    Valida el ingreso de un número entero positivo por parte del usuario.
    '''
    while True:
        numero = input(f"Ingrese el número '{etiqueta}': ")
        if numero.isdigit() and int(numero) > 0:
            return int(numero)

def main():
    a = validar_entero_positivo('a')
    b = validar_entero_positivo('b')
    primeros_multiplos_de(a, b)     

main()