// a. Dadas dos listas ordenadas de números, implementar una función que reciba estas dos arreglos de enteros y devuelva un nuevo
// arreglo que tenga los elementos de ambos arreglos ordenados. El tiempo de ejecución de la función debe ser lineal (proporcional
// a la cantidad total de elementos de las dos listas). b. ¿En qué famoso algoritmo de ordenamiento se utiliza el algoritmo
// del punto anterior? 

// Res: Se utiliza en Mergesort!

#include <stdlib.h>
#include <stdio.h>

/**
 * @brief Combina dos arreglos ordenados en uno nuevo, también ordenado.
 *
 * Esta función toma dos arreglos de enteros ordenados de menor a mayor
 * y devuelve un nuevo arreglo que contiene todos los elementos de ambos,
 * también en orden. El tiempo de ejecución es lineal, O(n), donde n es
 * la suma de los tamaños de ambos arreglos.
 *
 * @param arr1 Primer arreglo de enteros, ordenado de menor a mayor.
 * @param len1 Longitud del primer arreglo.
 * @param arr2 Segundo arreglo de enteros, ordenado de menor a mayor.
 * @param len2 Longitud del segundo arreglo.
 * @return Un puntero al nuevo arreglo combinado, o NULL si ocurre un error.
 *         El usuario es responsable de liberar la memoria del arreglo devuelto.
 *
 * @pre Los arreglos `arr1` y `arr2` deben estar ordenados de menor a mayor.
 */
int *merge(int *arr1, size_t len1, int *arr2, size_t len2) {

    if (arr1 == NULL || arr2 == NULL) {
        return NULL;
    }

    int *mergeados = malloc(sizeof(int) * (len1 + len2));
    if (mergeados == NULL) {
        return NULL;
    }

    size_t s = 0, e = 0, k = 0;

    while (s < len1 && e < len2) {
        if (arr1[s] <= arr2[e]) {
            mergeados[k++] = arr1[s++];
        } else {
            mergeados[k++] = arr2[e++];
        }
    }

    while (s < len1) {
        mergeados[k++] = arr1[s++];
    }

    while (e < len2) {
        mergeados[k++] = arr2[e++];
    }

    return mergeados; 
}

int main(void) {
    int arr1[6] = {3, 5, 12, 22, 67, 90};
    int arr2[3] = {1, 34, 55};

    int *mergeados = merge(arr1, 6, arr2, 3);
    if (mergeados == NULL) {
        printf("Algo salió mal...\n");
        return EXIT_FAILURE;
    }

    for (size_t i = 0; i < 9; i++) {
        printf("%d >> ", mergeados[i]);
    }
    printf("FIN\n");

    // Liberar memoria del arreglo combinado
    free(mergeados);

    return EXIT_SUCCESS;
}
