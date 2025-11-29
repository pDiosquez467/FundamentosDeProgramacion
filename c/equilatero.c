// Escribir en lenguaje C un programa que reciba un número entero positivo n e imprima un triángulo equilátero 
// de esa base y altura. Por ejemplo, para n = 4:

//    *
//   * *
//  * * *
// * * * *

#include <stdlib.h>
#include <stdio.h>

// Imprime una línea del triángulo equilátero
void imprimir_linea(size_t i, size_t n) {
    for (size_t j = 0; j < n - i - 1; j++) {
        printf(" ");
    }
    
    for (size_t j = 0; j <= i; j++) {
        printf("*");
        if (j < i) {
            printf(" ");
        }
    }

    printf("\n");
}

void imprimir_equilatero(size_t n) {
    for (size_t i = 0; i < n; i++) {
        imprimir_linea(i, n);
    }
}

int main(void) {
    size_t n;

    printf("Ingrese un número entero positivo: ");
    if (scanf("%zu", &n) != 1 || n == 0) {
        fprintf(stderr, "Error: debe ingresar un número entero positivo.\n");
        return EXIT_FAILURE;
    }

    imprimir_equilatero(n);

    return EXIT_SUCCESS;
}