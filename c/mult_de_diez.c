// Escribir una función que dado un número devuelva el primer número múltiplo de 10 inferior a él. Por ejemplo,
// para 153 debe devolver 150.

/**
 * @brief Encuentra el primer múltiplo de 10 inferior a un número dado.
 * 
 * Esta función toma un número entero y devuelve el primer múltiplo de 10 
 * que es menor o igual a ese número. Por ejemplo, si el número dado es 153, 
 * la función devolverá 150.
 *
 * @param numero El número entero del cual se quiere encontrar el múltiplo de 10 inferior.
 * @return El primer múltiplo de 10 menor o igual al número dado.
 */
int primer_multiplo_de_10_inferior_a(int numero) {
    return (numero / 10) * 10;
}
