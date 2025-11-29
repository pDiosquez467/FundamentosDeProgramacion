# Escribir una funcion que reciba una lista de pedidos a un supermercado, donde cada pedido es hecho por una persona distinta y puede tener cualquier producto, y tiene la siguiente formato: { nombre_producto1: cant1, …, nombre_producto_n: cant_n }. La función debe escribir a un archivo que tenga el resumen de los pedidos con el siguiente formato:

# nombre_producto;cant_total

# donde cada producto está una única vez y la cantidad total es la cantidad de todas las personas que compraron ese producto.

# Nota: al finalizar la ejecución de la función (haya ocurrido un error o no), todos los archivos abiertos deben quedar cerrados.

def pedidos_totales(pedidos: list[dict]) -> dict:
    '''
    Recibe una lista de pedidos, donde cada pedido es un diccionario con productos y sus cantidades.
    Devuelve un diccionario con la cantidad total de cada producto sumando todas las cantidades de cada pedido.
    '''
    d = {}
    for pedido in pedidos:
        for prod, cant in pedido:
            d[prod] = d.get(prod, 0) + cant
    return d 

def resumen_pedidos(pedidos: list[dict], archivo_pedidos: str):
    '''
    Genera un archivo con el resumen de los pedidos, con el formato 'nombre_producto;cant_total',
    donde cada producto aparece una única vez con la cantidad total de todas las personas que compraron ese producto.
    '''
    resumen = pedidos_totales(pedidos)
    with open(archivo_pedidos, 'w') as f:
        for prod, cant in resumen.items():
            f.write(f'{prod};{cant}\n')
