# Escribir una función que recibe una cadena y un número $n$ y divide la cadena en subcadenas de longitud $n$ (con una posible subcadena final de longitud menor a $n$). Ejemplo: subcadenas("algoritmos", 3) → ["alg", "ori", "tmo", "s"]

def subcadenas(cadena, n) -> list:
    res = []
    i = 0
    sub = []
    while i < len(cadena):
        if len(sub) == n:
            res.append(''.join(sub))
            sub = []
        sub.append(cadena[i])
        i += 1
    res.append(''.join(sub))
    return res

print(subcadenas('algoritmos', 3))