# Escribir una función, llamada wc, que dado un archivo de texto, lo procese e imprima por pantalla cuántas líneas, cuantas palabras y cuántos caracteres contiene el archivo.

def wc(nombre_archivo):
    '''
    Recibe un archivo de texto, lo procesa e imprime por pantalla cuántas líneas, cuántas palabras y cuántos caracteres 
    contiene el archivo.
    '''
    cant_lineas, cant_palabras, cant_caracteres = 0, 0, 0
    with open(nombre_archivo, 'r') as f:
        for linea in f:
            cant_lineas += 1
            cant_palabras += len(linea.rstrip().rsplit())
            cant_caracteres += len(linea)
    print(f'Cantidad de líneas: {cant_lineas}')
    print(f'Cantidad de palabras: {cant_palabras}')
    print(f'Cantidad de caracteres: {cant_caracteres}')

wc('test_file.txt')