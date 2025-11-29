class Vector:
    '''
    Representa un vector en el espacio euclidiano Rn.
    
    Esta clase permite crear un vector a partir de una lista de coordenadas
    y realizar operaciones como la suma de vectores y la multiplicación
    de un vector por un escalar.
    '''

    def __init__(self, coordenadas):
        '''
        Constructor de la clase Vector.
        
        Inicializa un nuevo objeto Vector con las coordenadas dadas.
        '''
        self.coordenadas = coordenadas

    def __str__(self):
        '''
        Representa el vector como una cadena de texto.
        
        Devuelve el contenido del vector en el formato de una lista
        como "[x, y, z]", donde x, y, z son las coordenadas del vector.
        '''
        return str(self.coordenadas) 

    def __add__(self, otro):
        '''
        Suma dos vectores.

        Devuelve un nuevo vector que es la suma de este vector y otro
        vector dado. Ambos vectores deben tener la misma cantidad de
        elementos.
        '''
        if len(self.coordenadas) != len(otro.coordenadas):
            raise Exception('Vectores no tienen la misma cantidad de elementos.')
    
        return Vector([self.coordenadas[i] + otro.coordenadas[i] for i in range(len(self.coordenadas))])

    def __mul__(self, alpha):
        '''
        Multiplica el vector por un escalar.

        Devuelve un nuevo vector cuyas coordenadas son el resultado
        de multiplicar cada una de las coordenadas del vector original
        por el escalar dado.
        '''
        return Vector([coord * alpha for coord in self.coordenadas])