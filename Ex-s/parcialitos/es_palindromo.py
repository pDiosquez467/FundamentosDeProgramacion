# Se pide implementar una función es_frase_palindromo que reciba una frase y devuelva si dicha frase es un palíndromo (es decir, se leen igual en ambas direcciones). Por ejemplo:

# 'Anita lava la tina' -> True
# 'Anita lava' -> False
# 'Acaso hubo buhos aca' -> True

# Nota: Tener en cuenta el uso de mayúsculas y minúsculas, recomendamos el uso de upper() o lower().

def es_palindromo(frase: str) -> bool:
    '''
    Indica si la frase recibida es un palíndromo.
    '''
    frase = ''.join(frase.split())
    s, e = 0, len(frase) - 1
    while s <= e:
        if frase[s].lower() != frase[e].lower():
            return False
        s += 1
        e -= 1
    return True 

def es_palindromo_v(frase: str) -> bool:
    'Indica si la frase recibida es un palíndromo.'
    frase = frase.replace(" ", "").lower()
    return frase == frase[::-1]
