// Escribir en C un programa que pida el usuario 10 números y calcule el mínimo, el máximo y el promedio.

#include <stdio.h>
#include <stdlib.h>
#include <limits.h> // Necesario para INT_MIN y INT_MAX

#define CAPACIDAD_ENTRADA 10 // Tamaño del buffer de entrada

/**
 * @brief Encuentra el valor mínimo en un arreglo de enteros.
 *
 * Esta función toma un arreglo de enteros y su longitud, y devuelve
 * el valor mínimo. Si el arreglo está vacío, imprime un mensaje
 * de error y devuelve INT_MIN.
 *
 * @param arr El arreglo de enteros.
 * @param len La longitud del arreglo.
 * @return El valor mínimo en el arreglo, o INT_MIN si el arreglo está vacío.
 */
int minimo(int* arr, size_t len) {
    if (len == 0) {
        printf("No se puede calcular el mínimo de un arreglo vacío.\n");
        return INT_MIN;
    }

    int minimo_actual = arr[0]; // Inicializar el mínimo con el primer elemento

    for (size_t i = 1; i < len; i++) {
        if (arr[i] < minimo_actual) {
            minimo_actual = arr[i]; // Actualizar el mínimo si se encuentra un valor menor
        }
    }
    return minimo_actual;
}

/**
 * @brief Encuentra el valor máximo en un arreglo de enteros.
 *
 * Esta función toma un arreglo de enteros y su longitud, y devuelve
 * el valor máximo. Si el arreglo está vacío, imprime un mensaje
 * de error y devuelve INT_MAX.
 *
 * @param arr El arreglo de enteros.
 * @param len La longitud del arreglo.
 * @return El valor máximo en el arreglo, o INT_MAX si el arreglo está vacío.
 */
int maximo(int* arr, size_t len) {
    if (len == 0) {
        printf("No se puede calcular el máximo de un arreglo vacío.\n");
        return INT_MAX;
    }

    int maximo_actual = arr[0]; // Inicializar el máximo con el primer elemento

    for (size_t i = 1; i < len; i++) {
        if (arr[i] > maximo_actual) {
            maximo_actual = arr[i]; // Actualizar el máximo si se encuentra un valor mayor
        }
    }
    return maximo_actual;
}

/**
 * @brief Calcula el promedio de los valores en un arreglo de enteros.
 *
 * Esta función toma un arreglo de enteros y su longitud, suma todos los elementos
 * y devuelve el promedio de los valores. Si el arreglo está vacío, el comportamiento es indefinido.
 *
 * @param arr El arreglo de enteros.
 * @param len La longitud del arreglo.
 * @return El promedio de los valores en el arreglo.
 */
float obtener_promedio(int* arr, size_t len) {
    float acumulado = 0.0;
    for (size_t i = 0; i < len; i++) {
        acumulado += arr[i];
    }
    return acumulado / len;
}

/**
 * @brief Función principal que pide al usuario 10 números, y calcula y muestra el mínimo, el máximo y el promedio.
 *
 * @return 0 si el programa se ejecuta correctamente.
 */
int main(void) {
    char entrada[CAPACIDAD_ENTRADA]; // Buffer para la entrada del usuario
    int numeros[10] = {0}; // Arreglo para almacenar los 10 números ingresados

    // Solicitar al usuario que ingrese 10 números
    for (size_t i = 0; i < 10; i++) {
        printf("Ingrese un número: ");
        fgets(entrada, sizeof(entrada), stdin); // Leer la entrada del usuario
        numeros[i] = atoi(entrada); // Convertir la entrada a un entero y almacenarla en el arreglo
    }

    // Calcular y mostrar el mínimo, máximo y promedio
    printf("Mínimo: %d\n", minimo(numeros, 10));
    printf("Máximo: %d\n", maximo(numeros, 10));
    printf("Promedio: %.2f\n", obtener_promedio(numeros, 10));

    return 0;
}