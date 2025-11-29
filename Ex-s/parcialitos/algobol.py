# Debido a los recientes incidentes de público conocimiento, la ALGOBOL se vio obligada a reprogramar el clásico de la programación Argentina. La ALGOBOL tiene una lista de las posibles fechas para reprogramar el encuentro, pero debe garantizar que exista un operativo de seguridad adecuado para prevenir posibles incidentes.

# Dada la función hay_seguridad(fecha) que devuelve True si una fecha tiene suficiente seguridad; y una lista de Python con fechas, se pide: Escribir una función recursiva que elimine todas las fechas posibles donde la seguridad no es suficiente para cubrir el evento.

# Nota: La funcion debe ser in-place (no devolver una nueva lista) y se debe mantener el orden relativo de las fechas.

def hay_seguridad(fecha):
    """
    Determina si hay suficiente seguridad para una fecha específica.
    """
    return True 

def eliminar_fechas_inseguras(fechas):
    """
    Elimina las fechas de la lista que no tienen suficiente seguridad.

    La función modifica la lista en su lugar y mantiene el orden relativo
    de las fechas.
    """
    eliminar_fechas_inseguras_hasta(fechas, len(fechas) - 1)

def eliminar_fechas_inseguras_hasta(fechas, hasta):
    """
    Función recursiva auxiliar para eliminar fechas inseguras.
    """
    if hasta == -1:
        return 
    if not hay_seguridad(fechas[hasta]):
        fechas.pop(hasta)
    eliminar_fechas_inseguras_hasta(fechas, hasta - 1)
