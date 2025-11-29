from helpers import tiene_divisores_propios

def es_par(numero: int) -> bool:
    return not numero % 2

def es_primo(numero: int) -> bool:
    "Indica si el número dado es un número primo."
    return (numero > 1) and not tiene_divisores_propios(numero)
