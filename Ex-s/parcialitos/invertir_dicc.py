# Dado un diccionario cuyas claves son strings y sus valores son listas de enteros, escribir una función que invierta dicho diccionario de la siguiente forma: cada valor de cada lista pasará a ser una clave del diccionario resultante, que tendrá como valor una lista de todas las claves en las que era un valor. Por ejemplo, d = {"clave_1": [1,2,3], "clave_2": [4,6], "clave_3": [1,4]} dara como resultado {1: ["clave_1", "clave_3"], 2: ["clave_1"], 3: ["clave_1"], 4: ["clave_2", "clave_3"], 6: ["clave_2"]}.

def invertir(dicc: dict) -> dict:
    '''
    Recibe un diccionario cuyas claves son strings y sus valores listas de enteros,
    y devuelve un nuevo diccionario en el cual cada valor de la lista pasará a ser una clave que tendrá como valor una lista de todas las claves en las que era un éste era un valor en el diccionario recibido.
    '''
    d = {}
    for clave, numeros in dicc.items():
        for numero in numeros:
            d[numero] = d.get(numero, []) + [clave]
    return d

diccionario = {
    'a': [1, 2, 3],
    'b': [3, 4],
    'c': [5, 1]
}

print(invertir(diccionario)) #{1: ['a', 'c'], 2: ['a'], 3: ['a', 'b'], 4: ['b'], 5: ['c']}