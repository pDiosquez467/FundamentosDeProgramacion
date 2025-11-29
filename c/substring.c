
#include <stdlib.h>
#include <string.h>

/**
 * @brief Crea un nuevo subconjunto (subcadena) de la cadena original.
 *
 * Esta función extrae una porción de la cadena `s` comenzando en el índice `inicio`
 * y con una longitud de hasta `largo` caracteres. La subcadena resultante se aloja en
 * memoria dinámica y termina con un carácter nulo (`\0`).
 *
 * @param s La cadena original desde la cual se extraerá la subcadena. No puede ser `NULL`.
 * @param inicio Índice inicial desde donde comienza la subcadena. Debe estar dentro del rango [0, strlen(s)].
 * @param largo Longitud máxima de la subcadena. Si excede los caracteres disponibles desde `inicio`, se ajusta al tamaño restante.
 * @return Un puntero a la subcadena creada, o `NULL` si ocurre un error (e.g., `s` es `NULL`, falla de memoria, o índice fuera de rango).
 *
 * @note Es responsabilidad del usuario liberar la memoria retornada usando `free`.
 */
char *substring(const char *s, int inicio, int largo) {
    size_t longitud_disponible = strlen(s) - inicio;
    if (largo > (int)longitud_disponible) {
        largo = (int)longitud_disponible;
    }

    char *sub = malloc(largo + 1);
    if (sub == NULL) {
        return NULL; 
    }

    size_t i = 0;
    for (; i < (size_t)largo; i++) {
        sub[i] = s[inicio + i];
    }

    sub[i] = '\0'; 

    return sub; 
}
