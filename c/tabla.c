// Escribir un programa que imprima la tabla de multiplicar del número 7.

#include <stdio.h>

/**
 * @brief Imprime la tabla de multiplicar de un número dado.
 * 
 * Esta función imprime la tabla de multiplicar del número especificado, 
 * desde 0 hasta 10.
 *
 * @param numero El número del cual se quiere imprimir la tabla de multiplicar.
 */
void imprimir_tabla_del(int numero) {
    printf("Tabla del %d\n", numero);

    for (int i = 0; i <= 10; i++) {   
        printf("%d x %d = %d\n", numero, i, numero * i);
    }
}

/**
 * @brief Función principal del programa.
 * 
 * Llama a la función para imprimir la tabla de multiplicar del número 7.
 *
 * @return 0 para indicar que el programa terminó correctamente.
 */
int main(void) {
    imprimir_tabla_del(7);
    return 0; 
}