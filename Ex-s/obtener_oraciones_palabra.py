def obtener_oraciones_por_palabra(oraciones: str) -> dict:
    '''
    '''
    d = {}
    for oracion in oraciones:
        for palabra in oracion.split():
            d[palabra] = d.get(palabra, []) + [oracion]
    return d 
    
oraciones = [
    'Hola cómo va?',
    'Hola todo bien! Y vos?'
]

d = obtener_oraciones_por_palabra(oraciones)
print(d)