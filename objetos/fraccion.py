from math import gcd

class Fraccion:
    '''
    Clase para representar una fraccion entre dos numeros
    '''

    def __init__(self, num, den):
        '''
        Inicializa la fraccion dado el numerador y el denominador
        '''
        self.num = num 
        self.den = den 

    def __str__(self):
        '''
        Cadena de la fraccion con el formato `num/den`
        '''
        return f'{self.num}/{self.den}'

    def simplificar(self):
        '''
        Modifica la misma fraccion para que el numerador y
        el denominador estén simplificados
        '''
        mcd = gcd(self.num, self.den)
        self.num = self.num // mcd
        self.den = self.den // mcd 
        return self 


    def __add__(self, f2):
        '''
        Devuelve una nueva fraccion, dada por la suma
        entre la fraccion actual y `f2`.
        La fraccion resultante es simplificada.
        '''
        return Fraccion(
            self.num * f2.den + self.den * f2.num,
            self.den * f2.den 
        ).simplificar()

    def __mul__(self, f2):
        '''
        Devuelve una nueva fraccion, dada por la
        multiplicacion entre la fraccion actual y `f2`.
        La fraccion resultante es simplificada.
        '''
        return Fraccion(
            self.num * f2.num, 
            self.den * f2.den
        ).simplificar()