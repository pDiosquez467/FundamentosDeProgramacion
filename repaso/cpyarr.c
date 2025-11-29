// Implementá 2 funciones equivalentes a las 2 funciones del punto anterior, pero en lugar de copiar una cadena, copian un
// arreglo de números.

#include <stddef.h>
#include <stdbool.h>
#include <stdlib.h>

/**
 * @brief Crea una copia de un arreglo de enteros en memoria dinámica.
 *
 * Esta función recibe un puntero a un arreglo de enteros y su longitud, y retorna
 * una copia del mismo en una ubicación de memoria dinámica. Si la asignación de memoria
 * falla, retorna `NULL`.
 *
 * @param arr Puntero al arreglo de enteros original.
 * @param len Longitud del arreglo (número de elementos).
 * @return int* Puntero al nuevo arreglo copiado en memoria dinámica, o `NULL` si la
 *         asignación de memoria falla.
 *
 * @note Es responsabilidad del usuario liberar la memoria con `free()` cuando ya no se necesite.
 */
int *cpyarr(const int *arr, size_t len) {
    if (arr == NULL || len == 0) {
        return NULL; 
    }

    int *v = malloc(len * sizeof(int));
    if (v == NULL) {
        return NULL; 
    }

    for (size_t i = 0; i < len; i++) {
        v[i] = arr[i];
    }

    return v;
}

/**
 * @brief Copia un arreglo de enteros en una ubicación de memoria prealocada.
 *
 * Esta función copia el contenido de un arreglo de enteros `arr` en otro arreglo `v`,
 * que debe estar prealocado con espacio suficiente. Retorna `true` si la operación es
 * exitosa, o `false` si el espacio de `v` no es suficiente.
 *
 * @param arr Puntero al arreglo de enteros original.
 * @param len_arr Longitud del arreglo de entrada `arr`.
 * @param v Puntero al arreglo de enteros de destino, prealocado.
 * @param len_v Longitud del arreglo de destino `v` (número de elementos).
 * @return bool `true` si la copia fue exitosa, `false` si `v` no tiene suficiente espacio.
 */
bool cpyarr(const int *arr, size_t len_arr, int *v, size_t len_v) {
    if (arr == NULL || v == NULL || len_arr > len_v) {
        return false; 
    }

    for (size_t i = 0; i < len_arr; i++) {
        v[i] = arr[i];
    }

    return true;
}