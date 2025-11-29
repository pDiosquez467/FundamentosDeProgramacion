// Implementar en C un programa que le pida al usuario que ingrese una cadena de texto e imprima por pantalla el resultado 
// de reemplazar en esa cadena todos los caracteres que no son una letra por un espacio. 
// Nota: se puede usar la funcion isalpha del modulo ctype.

// Ejemplo de ejecución:

// Ingrese una cadena: Esta es una oracion! Mira los signos (?) y cosas raras que tiene :).
// Esta es una oracion  Mira los signos     y cosas raras que tiene    

#include <ctype.h>
#include <stddef.h>
#include <stdio.h>

/**
 * @brief Reemplaza todos los caracteres no alfabéticos en una cadena por un carácter específico.
 * 
 * @param s Puntero a la cadena de texto que se modificará.
 * @param c Carácter con el que se reemplazarán todos los caracteres no alfabéticos en la cadena.
 */
void reemplazar_caracteres_no_alfabeticos(char* s, char c) {
    for (size_t i = 0; s[i] != '\0'; i++) {
        if (!isalpha(s[i])) { /**< Si no es una letra, reemplaza el carácter. */
            s[i] = c;
        }
    }
}

int main(void) {
    char entrada[100];

    printf("Ingrese una cadena: ");
    if (fgets(entrada, sizeof(entrada), stdin) == NULL) {
        return 1;
    }

    printf("Antes: %s\n", entrada);

    reemplazar_caracteres_no_alfabeticos(entrada, ' ');

    printf("Después: %s\n", entrada);

    return 0;
}