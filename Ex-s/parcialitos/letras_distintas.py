# Escribir una funcion que reciba un texto y devuelva la palabra que tiene la mayor cantidad de letras distintas. El texto puede contener cualquier tipo de símbolo pero no tiene letras acentuadas.

# Por ejemplo: "Hola, como le va al señor Papadopulus Mintkeolu en el dia de hoy?" -> "Mintkeolu"

# Hint: el múdulo string tiene la variable ascii_lowercase que devuelve una cadena con todas las letras del alfabeto en minúscula.

from string import ascii_lowercase

def palabra_mayor_cant_letras_distintas(texto: str) -> str:
    '''
    Recibe un texto y devuelve la palabra que tiene la mayor cantidad de letras distintas.
    El texto puede contener cualquier tipo de símbolo pero no tiene letras acentuadas.
    '''
    palabras = {}
    for palabra in texto.split():
        palabras[palabra] = cant_letras_distintas(palabra)

    palabra_max, cant_max = None, None
    for palabra, cant in palabras.items():
        if palabra_max is None:
            palabra_max = palabra
            cant_max = cant
        if cant > cant_max:
            palabra_max = palabra
            cant_max = cant
    return palabra_max


def cant_letras_distintas(palabra: str) -> int:
    '''
    Devuelve la cantidad de letras distintas de la palabra recibida.
    '''
    cant = 0
    index = 0
    while index < len(palabra):
        caracter = palabra[index].lower()
        if caracter in ascii_lowercase and caracter not in palabra[index+1:]:
            cant += 1
        index += 1
    return cant

print(palabra_mayor_cant_letras_distintas("Hola, como le va al señor Papadopulus Mintkeolu en el dia de hoy?"))