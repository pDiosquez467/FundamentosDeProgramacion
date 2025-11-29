# Escribir una funcion dar_vuelta que reciba una lista de tuplas de numeros y que devuelva una nueva lista de tuplas, donde la primer tupla tendra el primer elemento de todas las tuplas originales; la segunda, los segundos, etc.

# Ejemplo:

# [(1,2,3), (4,5), (6,), (7,8,9,10)]
#   => 
# [(1,4,6,7), (2,5,8), (3,9), (10,)]

# Nota: las tuplas originales no tienen todas la misma cantidad de elementos entre sí.

# Ayuda: una tupla de un solo elemento se puede crear de la forma t = (elem,)

def dar_vuelta(tuplas):
    '''
    Recibe una lista de tuplas de números y que devuelve una nueva lista de tuplas, donde la primer tupla tendrá el primer elemento de todas las tuplas originales; la segunda, los segundos, etc.
    '''
    if not tuplas:
        return []
    
    res = []
    tam = len(max(tuplas, key=len))
    for i in range(tam):
        lista = []
        for tupla in tuplas:
            if i < len(tupla):
                lista.append(tupla[i])
        res.append(tuple(lista))
    return res 

tuplas = [(1,2,3), (4,5), (6,), (7,8,9,10)]
print(dar_vuelta(tuplas))