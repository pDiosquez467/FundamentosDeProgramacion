#include <stdio.h>

/**
 * Calcula la longitud de una cadena de caracteres de forma recursiva.
 *
 * @param s Puntero a una cadena de caracteres (constante).
 * @param desde Índice desde el cual se comienza a contar.
 * @return La longitud de la cadena a partir del índice dado, sin contar el carácter nulo '\0'.
 */
unsigned int strlen_desde(const char *s, int desde) { 
    // Caso base: si llegamos al carácter nulo, retornamos 0
    if (s[desde] == '\0') { 
        return 0;
    }
    
    // Llamada recursiva incrementando el índice
    return 1 + strlen_desde(s, desde + 1); 
}

/**
 * Calcula la longitud de una cadena de caracteres.
 *
 * @param s Puntero a una cadena de caracteres (constante).
 * @return La longitud de la cadena, sin contar el carácter nulo '\0'.
 */
unsigned int strlen(const char *s) { 
    return strlen_desde(s, 0); // Llamamos a la función recursiva comenzando desde el índice 0
}

int main() {
    const char *cadena = "Hola, mundo!";
    
    // Calcular y mostrar la longitud de la cadena
    unsigned int longitud = strlen(cadena);
    printf("La longitud de la cadena \"%s\" es: %u\n", cadena, longitud);
    
    return 0;
}
