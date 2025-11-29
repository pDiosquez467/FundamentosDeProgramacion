# Escribir una clase Caja para representar cuánto dinero hay en una caja de un negocio, desglosado por tipo de billete (por ejemplo, en el quiosco de la esquina hay 6 billetes de 500 pesos, 7 de 100 pesos y 4 monedas de 2 pesos).

# Las denominaciones permitidas son 1, 2, 5, 10, 20, 50, 100, 200, 500 y 1000 pesos. Debe comportarse según el siguiente ejemplo:

# >>> c = Caja({500: 6, 300: 7, 2: 4})
# ValueError: Denominación "300" no permitida
# >>> c = Caja({500: 6, 100: 7, 2: 4})
# >>> str(c)
# '{500: 6, 100: 7, 2: 4}'
# >>> c.total()
# 3708
# >>> c.agregar({250: 2})
# ValueError: Denominación "250" no permitida
# >>> c.agregar({50: 2, 2: 1})
# >>> str(c)
# '{500: 6, 100: 7, 50: 2, 2: 5}'
# >>> c.total()
# 3810
# >>> c.quitar({50: 3, 100: 1})
# ValueError: No hay suficientes billetes de denominación "50"
# >>> c.quitar({50: 2, 100: 1})
# 200
# >>> str(c)
# '{500: 6, 100: 6, 2: 5}'
# >>> c.total()
# 3610

# Nota: Si al quitar no hay suficientes billetes de alguna denominación, debe cancelarse toda la transacción y no retirar ningún billete (ver anteúltima llamada a quitar del ejemplo) -->

DENOMINACIONES_PERMITIDAS = [1, 2, 5, 10, 20, 50, 100, 200, 500, 1000]

class Caja:
    '''
    Representa una caja de un negocio indicando cuánto dinero hay en la misma, desglosado por tipo de billete.
    '''

    def __init__(self, billetes: dict):
        '''
        Constructor de la clase Caja. Recibe un diccionario con las denominaciones de los billetes y las cantidades correspondientes.
        
        :param billetes: Diccionario con denominaciones como claves y cantidades como valores.
        :raises ValueError: Si alguna denominación no es válida.
        '''
        self._validar_denominaciones(billetes)
        self.billetes = billetes

    def __str__(self):
        '''
        Devuelve el contenido de la caja en el formato "{denominacion: cantidad}".
        
        :return: String con el contenido de la caja.
        '''
        return f'{self.billetes}'

    def total(self):
        '''
        Devuelve el dinero total de la caja.
        
        :return: Total de dinero en la caja.
        '''
        return sum(denominacion * cantidad for denominacion, cantidad in self.billetes.items())

    def agregar(self, billetes):
        '''
        Agrega billetes a la caja.
        
        :param billetes: Diccionario con las denominaciones y cantidades a agregar.
        :raises ValueError: Si alguna denominación no es válida.
        '''
        self._validar_denominaciones(billetes)
        for denominacion, cantidad in billetes.items():
            self.billetes[denominacion] = self.billetes.get(denominacion, 0) + cantidad

    def quitar(self, billetes):
        '''
        Quita billetes de la caja.
        
        :param billetes: Diccionario con las denominaciones y cantidades a quitar.
        :raises ValueError: Si hay una denominación no válida o no hay suficientes billetes.
        :return: Total de dinero retirado.
        '''
        self._validar_denominaciones(billetes)
        
        if not self._hay_suficientes_billetes(billetes):
            raise ValueError(f'No hay suficientes billetes de denominación')
        
        total = sum(denominacion * cantidad for denominacion, cantidad in billetes.items())
        for denominacion, cantidad in billetes.items():
            self.billetes[denominacion] -= cantidad
            
        self.limpiar()
        return total
    
    def _validar_denominaciones(self, billetes):
        '''
        Valida que todas las denominaciones sean permitidas.
        
        :param billetes: Diccionario con denominaciones a validar.
        :raises ValueError: Si alguna denominación no es válida.
        '''
        invalidas = [denominacion for denominacion in billetes if denominacion not in DENOMINACIONES_PERMITIDAS]
        if invalidas:
            raise ValueError(f'Denominación(s) no permitida(s): {", ".join(map(str, invalidas))}')

    def _hay_suficientes_billetes(self, billetes):
        '''
        Verifica si hay suficientes billetes en la caja para la operación.
        
        :param billetes: Diccionario con denominaciones a verificar.
        :return: True si hay suficientes billetes, False en caso contrario.
        '''
        return all(cantidad <= self.billetes.get(denominacion, 0) for denominacion, cantidad in billetes.items())

    def limpiar(self):
        '''
        Elimina las denominaciones que tienen cero billetes de la caja.
        '''
        self.billetes = {denominacion: cantidad for denominacion, cantidad in self.billetes.items() if cantidad > 0}
