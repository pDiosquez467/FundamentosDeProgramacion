# Escribir una clase Angulo(grado, minuto, segundo) que replique el siguiente comportamiento. Recordar que los minutos y los segundos van de 0 a 59.

# >>> a1 = Angulo(365, 61, -1)                        >>> a1.sumar_segundos(-3)
# ValueError: El angulo es inválido                   ValueError: No se puede restar segundos
# >>> a1 = Angulo(365, 7, 43)                         >>> a2 = Angulo(367, 9, 20)
# >>> print(a1)                                       >>> a1.diferencia_en_segundos(a2)
# 365° 7' 43''                                        3667
# >>> a1.sumar_segundos(3630)                         >>> a2.diferencia_en_segundos(a1)
# >>> print(a1)                                       3667
# 366° 8' 13''                                        

class Angulo:
    def __init__(self, grados: int, minutos: int, segundos: int):
        """
        Constructor de la clase Angulo.

        Raises:
        ValueError: Si minutos o segundos están fuera del rango permitido [0, 59].
        """
        if not (0 <= minutos <= 59):
            raise ValueError('El ángulo es inválido: los minutos deben estar entre 0 y 59.')
        if not (0 <= segundos <= 59):
            raise ValueError('El ángulo es inválido: los segundos deben estar entre 0 y 59.')
        
        self.grados = grados
        self.minutos = minutos
        self.segundos = segundos

    def __str__(self) -> str:
        """
        Retorna una representación en cadena del ángulo en el formato "g° m' s''".
        """
        return f"{self.grados}° {self.minutos}' {self.segundos}''"

    def sumar_segundos(self, segs: int) -> None:
        """
        Suma una cantidad determinada de segundos al ángulo actual.
        """
        if segs < 0:
            raise ValueError('No se puede restar segundos.')

        total_segundos = self.convertir_a_segs() + segs

        self.grados = total_segundos // 3600
        resto = total_segundos % 3600
        self.minutos = resto // 60
        self.segundos = resto % 60

    def diferencia_en_segundos(self, otro: 'Angulo') -> int:
        """
        Calcula la diferencia en segundos entre este ángulo y otro ángulo.
        """
        return abs(self.convertir_a_segs() - otro.convertir_a_segs())

    def convertir_a_segs(self) -> int:
        """
        Convierte el ángulo actual a su representación en segundos totales.
        """
        return self.grados * 3600 + self.minutos * 60 + self.segundos
