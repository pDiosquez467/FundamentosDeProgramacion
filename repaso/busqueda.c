// (búsqueda lineal) Implementar una función que reciba un vector, su longitud, un número objetivo a buscar y retorne
// un puntero a la posición en la que se encuentra. ¿Qué ocurre en caso que el objetivo no se encuentre y qué se retorna?
// Implemente 2 versiones de la función, utilizando los siguientes prototipos:

// const int * busqueda_lineal(const int * v, size_t n, int objetivo);
// bool busqueda_lineal(int * v, size_t n, int objetivo, int ** resultado);

#include <stddef.h>
#include <stdbool.h>

/**
 * busqueda_lineal - Realiza una búsqueda lineal de un número en un vector.
 * 
 * @v: Puntero al primer elemento del array donde se realizará la búsqueda.
 * @n: Longitud del array.
 * @objetivo: El número a buscar en el array.
 * 
 * Retorna un puntero a la posición del primer elemento que coincida con el 
 * valor de 'objetivo'. Si no se encuentra, retorna NULL.
 * 
 * Retorno:
 * - Puntero al elemento del array si se encuentra el 'objetivo'.
 * - NULL si no se encuentra el 'objetivo'.
 */
const int *busqueda_lineal(const int *v, size_t n, int objetivo) {
    for (size_t i = 0; i < n; i++) {
        if (v[i] == objetivo) {
            return v + i;  // Retorna puntero al elemento encontrado.
        }
    }
    return NULL;  // Si no se encuentra, retorna NULL.
}


/**
 * busqueda_lineal - Realiza una búsqueda lineal de un número en un vector 
 * y actualiza un puntero con la dirección del elemento encontrado.
 * 
 * @v: Puntero al primer elemento del array donde se realizará la búsqueda.
 * @n: Longitud del array.
 * @objetivo: El número a buscar en el array.
 * @resultado: Puntero a puntero donde se almacenará la dirección del 
 *             elemento encontrado (si es que se encuentra).
 * 
 * Retorna:
 * - true si el 'objetivo' se encuentra en el array y actualiza 'resultado'.
 * - false si el 'objetivo' no se encuentra y asigna NULL a 'resultado'.
 * 
 * Esta versión permite que la función actualice directamente el puntero 
 * pasado a través del parámetro 'resultado' para indicar la posición del 
 * 'objetivo' si se encuentra, o NULL si no se encuentra.
 */
bool busqueda_lineal(int *v, size_t n, int objetivo, int **resultado) {
    for (size_t i = 0; i < n; i++) {
        if (v[i] == objetivo) {
            *resultado = v + i;  // Actualiza 'resultado' con la posición del elemento encontrado.
            return true; 
        }
    }
    
    *resultado = NULL;  // Si no se encuentra el objetivo, asigna NULL a 'resultado'.
    return false;  
}