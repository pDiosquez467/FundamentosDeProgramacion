// Escribir una función es_primo que dado un número entero devuelva true si el mismo es primo y false en caso contrario.

#include <stdbool.h>

/**
 * @brief Verifica si un número tiene divisores propios.
 *
 * Esta función verifica si el número entero dado tiene divisores 
 * propios, es decir, divisores diferentes de 1 y el mismo número.
 *
 * @param n El número entero a verificar.
 * @return 1 si el número tiene divisores propios, 0 en caso contrario.
 */
int tiene_divisores_propios(int n) {
    for (int i = 2; i * i <= n; i++) { // Optimización: solo hasta la raíz cuadrada de n
        if (n % i == 0)
            return 1; 
    }
    return 0; 
}

/**
 * @brief Determina si un número entero es primo.
 *
 * Esta función utiliza la función auxiliar `tiene_divisores_propios`
 * para verificar si el número dado es primo. Un número primo es aquel
 * que solo es divisible por 1 y por sí mismo.
 *
 * @param n El número entero a verificar.
 * @return true si el número es primo, false en caso contrario.
 */
bool es_primo(int n) {
    return (n > 1) && !tiene_divisores_propios(n);
}