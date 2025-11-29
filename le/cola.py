class _Nodo:
	def __init__(self, dato, prox=None):
		self.dato = dato
		self.prox = prox

class _Nodo:
    def __init__(self, dato, prox=None):
        self.dato = dato
        self.prox = prox

class Cola:
    def __init__(self):
        '''
        Invariantes:
        - Si la cola está vacía, ambos son None.
        - Si la cola no está vacía, ambos no son None.
        - Si la cola tiene un solo elemento, ambos apuntan al mismo nodo.
        '''
        self.frente = None
        self.ultimo = None

    def encolar(self, dato):
        nuevo = _Nodo(dato)

        if self.frente is None:
            self.frente = nuevo
        else:
            self.ultimo.prox = nuevo

        self.ultimo = nuevo

    def desencolar(self):
        if not self.frente:
            raise ValueError('Cola vacía')
        dato = self.frente.dato
        self.frente = self.frente.prox 
        return dato
    
    def ver_frente(self):
        if not self.frente:
            raise ValueError('Cola vacía')
        return self.frente.dato

    def esta_vacía(self):
        return self.frente is None
