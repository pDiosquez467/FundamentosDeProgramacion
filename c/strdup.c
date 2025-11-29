
#include <stdlib.h>
#include <string.h>

/**
 * @brief Duplica una cadena de texto alojándola en memoria dinámica.
 *
 * Esta función crea una copia exacta de la cadena dada, almacenándola en el heap.
 * Si la cadena de entrada es `NULL`, la función retorna `NULL`.
 *
 * @param s La cadena de texto a duplicar. Puede ser `NULL`.
 * @return Un puntero a la cadena duplicada en memoria dinámica.
 *         Retorna `NULL` si `s` es `NULL` o si ocurre un error de asignación de memoria.
 * 
 * @note Es responsabilidad del usuario liberar la memoria de la cadena duplicada utilizando `free`.
 */
char *strdup(const char *s) {
    if (s == NULL) {
        return NULL; 
    }

    char *dup = malloc(strlen(s) + 1);
    if (dup == NULL) {
        return NULL; 
    }

    strcpy(dup, s);

    return dup; 
}