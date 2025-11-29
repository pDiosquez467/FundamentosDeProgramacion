class ListaEnlazada:

    def pop(self, i=None):
        '''
        Elimina el nodo de la posición i, y devuelve el dato contenido.
        Si i está fuera de rango, se levanta la excepción IndexError.
        Si no se recibe la posición, devuelve el último elemento.
        '''
        if i is None:
            i = self.cant - 1
        
        if i < 0 or i >= self.cant:
            raise IndexError('Índice fuera de rango')

        if i == 0:
            dato = self.prim.dato
            self.prim = self.prim.prox
        else:
            n_ant = self.prim
            n_act = self.prim.prox
            for _ in range(1, i):
                n_ant = n_act
                n_act = n_act.prox
            
            dato = n_act.dato
            n_ant.prox = n_act.prox
        
        self.cant -= 1
        return dato 


    def insert(self, i, x):
        '''
        Inserta el elemento x en la posición i.
        Si la posición a insertar es menor que cero o mayor 
        que la longitud de la lista, levanta IndexError
        '''
        if not self.prim:
            if not i:
                self.prim = _Nodo(x)
            else:
                raise IndexError()
        else:
            if not 0 <= i <= self.cant -1:
                raise IndexError()
            act = self.prim 
            for _ in range(i-1):
                act = act.prox
            act.prox = _Nodo(x, act.prox)
        self.cant += 1


    def remove(self, x):
        '''
        Borra la primera aparición del valor x en la lista.
        Si x no está en la lista, levanta ValueError.
        '''
        if self.index(x) == -1:
            raise ValueError()
        # self.pop(self.index(x))
        act = self.prim
        while act.prox:
            if act.prox.dato == x:
                act.prox = act.prox.prox
                break
            act = act.prox  
        self.cant -= 1

    def index(self, x):
        if self.prim:
            act = self.prim
            i = 0
            while act:
                if act.dato == x:
                    return i
                act = act.prox
                i += 1
        return -1 


    def __init__(self):
        # prim es un _Nodo o None
        self.prim = None
        self.cant = 0


    def append(self, dato):
        nuevo = _Nodo(dato)
        if not self.prim:
            self.prim = nuevo
        else:
            act = self.prim
            while act.prox:
                act = act.prox
            # act es el ultimo nodo
            act.prox = nuevo
        self.cant += 1

    def __str__(self):
        if not self.prim:
            return '[]'
        s = '['
        act = self.prim 
        while act.prox:
            s += f'{act.dato}, '
            act = act.prox
        s += f'{act.dato}]'
        return s 
     
    def __len__(self):
        return self.cant

class _Nodo:
    def __init__(self, dato, prox=None):
        self.dato = dato
        self.prox = prox