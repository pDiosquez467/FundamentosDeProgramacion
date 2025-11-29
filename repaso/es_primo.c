// Escribir un programa en C que pida un número al usuario, imprima un mensaje indicando si es primo o no, y repita lo 
// mismo hasta que el usuario ingrese -1.

#include <stdbool.h>
#include <stdlib.h>
#include <stdio.h>

/**
 * @brief Verifica si un número tiene divisores propios a partir de un valor específico.
 * 
 * Esta función recursiva determina si el número `n` tiene algún divisor propio comenzando 
 * desde el divisor `d` y avanzando hacia `n - 1`.
 * 
 * @param n El número entero que se está verificando.
 * @param d El divisor desde el cual se inicia la verificación.
 * @return `true` si el número `n` tiene un divisor propio; `false` en caso contrario.
 */
bool tiene_divisores_propios_desde(int n, int d) {
    if (d == n) {
        return false;
    }

    return n % d == 0 || tiene_divisores_propios_desde(n, d + 1);
}

/**
 * @brief Determina si un número es primo.
 * 
 * Un número es primo si es mayor que 1 y no tiene divisores propios entre 2 y `n - 1`.
 * 
 * @param n El número entero a verificar.
 * @return `true` si el número es primo; `false` en caso contrario.
 */
bool es_primo(int n) {
    return (n > 1) && !tiene_divisores_propios_desde(n, 2);
}

/**
 * @brief Programa principal que pide números al usuario e imprime si son primos.
 * 
 * El programa solicita al usuario ingresar un número, verifica si es primo e imprime 
 * un mensaje indicando el resultado. Se repite hasta que el usuario ingresa `-1`.
 * 
 * @return `EXIT_SUCCESS` si el programa finaliza correctamente; `EXIT_FAILURE` si hay un error.
 */
int main(void) {
    char buffer[5]; 

    while (true) {
        printf("Ingrese un número: ");
        if (fgets(buffer, sizeof(buffer), stdin) == NULL) {
            printf("Ocurrió un error.\n");
            return EXIT_FAILURE; 
        }

        int num = atoi(buffer); 

        if (num == -1) {
            printf("Fin\n");
            break;
        }

        if (es_primo(num)) {
            printf("%d: primo\n", num);
        } else {
            printf("%d: NO es primo\n", num);
        }
    }

    return EXIT_SUCCESS; 
}