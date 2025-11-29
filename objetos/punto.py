# Escribir una clase para representar un punto en dos dimensiones. La clase debe tener los siguientes métodos:

#     Un constructor que reciba sus dos coordenadas y las asigne a los atributos x e y del objeto (para los fines de este ejercicio, no hace falta validar que estos sean números).
#     distancia(otro): devuelve la distancia entre el mismo punto y otro.
#     restar(otro): devuelve un punto que resulta de la resta entre el mismo punto y otro.
#     norma(): devuelve la norma del vector dado por el punto.

# Ejemplo de ejecución:

# >>> p = Punto(5, 7)
# >>> q = Punto(2, 3)
# >>> r = p.restar(q)
# >>> (r.x, r.y)
# (3, 4)
# >>> r.norma()
# 5.0
# >>> q.distancia(r)
# 1.41421356237

class Punto:
    """
    Representación de un punto en el plano en
    coordenadas cartesianas (x, y)
    """

class Punto:
    """
    Representación de un punto en el plano en
    coordenadas cartesianas (x, y)
    """

    def __init__(self, x, y):
        """
        Constructor de Punto. x e y deben ser numéricos
        """
        self.x = x 
        self.y = y
    
    
    def distancia(self, otro):
        """
        Devuelve la distancia entre ambos puntos.
        """
        dx = self.x - otro.x
        dy = self.y - otro.y
        return (dx**2 + dy**2)**0.5


    def restar(self, otro):
        """
        Devuelve el Punto que resulta de la resta
        entre dos puntos.
        """
        rx = self.x - otro.x 
        ry = self.y - otro.y 
        return Punto(rx, ry)


    def norma(self):
        """
        Devuelve la norma del vector que va desde el origen
        hasta el punto.
        """
        return self.distancia(Punto(0, 0))