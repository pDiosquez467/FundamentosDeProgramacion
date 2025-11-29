
def agenda(telefonos: dict):
    '''
    Permite al usuario gestionar una agenda de teléfonos. El usuario puede:
    - Consultar números de teléfono existentes.
    - Modificar números de teléfono.
    - Añadir nuevos números de teléfono.
    - Salir del bucle de entrada introduciendo un asterisco '*'.
    '''
    while True:
        nombre = input('Ingrese un nombre (o * para salir): ')
        if nombre == '*':
            break
        if nombre in telefonos:
            print(f'{nombre}: {telefonos[nombre]}')
            modificacion = input('¿Desea modificarlo? (S/N): ')
            if modificacion.upper() == 'S':
                telefono = input('Teléfono nuevo: ')
                telefonos[nombre] = telefono
        else:
            telefono = input('Teléfono: ')
            telefonos[nombre] = telefono

def main():
    '''
    Función principal que inicializa la agenda de teléfonos, 
    llama a la función `agenda` para gestionar la agenda, 
    y luego imprime el contenido final de la agenda.
    '''
    telefonos = {}
    agenda(telefonos)
    print("Contenido final de la agenda:")
    for nombre, telefono in telefonos.items():
        print(f'{nombre}: {telefono}')

if __name__ == "__main__":
    main()
