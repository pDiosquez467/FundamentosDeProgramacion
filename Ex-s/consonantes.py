def consonantes(cadena: str) -> str:
    'Devuelve sólo las consonantes de la cadena dada.'
    if not cadena:
        return ''
    letra = cadena[0]
    resto = cadena[1:]
    if es_consonante(letra):
        return letra + consonantes(resto)
    return consonantes(resto)


def es_consonante(letra: str) -> bool:
    'Indica si la letra dada es una consonante.'
    vocales = ['a', 'e', 'i', 'o',' u']
    return letra.isalpha() and letra.lower() not in vocales

print(consonantes('algoritmos'))