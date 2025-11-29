// Escribir una función que le pida al usuario una cadena y la imprima invertida.

#include <string.h>
#include <stdio.h>
#include <stdlib.h>
#define MAX_LENGTH 100

/**
 * @brief Invierte una cadena de caracteres.
 * 
 * @param s Cadena de entrada a invertir.
 * @return Un puntero a una nueva cadena que contiene los caracteres de `s` en orden inverso.
 *         Si ocurre un error de memoria o `s` es NULL, devuelve NULL.
 * 
 * @note La memoria asignada para la cadena invertida debe liberarse por el llamador.
 */
char *invertida(const char *s) {
    if (s == NULL) {
        return NULL; 
    }

    size_t len = strlen(s);
    char *v = malloc(len + 1); 
    if (v == NULL) {
        return NULL; 
    }

    for (size_t i = 0; i < len; i++) {
        v[i] = s[len - i - 1];
    }
    v[len] = '\0'; 

    return v;
}

int main(void){
    // char cadena[100];
    // printf("Ingrese una cadena de texto: ");
    // if(fgets(cadena, sizeof(cadena), stdin) == NULL){
    //     return EXIT_FAILURE;
    // }
    // size_t len = strlen(cadena);
    // if(len > 0 && cadena[len - 1] == '\n'){
    //     cadena[len - 1] = '\0';
    //     len--; // Se debe actualizar el largo de la cadena al eliminar un caracter.
    // }

    // printf("Cadena invertida: ");
    // for (size_t i = 0; i < len; i++)
    // {
    //     printf("%c", cadena[len - i - 1]);
    // }
    // printf("\n");

    // return EXIT_SUCCESS;

    char cadena[MAX_LENGTH];
    printf("Ingrese una cadena de texto: ");
    if (fgets(cadena, sizeof(cadena), stdin) == NULL) {
        fprintf(stderr, "Error al leer la entrada.\n");
        return EXIT_FAILURE;
    }

    size_t len = strlen(cadena);
    if (len > 0 && cadena[len - 1] == '\n') {
        cadena[len - 1] = '\0';
    }

    char *v = invertida(cadena);
    if (v == NULL) {
        fprintf(stderr, "Error al invertir la cadena.\n");
        return EXIT_FAILURE;
    }

    printf("Cadena original: %s\n", cadena);
    printf("Cadena invertida: %s\n", v);

    free(v);

    return EXIT_SUCCESS;

}