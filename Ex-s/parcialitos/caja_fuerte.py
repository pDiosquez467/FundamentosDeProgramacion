# Se debe modelar el funcionamiento de una caja fuerte. Para ello, se debe implementar una función que recibe la clave numérica que desbloquea la caja fuerte y la máxima cantidad de intentos que puede intentar, y que le pida al usuario que vaya ingresando los valores de la clave de a un dígito por vez. Si el usuario ingresa en algún momento un dígito que no es correcto, se le debe informar al usuario y el mismo debe volver a ingresar toda la clave de a un dígito por vez. Si después de la máxima cantidad de intentos el usuario no ingresó la clave correcta, se le debe informar que se le acabaron los intentos y la función debe terminar su ejecución. En cualquier caso la función debe devolver un valor booleano que indique si la caja fuerte fue abierta exitosamente o no.

def desbloquear_caja(clave, intentos) -> bool:
    '''
    Recibe una clave numérica que desbloquea la caja fuerte y la máxima cantidad de intentos que puede el usuario utilizar, y le pide a éste que vaya ingresando los valores de la clave de a un dígito por vez. Devuelve un valor booleano indicando si la caja fuerte fue abierta exitosamente o no.
    '''
    clave = str(clave)
    while True:
        if intentos == 0:
            print('Se terminaron los intentos.')
            return False 
        
        print('Ingrese los valores de la clave de a un dígito por vez.')
        pos = 0
        while True:
            if pos == len(clave):
                print(f'Clave correcta. Acceso concedido.')
                return True

            valor = input('Valor: ')
            if not valor.isdigit() or len(valor) != 1:
                print('Por favor, ingrese un solo dígito.')
                continue

            if valor != clave[pos]:
                intentos -= 1
                print(f'Valor equivocado. Intente de nuevo desde el principio por favor.\nNúmero de intentores restantes: {intentos}')
                break
            pos += 1

def desbloquear_caja_v(clave, intentos) -> bool:
    '''
    Recibe una clave numérica que desbloquea la caja fuerte y la máxima cantidad de intentos que puede el usuario utilizar, 
    y le pide a éste que vaya ingresando los valores de la clave de a un dígito por vez. 
    Devuelve un valor booleano indicando si la caja fuerte fue abierta exitosamente o no.
    '''
    clave = str(clave)
    
    while intentos > 0:
        print('Ingrese los valores de la clave de a un dígito por vez.')
        indice_actual = 0
        
        while indice_actual < len(clave):
            valor = input('Valor: ')
            
            if not valor.isdigit() or len(valor) != 1:
                print('Por favor, ingrese un solo dígito.')
                continue
            
            if valor != clave[indice_actual]:
                intentos -= 1
                print(f'Valor equivocado. Intente de nuevo desde el principio por favor.\nNúmero de intentos restantes: {intentos}')
                break
            
            indice_actual += 1
            
        if indice_actual == len(clave):
            print('Clave correcta. Acceso concedido.')
            return True
    
    print('Se terminaron los intentos.')
    return False
