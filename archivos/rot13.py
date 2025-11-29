# Escribir una función, llamada rot13, que reciba un archivo de texto de origen y uno de destino, de modo que para cada línea del archivo origen, se guarde una línea cifrada en el archivo destino.

# El algoritmo de cifrado a utilizar será muy sencillo: a cada caracter comprendido entre la a y la z, se le suma 13 (a su posición en el conjunto "a hasta la z") y luego se aplica el módulo 26, para obtener un nuevo caracter.

# Por ejemplo, el contenido del archivo origen es:

# escribir una funcion, rot13
# que reciba un archivo de texto

# El archivo destino debe tener:

# rfpevove han shapvba, ebg13
# dhr erpvon ha nepuvib qr grkgb

def rot13(origen_path, destino_path):
    def cifrar_rot13(texto):
        resultado = []
        for char in texto:
            if 'a' <= char <= 'z':
                # Calcula el nuevo carácter con ROT13
                nuevo_char = chr((ord(char) - ord('a') + 13) % 26 + ord('a'))
                resultado.append(nuevo_char)
            else:
                # Mantén los caracteres que no están en 'a' a 'z' sin cambios
                resultado.append(char)
        return ''.join(resultado)

    with open(origen_path, 'r') as archivo_origen, open(destino_path, 'w') as archivo_destino:
        for linea in archivo_origen:
            archivo_destino.write(cifrar_rot13(linea))
