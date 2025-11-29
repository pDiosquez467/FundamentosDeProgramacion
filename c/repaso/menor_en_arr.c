// Dado un arreglo de enteros y su longitud, escribir en lenguaje C una función que devuelva el menor elemento del arreglo.

#include <stddef.h>

/**
 * @brief Encuentra el menor elemento en un array de enteros.
 *
 * @param numeros Puntero a un array de enteros. Debe contener al menos un elemento.
 * @param len Cantidad de elementos en el array.
 * @return El menor elemento en el array.
 */
int menor(const int* numeros, size_t len) {
    int menor_actual = numeros[0];
    for (size_t i = 1; i < len; i++) {
        if (numeros[i] < menor_actual) {
            menor_actual = numeros[i];
        }
    }
    return menor_actual;
}

/**
 * @brief Función auxiliar recursiva para encontrar el menor elemento en un array, comenzando desde un índice específico.
 *
 * @param numeros Puntero a un array de enteros. Debe contener al menos un elemento.
 * @param len Cantidad de elementos en el array.
 * @param indice Índice desde el cual se comienza a buscar el menor elemento.
 * @return El menor elemento en el array a partir del índice especificado.
 */
int menor_rec_desde(const int* numeros, size_t len, size_t indice) {
    if (indice == len - 1) {
        return numeros[indice];
    }
    int menor_actual = menor_rec_desde(numeros, len, indice + 1);
    return (numeros[indice] < menor_actual) ? numeros[indice] : menor_actual;
}

/**
 * @brief Encuentra el menor elemento en un array de enteros usando recursión.
 *
 * @param numeros Puntero a un array de enteros. Debe contener al menos un elemento.
 * @param len Cantidad de elementos en el array.
 * @return El menor elemento en el array.
 */
int menor_rec(const int* numeros, size_t len) {
    return menor_rec_desde(numeros, len, 0);
}