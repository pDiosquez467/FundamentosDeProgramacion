# Escribir una clase Cuenta que tenga el siguiente comportamiento:

# c = Cuenta('Pérez')                  
# >>> c.acreditar(100, 'Sueldo')       
# >>> c.extraer(60, 'Shopping')        
# >>> c.saldo()                        
# 40                                   
# >>> print(c)                         
# Cuenta de Pérez
# >>> d = Cuenta('López')
# >>> c.transferir(30, d)
# >>> c.saldo()
# 10
# >>> d.saldo()
# 30
# >>> c.movimientos()
# [('acreditación', 100, 'Sueldo'), ('extracción', 60, 'Shopping'), ('extracción', 30, 'Cuenta de López')]
# >>> d.movimientos()
# [('acreditación', 30, 'Cuenta de Pérez')]
# >>> d.extraer(100, 'Deudas')
# ValueError: Fondos Insuficientes

class Cuenta:
    '''
    Representa una cuenta de banco identificada con el apellido del titular.
    '''

    def __init__(self, titular):
        '''
        Constructor de la clase. Recibe el apellido del titular.
        
        :param titular: Apellido del titular de la cuenta.
        '''
        self.titular = titular
        self._saldo = 0
        self._movimientos = []

    def __str__(self) -> str:
        '''
        Devuelve una cadena de texto con el nombre del titular de la cuenta.
        
        :return: Nombre del titular.
        '''
        return f'Cuenta de {self.titular}'
    
    def transferir(self, monto, cuenta):
        '''
        Transfiere el monto recibido de la cuenta actual a la cuenta dada como parámetro.
        Valida que los fondos sean suficientes.
        
        :param monto: Monto a transferir.
        :param cuenta: Cuenta destino.
        :raises ValueError: Si los fondos son insuficientes.
        '''
        if not self.fondos_suficientes(monto):
            raise ValueError('Fondos Insuficientes')
        self.extraer(monto, str(cuenta))
        cuenta.acreditar(monto, str(self))

    def saldo(self):
        '''
        Devuelve el saldo de la cuenta.
        
        :return: Saldo actual de la cuenta.
        '''
        return self._saldo

    def acreditar(self, monto, movimiento):
        '''
        Acredita el monto recibido en la cuenta, registrando el movimiento.
        
        :param monto: Monto a acreditar.
        :param movimiento: Descripción del movimiento.
        :raises ValueError: Si el monto es negativo.
        '''
        if monto < 0:
            raise ValueError('El monto debe ser mayor o igual a 0')
        self._saldo += monto
        self._movimientos.append(('acreditación', monto, movimiento))

    def extraer(self, monto, movimiento):
        '''
        Extrae el monto recibido de la cuenta, registrando el movimiento.
        Valida que los fondos sean suficientes.
        
        :param monto: Monto a extraer.
        :param movimiento: Descripción del movimiento.
        :raises ValueError: Si los fondos son insuficientes o si el monto es negativo.
        '''
        if monto < 0:
            raise ValueError('El monto debe ser mayor o igual a 0')
        if not self.fondos_suficientes(monto):
            raise ValueError('Fondos Insuficientes')
        
        self._saldo -= monto
        self._movimientos.append(('extracción', monto, movimiento))

    def movimientos(self):
        '''
        Devuelve los movimientos de la cuenta.
        
        :return: Lista de movimientos registrados.
        '''
        return self._movimientos

    def fondos_suficientes(self, monto):
        '''
        Indica si los fondos de la cuenta son mayores o iguales al monto dado.
        
        :param monto: Monto a verificar.
        :return: True si hay fondos suficientes, False en caso contrario.
        '''
        return self.saldo() >= monto
        