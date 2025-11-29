#include <stdlib.h>
#include <string.h>
#include <stdio.h>

/**
 * @brief Crea una copia de una cadena sin los espacios al inicio.
 * 
 * @param s Puntero a la cadena de entrada que puede contener espacios al inicio.
 * @return Un puntero a la nueva cadena sin los espacios del comienzo, o NULL si la asignación de memoria falla.
 * 
 * La función recorre la cadena de entrada y se desplaza más allá de los espacios iniciales.
 * Luego, asigna memoria para la nueva cadena y copia los caracteres restantes.
 * La cadena resultante termina con un carácter nulo.
 */
char *left_trim(const char *s) {
    if (s == NULL) {
        return NULL;
    }

    size_t i = 0;
    while (s[i] == ' ') {
        i++;
    }

    char *v = malloc(strlen(s) - i + 1);
    if (v == NULL) {
        return NULL;
    }

    size_t j = 0;
    for (; s[i] != '\0'; i++, j++) {
        v[j] = s[i];
    }

    v[j] = '\0';

    return v;
}

int main(void) {
    char s[] = "     la izquierda  ";
    char *copy = left_trim(s);
    if (copy == NULL) {
        printf("Ocurrió un error.\n");
        return EXIT_FAILURE;
    }

    printf("Original: \"%s\"\n", s);
    printf("Trimmed: \"%s\"\n", copy);

    free(copy);

    return EXIT_SUCCESS;
}