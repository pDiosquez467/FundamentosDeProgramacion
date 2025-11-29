// Implementar una función que reciba 2 vectores y sus longitudes, y copie el contenido de uno en el otro, usando el
// siguiente prototipo y notación de punteros en la implementación, la función debe devolver true de poder realizar 
// la operación false en caso contrario:

// bool veccpy(double * dest, size_t ldest, const double * orig, size_t lorig);

#include <stddef.h>
#include <stdbool.h>

/**
 * @brief Copia el contenido de un vector origen en un vector destino.
 *
 * Esta función copia el contenido de un vector `orig` en otro vector `dest`,
 * verificando que ambos tengan la misma longitud y que no sean punteros nulos.
 *
 * @param dest Puntero al vector destino.
 * @param ldest Longitud del vector destino.
 * @param orig Puntero al vector origen (const para garantizar que no se modifique).
 * @param lorig Longitud del vector origen.
 * @return `true` si la copia se realiza con éxito, `false` en caso de error (si las longitudes
 *         son diferentes o alguno de los punteros es `NULL`).
 */
bool veccpy(double *dest, size_t ldest, const double *orig, size_t lorig) {
    if (ldest != lorig || dest == NULL || orig == NULL) {
        return false;
    }

    for (size_t i = 0; i < lorig; i++) {
        dest[i] = orig[i];
    }

    return true;
}