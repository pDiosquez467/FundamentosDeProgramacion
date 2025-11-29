# Suponiendo que el primer día del año fue lunes, escribir una función que reciba
# un número con el día del año n (de 1 a 366) y devuelva el día de la semana que le toca. 

def dia_semana(n):
    '''
    Devuelve el día de la semana que le corresponde al número dado por parámetro, asumiendo que el primer día del año fue lunes.
    '''
    dias_de_la_semana = ['lunes', 'martes', 'miércoles', 'jueves', 'viernes', 'sábado', 'domingo']
    indice = (n % 7) - 1
    return dias_de_la_semana[indice]
