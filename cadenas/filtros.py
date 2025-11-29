def consonantes(cadena):
    '''
    Devuelve sólo las letras consonantes.
    '''
    consonantes = []
    for palabra in cadena.split():
        solo_consonantes = []
        for letra in palabra:
            if es_consonante(letra):
                solo_consonantes.append(letra)
        consonantes.append(solo_consonantes)
    cadenas_con_solo_consonantes = [''.join(ls) for ls in consonantes]
    return ' '.join(cadenas_con_solo_consonantes)


def vocales(cadena):
    '''
    Devuelve sólo las letras vocales.
    '''
    vocales = []
    for palabra in cadena.split():
        solo_vocales = []
        for letra in palabra:
            if es_vocal(letra):
                solo_vocales.append(letra)
        vocales.append(solo_vocales)
    cadenas_con_solo_vocales = [''.join(ls) for ls in vocales]
    return ' '.join(cadenas_con_solo_vocales)
            
        
def avanzar_vocales(cadena):
    '''
    Reemplaza cada vocal por su siguiente.
    '''
    vocales_minusculas = ['a', 'e', 'i', 'o', 'u']
    vocales_mayusculas = ['A', 'E', 'I', 'O', 'U']
    nueva = []
    for letra in cadena:
        if es_vocal(letra):
            if letra in vocales_minusculas:
                indice = (vocales_minusculas.index(letra)+1) % len(vocales_minusculas)
                nueva.append(vocales_minusculas[indice])
            else:
                indice = (vocales_mayusculas.index(letra)+1) % len(vocales_mayusculas)
                nueva.append(vocales_mayusculas[indice])
        else:
            nueva.append(letra)
    return ''.join(nueva)


def es_vocal(letra: str) -> bool:
    """
    Indica si la letra dada es una vocal (tanto acentuadas como no acentuadas).
    """
    if len(letra) != 1:
        raise ValueError("La entrada debe ser un solo carácter.")
    
    vocales = 'aeiouáéíóú'
    return letra.lower() in vocales

def es_consonante(letra: str) -> bool:
    """
    Indica si la letra dada es una consonante.
    """
    if len(letra) != 1:
        raise ValueError("La entrada debe ser un solo carácter.")
    
    vocales = 'aeiouáéíóú'
    caracteres_especiales = ' .,;:#'
    letra_lw = letra.lower()
    return letra_lw.isalpha() and letra_lw not in vocales and letra_lw not in caracteres_especiales

print(avanzar_vocales('vestUario'))