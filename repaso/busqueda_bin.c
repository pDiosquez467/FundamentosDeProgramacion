// (búsqueda binaria) Implemente una función similar de búsqueda, utilizando búsqueda binaria. Prototipos:

// const int * busqueda_binaria(const int * v, /* vector donde buscar */
//                              size_t n,      /* largo del vector */
//                              int objetivo,  /* elemento a buscar */
//                              size_t izq,    /* franja del vector donde buscar, */
//                              size_t der);   /* delimitada por izq y der */

// bool busqueda_binaria(int * v, /* vector donde buscar */
//                        size_t n,      /* largo del vector */
//                        int objetivo,  /* elemento a buscar */
//                        size_t izq,    /* franja del vector donde buscar, */
//                        size_t der,    /* delimitada por izq y der */
//                        int ** resultado);

#include <stddef.h>
#include <stdbool.h>

/**
 * busqueda_binaria - Realiza una búsqueda binaria en un array ordenado de enteros.
 * 
 * @v: Puntero al primer elemento del array donde se realizará la búsqueda.
 * @n: Longitud del array (no utilizada directamente en la búsqueda binaria).
 * @objetivo: El número a buscar en el array.
 * @izq: Índice del límite izquierdo del subarray en la búsqueda binaria.
 * @der: Índice del límite derecho del subarray en la búsqueda binaria.
 * 
 * Retorna un puntero a la posición del primer elemento que coincida con el 
 * valor de 'objetivo'. Si no se encuentra, retorna NULL.
 * 
 * La búsqueda binaria requiere que el array esté previamente ordenado.
 * 
 * Retorno:
 * - Puntero al elemento del array si se encuentra el 'objetivo'.
 * - NULL si no se encuentra el 'objetivo'.
 */
int *busqueda_binaria(const int *v, size_t n, int objetivo, size_t izq, size_t der) {
    while (izq <= der) {
        size_t mid = izq + (der - izq) / 2;  

        if (v[mid] == objetivo) {
            return (v + mid);  
        }

        if (v[mid] < objetivo) {
            izq = mid + 1;  
        } else {
            der = mid - 1; 
        }
    }

    return NULL;  
}

#include <stdbool.h>

/**
 * busqueda_binaria - Realiza una búsqueda binaria en un array ordenado de enteros.
 * 
 * @v: Puntero al primer elemento del array donde se realizará la búsqueda.
 * @n: Longitud del array (no utilizada directamente en la búsqueda binaria).
 * @objetivo: El número a buscar en el array.
 * @izq: Índice del límite izquierdo del subarray en la búsqueda binaria.
 * @der: Índice del límite derecho del subarray en la búsqueda binaria.
 * @resultado: Puntero a puntero donde se almacenará la dirección del 'objetivo'
 *             si se encuentra en el array.
 * 
 * Retorna:
 * - true si el 'objetivo' se encuentra en el array y actualiza 'resultado'.
 * - false si el 'objetivo' no se encuentra y asigna NULL a 'resultado'.
 * 
 * La búsqueda binaria requiere que el array esté previamente ordenado.
 * 
 * La función actualiza el puntero 'resultado' con la posición del 'objetivo' 
 * en el array si se encuentra. Si no se encuentra, se asigna NULL a 'resultado'.
 */
bool busqueda_binaria(const int *v, size_t n, int objetivo, size_t izq, size_t der, int **resultado) {
    while (izq <= der) {
        size_t mid = izq + (der - izq) / 2;  

        if (v[mid] == objetivo) {
            *resultado = v + mid;  
            return true;  
        }

        if (v[mid] < objetivo) {
            izq = mid + 1;  
        } else {
            der = mid - 1;  
        }
    }
    
    *resultado = NULL;  
    return false;  
}