class _Nodo:
    def __init__(self, dato, prox=None):
        self.dato = dato
        self.prox = prox

class Cola:
    def __init__(self):
        # Invariante:
        # - Si la cola está vacía, ambos son None.
        # - Si la cola no está vacía, ambos no son None.
        self.frente = self.ultimo = None 

    def encolar(self, dato):
        nuevo = _Nodo(dato)
        if not self.frente:
            self.frente = nuevo 
        else:
            self.ultimo.prox = nuevo
        self.ultimo = nuevo 

    def desencolar(self):
        '''
        Desencola y devuelve el elemento del frente de la cola.
        Pre: La cola no está vacía.
        '''
        dato = self.frente.dato
        self.frente = self.frente.prox
        if not self.frente:
            self.ultimo = None
        return dato 
    
    def ver_frente(self):
        '''
        Devuelve el elemento del frente de la cola.
        Pre: La cola no está vacía.
        '''
        return self.frente.dato

    def esta_vacia(self):
        return not self.frente      