# Se pide realizar un programa que le pida al usuario un texto (formado únicamente por letras y espacios) y una letra, y cuente el total de palabras que inician o terminan con esa letra.

def cantidad_palabras_empiezan_y_terminan_con(texto: str, letra: str) -> int:
    '''
    Cuenta cuántas palabras en el texto empiezan y terminan con la letra especificada.
    '''
    if not letra or len(letra) != 1:
        raise ValueError("El parámetro 'letra' debe ser una sola letra.")
    
    cant = 0
    letra = letra.lower()
    palabras = texto.lower().split()
    
    for palabra in palabras:
        if empieza_y_termina_con(palabra, letra):
            cant += 1
    
    return cant

def empieza_y_termina_con(palabra: str, letra: str) -> bool:
    '''
    Verifica si una palabra empieza y termina con una letra específica.
    '''
    if not palabra:
        return False
    return palabra[0] == letra and palabra[-1] == letra
