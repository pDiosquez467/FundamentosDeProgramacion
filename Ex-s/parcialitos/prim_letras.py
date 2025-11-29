
def primeras_letras(cadena: str):
    d = {}
    palabras = cadena.split(' ')
    for palabra in palabras:
        prim_letra = palabra[0].lower()
        d[prim_letra] = d.get(prim_letra, []) + [palabra]
    return d 

cadena = 'Este es el curso de Algoritmos y Programación' 
print(primeras_letras(cadena))