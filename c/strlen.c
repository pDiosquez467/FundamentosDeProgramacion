#include <stdio.h>

/**
 * Calcula la longitud de una cadena de caracteres.
 *
 * @param s Puntero a una cadena de caracteres (constante).
 * @return La longitud de la cadena, sin contar el carácter nulo '\0'.
 */
unsigned int strlen(const char *s) {
    unsigned int len = 0; // Inicializamos la longitud en 0
    
    // Recorremos la cadena hasta encontrar el carácter nulo '\0'
    while (s[len] != '\0') {
        len++; // Incrementamos la longitud
    }
    
    return len; // Retornamos la longitud
}

int main() {
    const char *cadena = "Hola, mundo!";
    
    // Calcular y mostrar la longitud de la cadena
    unsigned int longitud = strlen(cadena);
    printf("La longitud de la cadena \"%s\" es: %u\n", cadena, longitud);
    
    return 0;
}
