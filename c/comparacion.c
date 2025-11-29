// Escribí una función que compare (reciba) 2 números enteros a y b. La función debe retornar un número menor,
// igual o mayor que cero si a es, respectivamente, menor que, igual a, o mayor que b.

/**
 * @brief Compara dos números enteros.
 * 
 * Esta función recibe dos números enteros, `a` y `b`, y devuelve:
 * - Un valor menor que cero si `a` es menor que `b`.
 * - Cero si `a` es igual a `b`.
 * - Un valor mayor que cero si `a` es mayor que `b`.
 *
 * @param a El primer número entero a comparar.
 * @param b El segundo número entero a comparar.
 * @return Un número entero menor, igual o mayor que cero dependiendo de la relación entre `a` y `b`.
 */
int comparar(int a, int b) {
    if (a == b)
        return 0;
    else if (a < b)
        return -1;
    return 1;
}