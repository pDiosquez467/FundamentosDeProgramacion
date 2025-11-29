def crear_fila_nula(n: int):
	nula = []
	for _ in range(n):
		nula.append(0)
	return nula

def crear_matriz_nula(n: int, m: int):
	nula = []
	for _ in range(n):
		nula.append(crear_fila_nula(m))
	return nula


