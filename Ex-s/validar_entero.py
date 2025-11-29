
def validar_entero(mensaje: str, minimo: int, maximo: int) -> int:
    while True:
        entrada = input(mensaje)
        if not entrada.isdecimal():
            print("Ingrese un número válido")
            continue
        num = int(entrada)
        if minimo <= num <= maximo:
            return num
        print("Número fuera de rango.")
        

num = validar_entero("Ingresa un número entre 1 y 10: ", 1, 10)
print(num)
    
