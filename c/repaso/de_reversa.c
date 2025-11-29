// Escribir en C un programa que le pregunte al usuario por 5 números enteros y luego los imprima de manera
// inversa al orden en que fueron ingresados.

#include <stddef.h>
#include <stdio.h>
#include <stdlib.h>

#define TAMANIO_ARR 5 

/**
 * @brief Imprime los elementos de un arreglo de enteros en orden inverso.
 * 
 * @param arr Puntero al arreglo de enteros.
 * @param len Longitud del arreglo.
 */
void imprimir_arr_invertido(int* arr, int len) {
    if (len <= 0) {
        printf("El arreglo está vacío.\n");
        return;
    }

    for (int i = len - 1; i >= 0; i--) {
        printf("%d >> ", arr[i]);
    }
    printf("FIN\n"); 
}

int main(void) {
    char buf[20]; 
    int numeros[TAMANIO_ARR]; 

    for (size_t i = 0; i < TAMANIO_ARR; i++) {
        printf("Ingrese un número: ");
        if (fgets(buf, sizeof(buf), stdin) == NULL) {
            printf("Error al leer la entrada.\n");
            return 1; 
        }

        numeros[i] = atoi(buf); 
    }

    imprimir_arr_invertido(numeros, TAMANIO_ARR);
    
    return 0; 
}
