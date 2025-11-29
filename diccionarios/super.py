# Escribir una función que reciba una lista de pedidos de un supermercado,
# donde cada pedido es un diccionario con el siguiente formato:

# { nombre_producto1: cant1, …, nombre_producto_n: cant_n }

# Y escriba un archivo que tenga el resumen de los pedidos con el siguiente formato (sin cabecera):

# nombre_producto;cant_total

# Siendo cant_total el stock total de ese producto que fue solicitado entre todos los pedidos.

# Nota: al finalizar la ejecución de la función (haya ocurrido un error o no), todos los archivos abiertos deben quedar cerrados.

def resumir_pedidos(pedidos, nombre_archivo_dest):
    '''
    Recibe una lista de pedidos de un supermercado, donde cada pedido es un diccionario con el siguiente formato:
    { nombre_producto1: cant1, …, nombre_producto_n: cant_n } y escribe un archivo que tenga el resumen de los pedidos,
    con el formato "nombre_prod;cant_total"
    '''
    totales = {}
    for pedido in pedidos:
        for producto in pedido:
            totales[producto] = totales.get(producto, 0) + pedido[producto]

    with open(nombre_archivo_dest, 'w') as f:
        for producto in totales:
            f.write(f'{producto};{totales[producto]}\n')
