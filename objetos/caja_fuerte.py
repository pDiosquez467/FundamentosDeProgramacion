# Implementar la clase CajaFuerte que reproduzca el siguiente comportamiento:

# >>> caja = CajaFuerte(9158)
# >>> caja.esta_abierta()
# False
# >>> caja.guardar("pulsera")
# Exception: La caja fuerte está cerrada
# >>> caja.abrir(1234)
# Exception: La clave es inválida
# >>> caja.abrir(9158)
# >>> caja.esta_abierta()
# True
# >>> caja.guardar("pulsera")
# >>> caja.guardar("reloj de oro")
# Exception: No se puede guardar más de una cosa
# >>> caja.cerrar()
# >>> caja.sacar()
# Exception: La caja fuerte está cerrada
# >>> caja.abrir(9158)
# >>> caja.sacar()
# 'pulsera'
# >>> caja.sacar()
# Exception: No hay nada para sacar

class CajaFuerte:
    '''
    Representa una caja fuerte que tiene una clave de acceso y sólo puede guardar de a un elemento a la vez.
    '''

    def __init__(self, clave):
        '''
        Constructor de la clase CajaFuerte. Recibe una clave de acceso a la caja.
        Por defecto, la caja se inicializa cerrada y vacía.

        :param clave: La clave de acceso a la caja fuerte.
        '''
        self.clave = clave
        self.estado = False  # Representa que la caja está cerrada.
        self.objeto = None  # Representa el objeto almacenado, si lo hay.

    def esta_abierta(self):
        '''
        Indica si la caja fuerte está abierta.
        
        :return: True si la caja está abierta, False en caso contrario.
        '''
        return self.estado

    def esta_vacia(self):
        '''
        Indica si la caja fuerte está vacía.
        
        :return: True si la caja está vacía, False en caso contrario.
        '''
        return self.objeto is None

    def guardar(self, objeto: str):
        '''
        Guarda un objeto en la caja, siempre que la caja esté abierta y vacía.
        
        :param objeto: El objeto a guardar.
        :raises Exception: Si la caja está cerrada o si ya hay un objeto almacenado.
        '''
        if not self.esta_abierta():
            raise Exception('La caja fuerte está cerrada')

        if not self.esta_vacia():
            raise Exception('No se puede guardar más de una cosa')

        self.objeto = objeto

    def abrir(self, clave):
        '''
        Abre la caja si la clave recibida es correcta.
        
        :param clave: La clave para abrir la caja.
        :raises Exception: Si la clave es inválida.
        '''
        if self.clave != clave:
            raise Exception('La clave es inválida')
        self.estado = True

    def cerrar(self):
        '''
        Cierra la caja fuerte.
        '''
        self.estado = False

    def sacar(self):
        '''
        Saca el objeto de la caja fuerte, siempre que ésta esté abierta.
        
        :return: El objeto sacado de la caja.
        :raises Exception: Si la caja está cerrada o si está vacía.
        '''
        if not self.esta_abierta():
            raise Exception('La caja fuerte está cerrada')

        if self.esta_vacia():
            raise Exception('No hay nada para sacar')

        removido = self.objeto
        self.objeto = None  # Limpia el objeto al sacarlo.
        return removido
