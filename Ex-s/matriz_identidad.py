def crear_matriz_id(n: int):
	identidad = []
	for i in range(n):
		fila = []
		for j in range(n):
			fila.append(1) if i == j else fila.append(0)
		identidad.append(fila)
	return identidad


print(crear_matriz_id(4))