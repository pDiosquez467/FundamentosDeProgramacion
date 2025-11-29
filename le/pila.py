class _Nodo:
	def __init__(self, dato, prox=None):
		self.dato = dato
		self.prox = prox

	def __str__(self):
		return f'{self.dato}'

class Pila:
	def __init__(self):
		self.tope = None

	def apilar(self, dato):
		'''
		Apila un elemento en la pila. 
		'''
		self.tope = _Nodo(dato, self.tope)
	
	def desapilar(self):
		'''
		Desapila un elemento y lo devuelve.
		Pre: La pila no debe ser vacía.
		'''
		if not self.tope:
			raise ValueError('Pila vacía')
		dato = self.tope.dato
		self.tope = self.tope.prox
		return dato

	def ver_tope(self):
		'''
		Devuelve el tope de la lista.
		Pre: La pila no debe ser vacía.
		'''
		if not self.tope:
			raise ValueError('Pila vacía')
		return self.tope.dato  
	
	def esta_vacía(self):
		'''
		Indica si la pila está vacía.
		'''
		return not self.tope 
