# Crear las clases Materia(codigo, nombre, creditos) y Carrera(materias), que se comporten según el siguiente ejemplo:

# >>> analisis2 = Materia("61.03", "Análisis 2", 8)
# >>> fisica2 = Materia("62.01", "Física 2", 8)
# >>> algo1 = Materia("75.40", "Algoritmos 1", 6)
# >>> c = Carrera([analisis2, fisica2, algo1])
# >>> c.materias_aprobadas()
# []
# >>> c.promedio()
# ValueError: No hay materias aprobadas
# >>> c.creditos_obtenidos()
# 0
# >>> c.aprobar("95.14", 7)
# ValueError: La materia 95.14 no es parte del plan de estudios
# >>> c.aprobar("75.40", 10)
# >>> c.aprobar("62.01", 7)
# >>> c.materias_aprobadas()
# ['75.40 Algoritmos 1 (10)', '62.01 Física 2 (7)']
# >>> c.creditos_obtenidos()
# 14
# >>> c.promedio()
# 8.5

# Nota: El formato de la cadena para las materias aprobadas es {codigo} {materia} ({nota})

class Materia:
    '''
    DOC: Completar
    '''
    def __init__(self, codigo, nombre, creditos):
        '''
        '''
        self.codigo = codigo
        self.nombre = nombre
        self.creditos = creditos

    def __str__(self) -> str:
        '''
        '''
        return f'{self.codigo} {self.nombre} ({self.creditos})'
        

class Carrera:
    '''
    DOC: Completar
    '''

    def __init__(self, materias: list[Materia]):
        '''
        '''
        self.materias = materias
        self.aprobadas = []

    def aprobar(self, codigo, nota):
        materia = self.obtener_materia(codigo)
        if materia is None:
            raise ValueError(f'La materia {codigo} no es parte del plan de estudios')
        self.aprobadas.append((materia, nota))
    
    def materias_aprobadas(self):
        '''
        '''
        materias = []
        for materia, nota in self.aprobadas:
            materias.append(f'{materia.codigo} {materia.nombre} ({nota})')
        return materias 
    
    def promedio(self):
        if not self.materias_aprobadas():
            raise ValueError('No hay materias aprobadas')
        acumulado = 0
        for _, nota in self.aprobadas:
            acumulado += nota
        return acumulado / len(self.aprobadas)

        
    def creditos_obtenidos(self):
        total = 0
        for materia, _ in self.aprobadas:
            total += materia.creditos
        return total
    
    def obtener_materia(self, codigo):
        for materia in self.materias:
            if materia.codigo == codigo:
                return materia
        return None 
