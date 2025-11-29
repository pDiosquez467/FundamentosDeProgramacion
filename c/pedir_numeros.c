#include <stdio.h>
#include <stdlib.h>
#include <stdbool.h>

#define CAPACIDAD_ENTRADA 10 // Capacidad máxima para la entrada del usuario

/**
 * @brief Solicita números al usuario y cuenta su frecuencia.
 *
 * Esta función permite al usuario ingresar números del 0 al 9. 
 * Si se ingresa -1, se termina la entrada. Luego, muestra 
 * cuántas veces se ingresó cada número.
 */
void pedir_numeros(void) {
    int cantidades[10] = {0}; // Array para contar las cantidades de cada dígito (0-9)
    char entrada[CAPACIDAD_ENTRADA]; // Buffer para la entrada del usuario

    while (true) {
        printf("Ingrese un número (0-9) o -1 para terminar: ");
        fgets(entrada, sizeof(entrada), stdin); 

        int digito = atoi(entrada);

        if (digito == -1) {
            break;
        }

        if (digito >= 0 && digito <= 9) {
            cantidades[digito]++; 
        } else {
            printf("Número fuera de rango. Por favor, ingrese un número entre 0 y 9.\n");
        }
    }

    printf("\nCantidades:\n");
    for (int i = 0; i < 10; i++) {
        printf("[%d] --> %d\n", i, cantidades[i]);
    }
}

/**
 * @brief Función principal del programa.
 *
 * Esta función inicia el programa y llama a la función
 * para pedir números.
 *
 * @return 0 si el programa se ejecuta correctamente.
 */
int main(void) {
    pedir_numeros(); 
    return 0;
}