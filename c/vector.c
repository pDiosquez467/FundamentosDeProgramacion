// Implementar funciones que reciban un arreglo de números y su longitud y realicen las operaciones detalladas abajo.
// Utilice notación de punteros exclusivamente.

#include <string.h>
#include <stddef.h>

/**
 * @brief Completa un arreglo de enteros con ceros.
 *
 * La función establece todos los elementos del arreglo de enteros en cero.
 *
 * @param arr Puntero al arreglo de enteros a modificar.
 * @param size Tamaño del arreglo.
 *
 * @note Si el puntero `arr` es `NULL` o el tamaño es cero, la función no realiza ninguna operación.
 */
void ceros(int* arr, size_t size) {
    if (arr == NULL || size == 0) {
        return;
    }
    for (size_t i = 0; i < size; i++) {
        *(arr + i) = 0;
    }
}

/**
 * @brief Completa un arreglo de enteros con unos.
 *
 * La función establece todos los elementos del arreglo de enteros en uno.
 *
 * @param arr Puntero al arreglo de enteros a modificar.
 * @param size Tamaño del arreglo.
 *
 * @note Si el puntero `arr` es `NULL` o el tamaño es cero, la función no realiza ninguna operación.
 */
void unos(int* arr, size_t size) {
    if (arr == NULL || size == 0) {
        return;
    }
    for (size_t i = 0; i < size; i++) {
        *(arr + i) = 1;
    }
}

/**
 * @brief Calcula la suma de los elementos de un arreglo y la almacena en la variable proporcionada.
 *
 * @param arr Puntero al arreglo de enteros cuyos elementos se sumarán.
 * @param size Tamaño del arreglo.
 * @param suma Puntero a la variable donde se almacenará la suma de los elementos.
 *
 * @note Si `arr` o `suma` es `NULL` o si el tamaño es cero, la función no realiza la operación.
 */
void suma_arr(int* arr, size_t size, int* suma) {
    if (arr == NULL || suma == NULL || size == 0) {
        return;
    }
    *suma = 0; // Inicializar la suma a cero
    for (size_t i = 0; i < size; i++) {
        *suma += *(arr + i);
    }
}

/**
 * @brief Calcula la media de los elementos de un arreglo y la almacena en la variable proporcionada.
 *
 * @param arr Puntero al arreglo de enteros cuyos elementos se utilizarán para calcular la media.
 * @param size Tamaño del arreglo.
 * @param media Puntero a la variable donde se almacenará la media calculada.
 *
 * @note Si `arr` o `media` es `NULL` o si el tamaño es cero, la función no realiza la operación.
 */
void media_arr(int* arr, size_t size, float* media) {
    if (arr == NULL || media == NULL || size == 0) {
        return;
    }
    int acum = 0;
    for (size_t i = 0; i < size; i++) {
        acum += *(arr + i);
    }
    *media = (float)acum / size;
}

/**
 * @brief Encuentra el valor máximo en un arreglo de enteros y lo almacena en la variable proporcionada.
 *
 * @param arr Puntero al arreglo de enteros en el que se buscará el valor máximo.
 * @param size Tamaño del arreglo.
 * @param maximo Puntero a la variable donde se almacenará el valor máximo encontrado.
 *
 * @note Si `arr` o `maximo` es `NULL`, o si el tamaño es cero, la función no realiza la operación.
 */
void maximo_arr(int* arr, size_t size, int* maximo) {
    if (arr == NULL || maximo == NULL || size == 0) {
        return;
    }
    *maximo = *arr; // Inicializar con el primer elemento
    for (size_t i = 1; i < size; i++) {
        if (*(arr + i) > *maximo) {
            *maximo = *(arr + i);
        }
    }
}

/**
 * @brief Encuentra el valor mínimo en un arreglo de enteros y lo almacena en la variable proporcionada.
 *
 * @param arr Puntero al arreglo de enteros en el que se buscará el valor mínimo.
 * @param size Tamaño del arreglo.
 * @param min Puntero a la variable donde se almacenará el valor mínimo encontrado.
 *
 * @note Si `arr` o `min` es `NULL`, o si el tamaño es cero, la función no realiza la operación.
 */
void minimo_arr(int* arr, size_t size, int* min) {
    if (arr == NULL || min == NULL || size == 0) {
        return;
    }
    *min = *arr; // Inicializar con el primer elemento
    for (size_t i = 1; i < size; i++) {
        if (*(arr + i) < *min) {
            *min = *(arr + i);
        }
    }
}

/**
 * @brief Modifica los elementos del arreglo reemplazándolos por sus valores al cuadrado.
 *
 * @param arr Puntero al arreglo de enteros a modificar.
 * @param size Tamaño del arreglo.
 *
 * @note Si `arr` es `NULL` o si el tamaño es cero, la función no realiza la operación.
 */
void cuadrados(int* arr, size_t size) {
    if (arr == NULL || size == 0) {
        return;
    }
    for (size_t i = 0; i < size; i++) {
        *(arr + i) *= *(arr + i);
    }
}

/**
 * @brief Modifica los elementos del arreglo reemplazando cada elemento por su signo.
 *
 * La función reemplaza cada elemento del arreglo con 1 si el valor es positivo o cero,
 * y con -1 si el valor es negativo.
 *
 * @param arr Puntero al arreglo de enteros a modificar.
 * @param size Tamaño del arreglo.
 *
 * @note Si `arr` es `NULL` o si el tamaño es cero, la función no realiza la operación.
 */
void signos(int* arr, size_t size) {
    if (arr == NULL || size == 0) {
        return;
    }
    for (size_t i = 0; i < size; i++) {
        *(arr + i) = (*(arr + i) >= 0) ? 1 : -1;
    }
}