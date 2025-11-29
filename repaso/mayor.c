// Escribir una función recursiva que encuentre el mayor elemento de un vector.

#include <stddef.h>

/**
 * @brief Encuentra el mayor elemento de un vector de enteros de forma recursiva.
 * 
 * La función `mayor` sirve como un punto de entrada que llama a la función recursiva
 * auxiliar `mayor_desde` para encontrar el valor máximo en el vector.
 * 
 * @param arr Puntero al primer elemento del vector de enteros.
 * @param len La longitud del vector.
 * @return El valor máximo encontrado en el vector.
 */
int mayor(int *arr, size_t len) {
    if (len == 0) {
        return -1; 
    }

    return mayor_desde(arr, len, 0);
}

/**
 * @brief Función auxiliar recursiva para encontrar el mayor elemento a partir de un índice dado.
 * 
 * Esta función recorre el vector recursivamente desde el índice `d` hasta el final,
 * comparando los elementos y devolviendo el mayor valor.
 * 
 * @param arr Puntero al primer elemento del vector de enteros.
 * @param len La longitud del vector.
 * @param d El índice desde el cual comenzar la búsqueda del valor máximo.
 * @return El valor máximo encontrado desde el índice `d` hasta el final del vector.
 */
int mayor_desde(int *arr, size_t len, size_t d) {
    if (d == len - 1) {
        return arr[d];
    }

    int mayor_actual = mayor_desde(arr, len, d + 1);

    return arr[d] > mayor_actual ? arr[d] : mayor_actual;
}