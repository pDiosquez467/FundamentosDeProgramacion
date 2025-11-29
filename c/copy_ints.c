#include <stdlib.h>

/**
 * @brief Copia un arreglo de enteros en memoria dinámica.
 *
 * Esta función asigna memoria dinámica suficiente para contener una copia exacta del
 * arreglo original y copia sus elementos en el nuevo bloque de memoria.
 *
 * @param ints Puntero al arreglo original que se desea copiar. Puede ser `NULL`.
 * @param len Longitud del arreglo original. Si es 0, no se asigna memoria y se retorna `NULL`.
 * @return Un puntero a un nuevo arreglo que contiene los mismos valores que el original,
 *         o `NULL` si `ints` es `NULL`, `len` es 0, o si ocurre un error al asignar memoria.
 *
 * @note Es responsabilidad del llamador liberar la memoria retornada utilizando `free`.
 * @note Si `ints` es `NULL` o `len` es 0, la función no realiza ninguna copia y retorna `NULL`.
 */
int *copy_ints(const int *ints, size_t len) {
    if (ints == NULL || len == 0) {
        return NULL;
    }

    int *nuevos = malloc(sizeof(int) * len);
    if (nuevos == NULL) {
        return NULL; 
    }

    for (size_t i = 0; i < len; i++) {
        nuevos[i] = ints[i];
    }

    return nuevos; 
}
