
#include <stdio.h>

/**
 * @brief Intercambia dos elementos en un arreglo.
 *
 * Esta función toma un arreglo y dos índices, y 
 * intercambia los valores en esos índices.
 *
 * @param arr Puntero al arreglo de enteros.
 * @param s Índice del primer elemento a intercambiar.
 * @param e Índice del segundo elemento a intercambiar.
 */
void swap(int* arr, int s, int e) {
    int aux = arr[s];
    arr[s] = arr[e];
    arr[e] = aux;
}

/**
 * @brief Ubica un elemento en su posición correcta en el arreglo.
 *
 * Esta función toma un arreglo y un índice, y mueve el elemento
 * en el índice a su posición correcta, desplazando elementos mayores.
 *
 * @param arr Puntero al arreglo de enteros.
 * @param s Índice del elemento que se debe mover.
 */
void mover_a_posicion_correcta(int* arr, int s) {
    while (s > 0 && arr[s] < arr[s - 1]) {
        swap(arr, s, s - 1);
        s--;
    }
}

/**
 * @brief Ordena un arreglo de enteros utilizando el método de inserción.
 *
 * La función toma un puntero a un arreglo de enteros y su longitud, y
 * ordena el arreglo en su lugar utilizando el algoritmo de inserción.
 *
 * @param arr Puntero al arreglo de enteros.
 * @param len Longitud del arreglo.
 */
void insercion(int* arr, int len) {
    for (int i = 1; i < len; i++) {
        if (arr[i] < arr[i - 1]) {
            mover_a_posicion_correcta(arr, i);
        }
    }
}

/**
 * @brief Función principal del programa.
 *
 * Esta función crea un arreglo de enteros, llama a la función de ordenación
 * e imprime el arreglo ordenado.
 *
 * @return Siempre retorna 0.
 */
int main(void) {
    int arr[] = {12, 4, 5, 21, 6, 7, 98};
    insercion(arr, sizeof(arr) / sizeof(arr[0])); // Calcula la longitud del arreglo.

    for (int i = 0; i < sizeof(arr) / sizeof(arr[0]); i++) {
        printf("%d >> ", arr[i]);
    }
    printf("FIN\n");

    return 0;
}