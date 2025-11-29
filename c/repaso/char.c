// Implementar en C una función que reciba una cadena e imprima la cantidad de letras, números y espacios presentes en
// la misma.
// Usar las funciones de la biblioteca: int isalpha(char), int isdigit(char), isspace(char).

#include <stdio.h>
#include <ctype.h>

/**
 * @brief Imprime la cantidad de letras, números y espacios en una cadena de caracteres.
 *
 * Esta función recorre una cadena de caracteres y utiliza las funciones de la biblioteca
 * <ctype.h> para contar la cantidad de letras (`isalpha`), números (`isdigit`) y espacios (`isspace`).
 * Finalmente, imprime los resultados en la salida estándar.
 *
 * @param cadena Un puntero a la cadena de caracteres a analizar.
 */
void contar_y_imprimir_caracteres(const char *cadena) {
    int cantidad_letras = 0;
    int cantidad_numeros = 0;
    int cantidad_espacios = 0;

    for (size_t i = 0; cadena[i] != '\0'; i++) {
        if (isalpha(cadena[i])) {
            cantidad_letras++;
        } else if (isdigit(cadena[i])) {
            cantidad_numeros++;
        } else if (isspace(cadena[i])) {
            cantidad_espacios++;
        }
    }

    // Imprime los resultados.
    printf("Cantidad de letras, números y espacios:\n");
    printf("Letras: %d\n", cantidad_letras);
    printf("Números: %d\n", cantidad_numeros);
    printf("Espacios: %d\n", cantidad_espacios);
}

int main(void) {
    contar_y_imprimir_caracteres("Hola a todos, yo soy el león! 321");
    return 0;
}
