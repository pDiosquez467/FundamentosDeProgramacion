// Implementar en C un programa que le pida al usuario que ingrese una cadena de texto e imprima por pantalla el
// resultado de reemplazar en esa cadena todos los caracteres que no son una letra por un espacio. 
// Nota: se puede usar la funcion isalpha del modulo ctype.

// Ejemplo de ejecución:

// Ingrese una cadena: Esta es una oracion! Mira los signos (?) y cosas raras que tiene :).
// Esta es una oracion  Mira los signos     y cosas raras que tiene    

#include <ctype.h>
#include <stdlib.h>
#include <string.h>
#include <stdio.h>

/**
 * @brief Reemplaza en una cadena todos los caracteres que no son letras por un carácter específico.
 * 
 * La función `caracteres_no_alpha` toma una cadena de entrada `s` y un carácter `c` para reemplazar
 * todos los caracteres que no son letras en la cadena con `c`. Se utiliza la función `isalpha` de 
 * la biblioteca `<ctype.h>` para determinar si un carácter es una letra.
 * 
 * @param s Puntero a la cadena de caracteres original.
 * @param c Carácter con el que se reemplazarán todos los caracteres no alfabéticos.
 * @return Un puntero a una nueva cadena con los caracteres modificados. Retorna `NULL` si la asignación de memoria falla o `s` es `NULL`.
 */
char *caracteres_no_alpha(const char *s, char c) {
    if (s == NULL) {
        return NULL;
    }

    char *sm = malloc(strlen(s) + 1);
    if (sm == NULL) {
        return NULL; 
    }

    size_t i = 0;
    for (; s[i] != '\0'; i++) {
        if (!isalpha(s[i])) {
            sm[i] = c;
        } else {
            sm[i] = s[i]; 
        }
    }

    sm[i] = '\0';
    return sm; 
}

int main(void) {
    char s[] = "Esta es una oracion! Mira los signos (?) y cosas raras que tiene :).";

    char *sm = caracteres_no_alpha(s, ' ');
    if (sm == NULL) {
        return EXIT_FAILURE;
    }

    printf("Antes: \n\t%s\n", s);
    printf("Después: \n\t%s\n", sm);

    free(sm);

    return EXIT_SUCCESS;
}