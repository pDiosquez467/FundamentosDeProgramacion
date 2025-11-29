// Escribir una función que dado un número entero devuelva su valor absoluto.

/**
 * @brief Calcula el valor absoluto de un número entero.
 *
 * Esta función recibe un número entero `n` y devuelve su valor absoluto.
 * El valor absoluto de un número es el mismo número si es positivo o cero,
 * y el número multiplicado por -1 si es negativo.
 *
 * @param n El número entero del cual se desea obtener el valor absoluto.
 * @return El valor absoluto de `n`.
 */
int absoluto(int n) {
    return (n >= 0) ? n : -n;
}