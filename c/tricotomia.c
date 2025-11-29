// Escribir una función que reciba un número entero y devuelva 1 si el número es positivo y -1 si el número es negativo.

/**
 * @brief Determina el signo de un número entero.
 * 
 * Esta función recibe un número entero y devuelve:
 * - 1 si el número es positivo.
 * - -1 si el número es negativo.
 * 
 * El valor 0 no se considera y siempre se devolverá -1 para números menores que cero.
 *
 * @param numero El número entero del cual se quiere determinar el signo.
 * @return 1 si el número es positivo, -1 si es negativo.
 */
int signo(int numero) {
    if (numero > 0)
        return 1;
    return -1;
}