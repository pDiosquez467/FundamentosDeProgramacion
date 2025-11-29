class _Nodo:
    def __init__(self, dato, prox=None):
        self.dato = dato
        self.prox = prox 

class Pila:
    def __init__(self):
        self.tope = None

    def apilar(self, dato):
        self.tope = _Nodo(dato, self.tope)

    def desapilar(self):
        '''
        Desapila y devuelve el valor que está en el tope.
        Pre: La pila no está vacía.
        '''
        if not self.tope:
            raise ValueError('Pila vacía')
        # assert self.tope, 'Pila vacía' 
        desapilado = self.tope.dato
        self.tope = self.tope.prox
        return desapilado

    def ver_tope(self):
        '''
        Devuelve el valor que está en el tope de la pila.
        Pre: La pila no está vacía.
        '''
        if not self.tope:
            raise ValueError('Pila vacía')
        # assert self.tope, 'Pila vacía'
        return self.tope.dato 

    def esta_vacia(self):
        return not self.tope  