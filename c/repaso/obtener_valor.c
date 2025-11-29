// Escribir en C la función int obtener_valor(const int vector[], int len, int pos). La función debe devolver el valor 
// que se encuentra en vector[pos], interpretando pos como en Python. Es decir, pos puede tomar valores entre -len y 
// len - 1; y para los valores negativos busca los elementos comenzando desde la última posición del vector. Si pos no
// es válida, devolver la constante INT_MIN (asumir que la constante ya fue declarada).

#include <limits.h>

/**
 * Obtiene el valor de un vector en una posición específica, interpretando el índice
 * de manera compatible con los índices negativos de Python.
 *
 * @param vector Arreglo de enteros del cual se desea obtener el valor.
 * @param len Longitud del arreglo.
 * @param pos Posición del elemento a obtener, puede estar en el rango [-len, len - 1].
 * Si pos es negativo, la búsqueda empieza desde el final del vector.
 * @return El valor en vector[pos] si el índice es válido; de lo contrario, devuelve INT_MIN.
 */
int obtener_valor(const int vector[], int len, int pos) {
    if (pos < 0) {
        pos += len;
    }

    if (pos >= 0 && pos < len) {
        return vector[pos];
    }
    return INT_MIN;
}