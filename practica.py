
def es_par(n: int) -> bool:
	"Indica si el número dado es par"
	return not n % 2 

def es_primo_v(n: int) -> bool:
	"Indica si el número dado es primo"
	return n > 1 and not tiene_divisores_propios(n)

def tiene_divisores_propios(n: int) -> bool:
	"Indica si el número tiene divisores en el rango (2, n)"
	for i in range(2, (n//2) + 1):
		if not n % i:
			return True
	return False

def es_año_bisiesto(año: int) -> bool:
	"Indica si el año dado es bisiesto"
	if año % 4 == 0:
		if año % 100 == 0:
			return año % 400 == 0
		return True
	return False 


# Pruebas
def pruebas():
    """
    Ejecuta un conjunto de pruebas para la función es_primo_v.
    Verifica que la función devuelva True para números primos
    y False para números que no son primos.
    """
    # Pruebas con números primos
    primos = [2, 3, 5, 11, 19, 23, 29, 31, 101, 467]
    for p in primos:
        assert es_primo_v(p), f"Se esperaba True para {p}, pero es_primo_v devolvió False."

    # Pruebas con números no primos
    no_primos = [0, 1, 4, 100]
    for np in no_primos:
        assert not es_primo_v(np), f"Se esperaba False para {np}, pero es_primo_v devolvió True."

def pruebas_es_año_bisiesto():
    """
    Ejecuta un conjunto de pruebas para la función es_año_bisiesto.
    Verifica que la función devuelva True para años bisiestos y False para años no bisiestos.
    """
    # Casos positivos: años bisiestos
    assert es_año_bisiesto(2000), "Error: 2000 debería ser bisiesto."
    assert es_año_bisiesto(2020), "Error: 2020 debería ser bisiesto."
    assert es_año_bisiesto(1600), "Error: 1600 debería ser bisiesto."
    assert es_año_bisiesto(2400), "Error: 2400 debería ser bisiesto."
    
    # Casos negativos: años no bisiestos
    assert not es_año_bisiesto(1900), "Error: 1900 no debería ser bisiesto."
    assert not es_año_bisiesto(2023), "Error: 2023 no debería ser bisiesto."
    assert not es_año_bisiesto(2100), "Error: 2100 no debería ser bisiesto."
    assert not es_año_bisiesto(2200), "Error: 2200 no debería ser bisiesto."
    assert not es_año_bisiesto(2300), "Error: 2300 no debería ser bisiesto."
    
    # Casos límite: años cerca de los cambios de siglo
    assert es_año_bisiesto(2004), "Error: 2004 debería ser bisiesto."
    assert not es_año_bisiesto(2005), "Error: 2005 no debería ser bisiesto."
    assert es_año_bisiesto(1904), "Error: 1904 debería ser bisiesto."
    assert not es_año_bisiesto(1899), "Error: 1899 no debería ser bisiesto."
    

# Ejecuta las pruebas
if __name__ == "__main__":
	pruebas()
	pruebas_es_año_bisiesto()
	print("Todas las pruebas pasaron exitosamente.")

