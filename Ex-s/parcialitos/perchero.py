# Se quiere modelar un perchero para colgar ropa. Se pide crear las clases Perchero y Prenda tal que se se puedan ejecutar las siguientes líneas de código y se obtengan los resultados especificados. El constructor de Perchero recibe la cantidad de espacio total disponible, y el de Prenda recibe el nombre de la prenda y cuánto espacio ocupa:

# >>> p = Perchero(3)
# >>> p.colgar(Prenda('camisa', 1))
# >>> p.colgar(Prenda('pantalon', 1))
# >>> p.sacar('pantalon')
# Prenda('pantalon', 1)
# >>> p.sacar('remera')
# Exception: No se encontró la prenda
# >>> p.espacio_disponible()
# 2
# >>> p.colgar(Prenda('campera', 3))
# Exception: No hay espacio para colgar la prenda
