def reporte():
	with open('/btc.csv') as f:
		next(f)
		max_total = 0
		for linea in f:
			campos = linea.rstrip().split(',')
			high = float(campos[6])
			if high >= max_total:
				max_total = high
		print(f'Max total: {max_total}')

reporte()
			
