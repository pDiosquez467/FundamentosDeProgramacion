def palindromo(cadena: str) -> bool:
    '''
    Indica si la cadena dada es un palíndromo.
    '''
    cs = [c for c in cadena if c != ' ']
    s  = ''.join(cs)
    return s == s[::-1]

print(palindromo('arriba la birra'))