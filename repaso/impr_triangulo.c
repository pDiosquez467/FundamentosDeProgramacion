/**
 * @file triangulo.c
 * @brief Programa que imprime un triángulo equilátero de base y altura dadas.
 *
 * Este programa recibe un número entero positivo `n` e imprime un triángulo
 * equilátero con base y altura iguales a `n`. Por ejemplo, para `n = 4`:
 *
 *       *
 *      * *
 *     * * *
 *    * * * *
 */

#include <stdio.h>
#include <stdlib.h>

/**
 * @brief Imprime una línea del triángulo equilátero.
 *
 * @param n Número total de líneas del triángulo.
 * @param i Índice de la línea actual (comenzando desde 0).
 */
void imprimir_linea(int n, int i) {
    for (int j = n - i - 1; j > 0; j--) {
        printf(" ");
    }

    for (int j = 0; j <= i; j++) {
        printf("* ");
    }
    printf("\n");
}

/**
 * @brief Imprime un triángulo equilátero de base y altura n.
 *
 * @param n Altura y base del triángulo (debe ser un entero positivo).
 */
void imprimir_triangulo(int n) {
    for (int i = 0; i < n; i++) {
        imprimir_linea(n, i);
    }
}

/**
 * @brief Función principal del programa.
 */
int main(void) {
    int n = 4; 
    imprimir_triangulo(n);
    return 0;
}
