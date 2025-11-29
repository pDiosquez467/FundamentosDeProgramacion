// Implementá una función que reciba una cadena de caracteres y un carácter. La función retorna una copia de la cadena, 
// pero elimina todo lo que esté después del carácter recibido. Utilizá memoria dinámica. Ejemplo

// ("Esto va ; esto no va", ';') -->| strip_comment |--> "Esto va "

#include <stddef.h>
#include <string.h>
#include <stdlib.h>

/**
 * @brief Crea una copia de una cadena de caracteres, eliminando todo el contenido después de un carácter específico.
 *
 * Esta función recibe una cadena de caracteres `s` y un carácter `c`. Retorna una copia de `s` en memoria
 * dinámica que contiene solo los caracteres antes de la primera aparición de `c`. Si `c` no está presente,
 * la función copia toda la cadena.
 *
 * @param s Puntero a la cadena de caracteres original. Debe ser una cadena terminada en '\0'.
 * @param c Carácter que indica el punto a partir del cual se elimina el resto de la cadena.
 * @return char* Puntero a la nueva cadena copiada en memoria dinámica, o `NULL` si la asignación de memoria falla.
 *
 * @note Es responsabilidad del usuario liberar la memoria con `free()` cuando ya no se necesite la cadena copiada.
 */
char *strip_comment(const char *s, char c) {
    if (s == NULL) {
        return NULL; 
    }

    size_t len = 0;
    while (s[len] != '\0' && s[len] != c) {
        len++;
    }

    char *v = malloc(len + 1);
    if (v == NULL) {
        return NULL; 
    }

    for (size_t i = 0; i < len; i++) {
        v[i] = s[i];
    }
    v[len] = '\0'; 

    return v;
}