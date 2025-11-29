#include <stdio.h>

#include <stdio.h>

/**
 * @brief Función auxiliar recursiva que realiza el merge de dos subarreglos ordenados en un solo arreglo de manera ordenada.
 * 
 * @param arr1 Primer subarreglo ordenado.
 * @param len1 Longitud del primer subarreglo.
 * @param arr2 Segundo subarreglo ordenado.
 * @param len2 Longitud del segundo subarreglo.
 * @param mergeados Arreglo donde se almacenan los elementos de ambos subarreglos de forma ordenada.
 * @param s Índice actual del primer subarreglo.
 * @param e Índice actual del segundo subarreglo.
 * @param k Índice actual en el arreglo mergeado.
 */
void _merge(int* arr1, int len1, int* arr2, int len2, int* mergeados, int s, int e, int k) {
    if (s == len1 || e == len2) {  // Condición base: uno de los arreglos ha sido completamente procesado.
        // Agregar elementos restantes del primer arreglo (si los hay)
        while (s < len1) {
            mergeados[k++] = arr1[s++];
        }
        // Agregar elementos restantes del segundo arreglo (si los hay)
        while (e < len2) {
            mergeados[k++] = arr2[e++];
        }
        return;
    }

    // Comparar y ordenar los elementos de ambos subarreglos
    if (arr1[s] <= arr2[e]) {
        mergeados[k] = arr1[s];
        _merge(arr1, len1, arr2, len2, mergeados, s + 1, e, k + 1);
    } else {
        mergeados[k] = arr2[e];
        _merge(arr1, len1, arr2, len2, mergeados, s, e + 1, k + 1);
    }
}

/**
 * @brief Función principal que combina dos subarreglos ordenados en un solo arreglo ordenado.
 * 
 * @param arr1 Primer subarreglo ordenado.
 * @param len1 Longitud del primer subarreglo.
 * @param arr2 Segundo subarreglo ordenado.
 * @param len2 Longitud del segundo subarreglo.
 * @param mergeados Arreglo donde se almacenan los elementos de ambos subarreglos de forma ordenada.
 */
void merge(int* arr1, int len1, int* arr2, int len2, int* mergeados) {
    _merge(arr1, len1, arr2, len2, mergeados, 0, 0, 0);
}


int main(void) {
    int arr1[] = {1, 3, 5};
    int arr2[] = {2, 4, 6};
    int mergeados[6];

    merge(arr1, 3, arr2, 3, mergeados);

    for (int i = 0; i < 6; i++) {
        printf("%d ", mergeados[i]);
    }
    printf("\n");

    return 0;
}