// Dado un arreglo de enteros y su longitud, escribir en lenguaje C una función que devuelva el mayor elemento del arreglo.

#include <stddef.h>
#include <limits.h>
#include <stdio.h>

/**
 * @brief Devuelve el mayor entre dos números enteros.
 * 
 * @param a El primer número.
 * @param b El segundo número.
 * @return El mayor de los dos números.
 */
int mayor_entre(int a, int b) {
    if (a >= b)
        return a;
    return b;
}

/**
 * @brief Función recursiva que encuentra el mayor elemento en un arreglo desde un índice dado.
 * 
 * @param arr Puntero al arreglo de enteros.
 * @param len Longitud del arreglo.
 * @param d Índice desde el cual se busca el mayor elemento.
 * @return El mayor elemento del arreglo desde el índice d.
 */
int mayor_en_arr_desde(int* arr, size_t len, int d) {
    // Validar que el arreglo no sea NULL y que la longitud sea mayor que 0
    if (arr == NULL || len == 0) {
        return INT_MIN; // Retornar INT_MIN si el arreglo está vacío o NULL
    }

    // Caso base: si se llega al último elemento del arreglo
    if (d == len - 1) {
        return arr[d];
    }

    // Llamada recursiva para obtener el mayor elemento desde el índice d + 1
    int mayor_actual = mayor_en_arr_desde(arr, len, d + 1);

    // Devolver el mayor entre el elemento actual y el mayor encontrado recursivamente
    return mayor_entre(arr[d], mayor_actual);
}

/**
 * @brief Encuentra el mayor elemento en un arreglo de enteros.
 * 
 * @param arr Puntero al arreglo de enteros.
 * @param len Longitud del arreglo.
 * @return El mayor elemento del arreglo.
 */
int mayor_en_arr(int* arr, size_t len) {
    return mayor_en_arr_desde(arr, len, 0);
}

int main(void) {
    int arr[] = {12, 43, -123, 54, 9, 0, -21};

    int mayor = mayor_en_arr(arr, sizeof(arr) / sizeof(arr[0])); // Usar sizeof para calcular la longitud del arreglo
    if (mayor == INT_MIN) {
        printf("No se puede encontrar el máximo de un arreglo vacío :(\n");
        return 1;
    }

    printf("Mayor elemento en arr: %d\n", mayor);
    return 0;
}