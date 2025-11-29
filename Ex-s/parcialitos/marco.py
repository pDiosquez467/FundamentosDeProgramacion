# Escribir un programa que pida al usuario que ingrese líneas de texto, hasta que ingrese una línea vacía. El programa deberá imprimir todas las líneas encerradas en un marco. Ejemplo:

# Ingrese una linea o enter para terminar: Hola
# Ingrese una linea o enter para terminar: Mundo
# Ingrese una linea o enter para terminar: en un marco
# Ingrese una linea o enter para terminar:
# ***************
# * Hola        *
# * Mundo       *
# * en un marco *
# ***************

def imprimir_marcado(lineas):
    # Encuentra la longitud máxima de las líneas para el marco
    max_longitud = max(len(linea) for linea in lineas)
    
    # Imprime la línea superior del marco
    print('*' * (max_longitud + 4))
    
    # Imprime cada línea con el marco a su alrededor
    for linea in lineas:
        print(f'* {linea.ljust(max_longitud)} *')
    
    # Imprime la línea inferior del marco
    print('*' * (max_longitud + 4))

def main():
    lineas = []
    while True:
        linea = input("Ingrese una linea o enter para terminar: ")
        if linea == "":
            break
        lineas.append(linea)
    
    imprimir_marcado(lineas)

if __name__ == "__main__":
    main()
