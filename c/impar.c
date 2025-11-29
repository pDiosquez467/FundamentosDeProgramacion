// Escribir una función que dado un número entero devuelva 1 si el mismo es impar y 0 si fuera par.

/**
 * @brief Determina si un número entero es impar.
 * 
 * Esta función recibe un número entero y devuelve 1 si el número es impar
 * y 0 si es par.
 *
 * @param numero El número entero a evaluar.
 * @return 1 si el número es impar, 0 si es par.
 */
int es_impar(int numero) {
    return numero % 2 != 0;
}
