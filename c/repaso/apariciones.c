// Escribir una función en C que le pida al usuario que ingrese números del 0 al 9. Repetir este proceso hasta que
// el usuario ingresa -1. Luego, mostrar por pantalla cuántas veces ingresó cada número.

// Ayuda: usar un arreglo con las posiciones del 0 al 9 como diccionario.

#include <stdio.h>
#include <stdlib.h>
#include <stdbool.h>

#define MAX_DIGITOS 10 /**< Máximo de dígitos a procesar para la entrada. */

/**
 * @brief Solicita al usuario que ingrese números del 0 al 9.
 *        Repite hasta que el usuario ingrese -1, y luego muestra
 *        la cantidad de veces que se ingresó cada número.
 * 
 * @details La función utiliza un arreglo de tamaño 10 para contar las
 *          ocurrencias de cada número entre 0 y 9. Cada índice del arreglo
 *          representa el número en cuestión, y el valor en cada índice
 *          indica cuántas veces se ingresó dicho número.
 * 
 * @note Si el usuario ingresa un valor fuera del rango 0-9 o cualquier
 *       entrada no numérica, esta no se contabiliza.
 */
void mostrar_apariciones(void) {
    char entrada[MAX_DIGITOS]; /**< Buffer para almacenar la entrada del usuario. */
    short apariciones[10] = {0}; 

    while (true) {
        printf("\nIngrese un número del 0 al 9. Corta con -1: ");
        
        if (fgets(entrada, sizeof(entrada), stdin) == NULL) {
            fprintf(stderr, "Error al leer la entrada.\n");
            return;
        }
        
        int numero = atoi(entrada); 
        
        if (numero == -1) { 
            break;
        }

        if (numero >= 0 && numero <= 9) { 
            apariciones[numero]++;
        } else {
            printf("Número fuera de rango, intente nuevamente.\n");
        }
    }

    printf("\nFrecuencia de cada número:\n");
    for (size_t i = 0; i < 10; i++) {
        printf("%zu: %d\n", i, apariciones[i]);
    }
}

int main(void) {
    mostrar_apariciones();
    return 0;
}