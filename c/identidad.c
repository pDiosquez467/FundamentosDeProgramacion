// Escribir una función que dada una dimensión imprima la matriz identidad de esa dimensión.

#include <stdio.h>

/**
 * @brief Imprime la matriz identidad de una dimensión dada.
 *
 * Esta función imprime una matriz identidad de tamaño `n x n`, donde 
 * `n` es la dimensión proporcionada. Una matriz identidad tiene unos 
 * en la diagonal principal y ceros en el resto de las posiciones.
 *
 * @param n La dimensión de la matriz identidad.
 */
void imprimir_identidad(size_t n) {
    for (size_t i = 0; i < n; i++) {
        for (size_t j = 0; j < n; j++) {
            if (i == j) {
                printf("1");
            } else {
                printf("0");
            }
        }
        printf("\n"); // Salto de línea al final de cada fila
    }
}

int main(void) {
    imprimir_identidad(10);
    return 0;
}