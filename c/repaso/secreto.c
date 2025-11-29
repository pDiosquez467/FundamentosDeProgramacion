// Escribir en C una función que reciba un número secreto n (de tipo int) y le pregunte un número al usuario. Si el número
// ingresado es distinto a n, debe indicarle si es mayor o menor y volver a pedirle otro número. Si es igual, debe
// felicitar al usuario y mostrar en cuántos intentos adivinó.

#include <stdio.h>
#include <stdlib.h>
#include <stdbool.h>

/**
 * @brief Permite al usuario adivinar un número secreto.
 * 
 * @param n El número secreto que el usuario debe adivinar.
 * 
 * @details La función solicita al usuario que ingrese un número y le informa si el número 
 *          es mayor o menor que el número secreto. Si adivina correctamente, se felicita 
 *          al usuario y se muestra el número de intentos realizados.
 */
void numero_secreto(int n) {
    char entrada[10];
    unsigned int intentos = 1; 

    while (true) {
        printf("Adivine el número: ");

        if (fgets(entrada, sizeof(entrada), stdin) == NULL) {
            printf("Error al leer la entrada de datos. Intente nuevamente.\n");
            continue;
        }

        int num_usuario = atoi(entrada); 

        if (num_usuario == n) { 
            printf("¡Felicitaciones! Adivinaste el número en %u intento(s)!\n", intentos);
            return;
        }

        if (num_usuario > n) { 
            printf("El número ingresado es mayor al número secreto.\nIntente de nuevo.\n");
        } else {
            printf("El número ingresado es menor al número secreto.\nIntente de nuevo.\n");
        }

        intentos++; 
    }
}

int main(void) {
    int secreto = 24; 
    numero_secreto(secreto);

    return 0;
}