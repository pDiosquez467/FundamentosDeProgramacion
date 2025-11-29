# Escribir la clase Polinomio, utilizando una lista para guardar los coeficientes del mismo. Debe permitir las siguientes operaciones:

# >>> p1 = Polinomio([2, 0, -1, 3])     >>> p1 == Polinomio([2, 0, -1, 3])
# >>> print(p1)                         True
# "2x^3 - x + 3"                        >>> p1 + p2
# >>> p2 = Polinomio([1, 3])            ValueError("No tienen el mismo grado")
# >>> print(p2)                         >>> p3 = p1 + Polinomio([0,1,1,-5])
# "x + 3"                               >>> print(p3)
# >>> p1 == p2                          "2x^3 + x^2 - 2"
# False

# Nota: no es necesario que el resultado de str() sea exactamente como en el ejemplo. Es válido también una representación como 2x^3 - 1x^1 + 3x^0

class Polinomio:
    '''
    Clase para representar polinomios, usando una lista para almacenar los coeficientes.
    
    Atributos:
    coeficientes (list): Lista que guarda los coeficientes del polinomio. El índice 0 corresponde
                         al término de mayor grado y el último índice al término independiente.
    '''
    
    def __init__(self, coeficientes: list):
        '''
        Inicializa un polinomio con los coeficientes dados.
        '''
        self.coeficientes = coeficientes

    def __str__(self) -> str:
        '''
        Retorna una representación en cadena del polinomio, con los términos organizados 
        de mayor a menor grado, omitiendo los términos con coeficiente 0.
        '''
        res = ''
        for indice, coeficiente in enumerate(self.coeficientes):
            exp = len(self.coeficientes) - indice - 1  # Exponente correspondiente al coeficiente
            if coeficiente == 0:
                continue
            # Formato del primer término (sin signo inicial)
            if res == '':
                if exp == 0:  # Caso especial para el término independiente
                    res = f'{coeficiente}'
                elif exp == 1:  # Caso para el término lineal (x^1)
                    res = f'{coeficiente}x'
                else:
                    res = f'{coeficiente}x^{exp}'
            else:
                # Formato para términos siguientes (agregar con signo)
                if coeficiente > 0:
                    res += f' + {coeficiente}'
                else:
                    res += f' - {abs(coeficiente)}'
                
                if exp > 1:
                    res += f'x^{exp}'
                elif exp == 1:
                    res += 'x'
        return res if res else '0'

    def __eq__(self, otro) -> bool:
        '''
        Compara si dos polinomios son iguales, evaluando si tienen el mismo grado y sus coeficientes son idénticos.
        '''
        return self.coeficientes == otro.coeficientes

    def __add__(self, otro):
        '''
        Suma dos polinomios de la misma longitud. Si los polinomios no tienen el mismo grado, 
        levanta un ValueError.
        '''
        if len(self.coeficientes) != len(otro.coeficientes):
            raise ValueError('No tienen el mismo grado.') 
        
        coeficientes_suma = [
            self.coeficientes[i] + otro.coeficientes[i] for i in range(len(self.coeficientes))
        ]
        return Polinomio(coeficientes_suma)
