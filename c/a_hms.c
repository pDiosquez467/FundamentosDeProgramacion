// Escribir una función que convierta un número que representa una cantidad de segundos, a su equivalente en horas, minutos
// y segundos, retornando las partes por la interfaz, bool por el nombre, indicando el resultado de la operación, true
// de ser posible false si no. Realizar las validaciones pertinentes.

#include <stdbool.h>
#include <stdlib.h>

/**
 * @brief Convierte una cantidad de segundos a su equivalente en horas, minutos y segundos.
 *
 * La función toma un número de segundos no negativo y lo convierte a horas, minutos y segundos,
 * almacenando los resultados en las direcciones de memoria proporcionadas por los punteros `h`, `m` y `s`.
 * La función retorna `true` si la conversión es exitosa, o `false` si el número de segundos es negativo.
 *
 * @param segundos Cantidad de segundos a convertir. Debe ser un número no negativo.
 * @param h Puntero a una variable donde se almacenará el número de horas resultante.
 * @param m Puntero a una variable donde se almacenará el número de minutos resultante.
 * @param s Puntero a una variable donde se almacenará el número de segundos restantes.
 * @return `true` si la conversión es exitosa, `false` si el número de segundos es negativo.
 *
 * @note La función no realiza la conversión si el número de segundos es negativo. Se recomienda
 * validar que los punteros `h`, `m` y `s` no sean `NULL` antes de llamar a la función.
 */
bool a_hms(int segundos, int* h, int* m, int* s) {
    if (segundos < 0) {
        return false;
    }
    if (h == NULL || m == NULL || s == NULL) {
        return false;
    }
    
    *h = segundos / 3600;
    *m = (segundos % 3600) / 60;
    *s = (segundos % 3600) % 60;
    return true;
}