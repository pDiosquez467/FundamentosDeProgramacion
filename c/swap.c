// Implementar una función swap que reciba 2 datos a y b por puntero y los intercambie, de forma tal que
// b sea a y viceversa.

#include <string.h>

/**
 * @brief Intercambia los contenidos de dos bloques de memoria de un tamaño especificado.
 *
 * La función toma dos punteros a bloques de memoria y los intercambia. El tamaño
 * del bloque de memoria a intercambiar es especificado por el parámetro `size`.
 * Es útil para intercambiar valores de variables de cualquier tipo, siempre que
 * el tamaño del tipo sea conocido.
 *
 * @param a Puntero al primer bloque de memoria a intercambiar.
 * @param b Puntero al segundo bloque de memoria a intercambiar.
 * @param size Tamaño en bytes de los bloques de memoria a intercambiar.
 *
 * @note La función asume que los bloques de memoria no se solapan. Si los bloques 
 * se solapan, el comportamiento es indefinido.
 */
void swap(void* a, void* b, size_t size) {
    char aux[size];
    memcpy(aux, a, size);
    memcpy(a, b, size);
    memcpy(b, aux, size);
}