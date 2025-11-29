// Escribir en C una función que pida una cadena al usuario y la imprima invertida.

#include <stdio.h>
#include <string.h>

#define CAPACIDAD_ENTRADA 30

/**
 * @brief Programa que invierte una cadena ingresada por el usuario.
 *
 * Este programa solicita al usuario que ingrese una cadena de texto y 
 * luego la imprime en orden inverso.
 *
 * @return 0 si el programa se ejecuta correctamente.
 */
int main(void) {
    char cadena[CAPACIDAD_ENTRADA];

    printf("Ingrese la cadena: ");
    fgets(cadena, sizeof(cadena), stdin);

    // ALternativa 1

    // Eliminar el carácter de nueva línea al final si está presente
    // size_t longitud = strlen(cadena);
    // if (cadena[longitud - 1] == '\n') {
    //     cadena[longitud - 1] = '\0';
    //     longitud--; // Actualizar la longitud para excluir el carácter de nueva línea
    // }

    // for (int i = longitud - 1; i >= 0; i--) {
    //     printf("%c", cadena[i]);
    // }
    // printf("\n"); 

    // Alternativa 2, invirtiendo la cadena

    size_t longitud = strlen(cadena);
    cadena[longitud - 1] = '\0';
    longitud--;

    for (size_t i = 0; i < longitud / 2; i++) {
        char aux = cadena[longitud - i - 1];
        cadena[longitud - i - 1] = cadena[i];
        cadena[i] = aux;
    }

    printf("%s\n", cadena);

    return 0;
}