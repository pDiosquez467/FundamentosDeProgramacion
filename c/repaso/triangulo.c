// Escribir en C un programa que pide al usuario un número n >= 1 (repitiendo hasta que el número ingresado sea válido),
// y luego imprime un triángulo de altura n. Ejemplo:

// Ingrese la altura del triangulo: 3
// *
// **
// ***

#include <stddef.h>
#include <stdio.h>
#include <stdlib.h>
#include <stdbool.h>

/**
 * @brief Imprime un triángulo de altura n con asteriscos.
 * 
 * @param n Altura del triángulo.
 */
void imprimir_triangulo(int n) {
    for (size_t i = 0; i < n; i++) {
        for (size_t j = 0; j <= i; j++) {
            printf("*");
        }
        printf("\n");
    }
}

/**
 * @brief Solicita al usuario que ingrese un número entero positivo.
 * 
 * @return Un número entero positivo ingresado por el usuario.
 */
int pedir_entero_positivo(void) {
    char buf[50];
    
    while (true) {
        printf("Ingrese un número entero positivo: ");
        
        if (fgets(buf, sizeof(buf), stdin) == NULL) {
            continue;
        }

        int numero = atoi(buf);

        if (numero >= 1) {
            return numero;
        }

        printf("Asegúrese de ingresar un número entero positivo.\n");
    }
}

int main(void) {
    int altura = pedir_entero_positivo();
    imprimir_triangulo(altura);

    return 0;
}