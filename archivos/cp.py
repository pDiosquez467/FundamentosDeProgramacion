def cp(archivo, nuevo):
	with open(archivo, 'r') as f:
		lineas = f.readlines()
	
	with open(nuevo, 'w') as a:
		for linea in lineas:
			a.write(linea)
		return a

cp('tareas.txt', 'poirot.txt')
