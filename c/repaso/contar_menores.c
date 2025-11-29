// Escribir en C la función contar_menores, que recibe un vector de enteros y la cantidad de elementos,
// y devuelve cuántos números del vector son menores al valor recibido.

#include <stddef.h>

/**
 * @brief Cuenta cuántos elementos en el arreglo son menores a un valor dado.
 * 
 * @param arr Puntero al arreglo de enteros.
 * @param len Tamaño del arreglo.
 * @param valor Valor de referencia para la comparación.
 * @return La cantidad de elementos en el arreglo que son menores a valor.
 */
unsigned int contar_menores(const int* arr, size_t len, int valor) {
    unsigned int cant = 0;

    for (size_t i = 0; i < len; i++) {
        if (arr[i] < valor) {
            cant++;
        }
    }
    return cant;
}