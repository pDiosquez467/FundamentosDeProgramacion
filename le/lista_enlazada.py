
class _Nodo:
    def __init__(self, dato, prox=None):
        '''
        Constructor de la clase _Nodo. Recibe un dato para almacenar y una referencia al próximo nodo.
        '''
        self.dato = dato
        self.prox = prox 
    
    def __str__(self) -> str:
        '''
        Devuelve una cadena con el dato almacenado en el nodo.
        '''
        return f'{self.dato}'
    
class ListaEnlazada:
    'Representa una lista de elementos.'

    def __init__(self):
        '''
        Crea una instancia de una lista enlazada.
        '''
        self.prim = None
        self.cant = 0 # Invariante de reprensentación de la clase. 

    def append(self, elem):
        '''
        Agrega el elemento recibido en la lista en el último lugar.
        '''
        nuevo = _Nodo(elem)
        if not self.prim:
            self.prim = nuevo
        else:
            act = self.prim
            while act.prox:
                act = act.prox
            act.prox = nuevo
        self.cant += 1

    def pop(self, i=None):
        '''
        Elimina el nodo de la posición i y devuelve el dato contenido.
        Si i está fuera de rango, se levanta la excepción IndexError.
        Si no se recibe la posición, se devuelve el último elemento.
        '''
        if self.esta_vacia():
            raise ValueError('No se puede eliminar un elemento de una lista vacía')
    
        if i is None:
            return self._pop()
    
        if not 0 <= i < self.cant:  # Cambiado a < para que sea exclusivo del rango
            raise IndexError('Debe ser una posición válida')
    
        act = self.prim
    
        if i == 0:
            eliminado = act.dato
            self.prim = act.prox 
        else:
            pos = 0
            while pos < i - 1:
                act = act.prox
                pos += 1
            eliminado = act.prox.dato 
            act.prox = act.prox.prox

        self.cant -= 1
        return eliminado

    def _pop(self):
        '''
        Elimina el último elemento de la lista enlazada y lo devuelve.
        Pre: La lista no debe estar vacía.
        '''
        ant = None 
        act = self.prim
        while act.prox is not None:  # Simplificado el bucle
            ant = act 
            act = act.prox
        
        if ant is None:  # Esto significa que había un solo elemento
            self.prim = None
        else:
            ant.prox = None
        
        self.cant -= 1
        return act.dato


    def insert(self, i, x):
        '''
        Inserta el elemento x en la posición i.
        Si la posición a insertar es menor que cero o mayor que la longitud de la lista, levanta IndexError
        '''
        if not 0 <= i <= self.cant:
            raise IndexError('La posición a insertar debe ser válida.')
        
        if self.cant == i:
            self.append(x)
            return
        
        nuevo = _Nodo(x)
        if i == 0:
            nuevo.prox = self.prim 
            self.prim = nuevo 
        else:
            act = self.prim 
            pos = 0
            while pos < i - 1:
                act = act.prox
                pos += 1
            nuevo.prox = act.prox
            act.prox = nuevo

        self.cant += 1

    def remove(self, x):
        '''
        Borra la primera aparición del valor x en la lista.
        Si x no está en la lista, levanta ValueError.
        '''
        if not self.pertenece(x):
            raise ValueError('El elemento no está en la lista dada')

        ant = None 
        act = self.prim
        while act:
            if act.dato == x:
                if ant is None:
                    self.prim = act.prox 
                else:
                    ant.prox = act.prox
                self.cant -= 1
                return 
            ant = act
            act = act.prox
             


    def pertenece(self, x):
        '''
        Indica si el elemento recibido está en la lista que recibe el mensaje.
        '''
        if self.esta_vacia():
            return False
        act = self.prim
        while act:
            if act.dato == x:
                return True
            act = act.prox
        return False  


    def __str__(self):
        '''
        Devuelve una reprensentación en formato [x,y,z] de la lista enlazada.
        '''
        if self.esta_vacia():
            return '[]'
        res = '['
        act = self.prim
        while act.prox:
            res += f'{act.dato},'
            act = act.prox
        res += f'{act.dato}]'
        return res  
              
            
    def __len__(self):
        '''
        Devuelve la longitud de la lista.
        '''
        return self.cant

    def esta_vacia(self):
        '''
        Indica si la lista dada está vacía.
        '''
        return not self.cant
