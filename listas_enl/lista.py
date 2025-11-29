class _Nodo:
    def __init__(self, dato, prox=None):
        self.dato = dato
        self.prox = prox

    def __str__(self):
        return f'{self.dato}'
    
class ListaEnlazada:
    def __init__(self):
        # Invariante: 
        #   - La lista esta vacía >> self.prim = None 
        self.prim = None
        # Invariante: 
        #   - La lista esta vacía >> cant elementos = 0
        self.cant = 0 

    def append(self, dato):
        nuevo = _Nodo(dato)
        if not self.prim:
            self.prim = nuevo 
        else:     
            act = self.prim
            while act.prox:
                act = act.prox
            act.prox = nuevo
        self.cant += 1

    def obtener(self, i):
        if not self.prim:
            raise ValueError('Lista vacía')
        if not (0 <= i <= self.cant - 1):
            raise IndexError('Índice fuera de rango')
        act = self.prim
        for _ in range(i):
            act = act.prox
        return act.dato 

    def __len__(self):
        return self.cant

    def pop(self):
        if not self.prim:
            raise ValueError('Lista vacía')
        act = self.prim
        while act.prox.prox:
            act = act.prox
        act.prox = None 
        
    def __str__(self):
        if not self.prim:
            return 'Lista vacía'
        act = self.prim
        s = ''
        while act:
            s += f'{str(act)} >> '
            act = act.prox
        s += 'FIN'
        return s 