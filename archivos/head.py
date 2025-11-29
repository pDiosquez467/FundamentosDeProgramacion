def head(file, N):
	'''
	Recibe un archivo y un número N e imprime las primeras
	N líneas del archivo.
	'''
	with open(file, 'r') as f:
		for _ in range(N):
			print(f.readline().rstrip())
