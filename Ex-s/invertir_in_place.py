
# Escribir una función que reciba una lista y la invierta sobre la misma lista sin usar estructuras adicionales.

# Nota: Al usar slices (lista[::]) se crea una nueva lista, por lo que no se pueden utilizar para resolver este ejercicio.

def invertir(lista) -> None:
    '''
    Invierte la lista recibida.
    '''
    s, e = 0, len(lista) - 1
    while s <= e:
        lista[s], lista[e] = lista[e], lista[s]
        s += 1
        e -= 1
    