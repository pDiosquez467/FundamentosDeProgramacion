// Escribir en C un programa que pida al usuario dos palabras. El programa debe imprimir ambas palabras en una línea,
// separadas por una secuencia de puntos de forma tal que la longitud total de la línea sea de 30 caracteres. Ejemplo:

// Primera palabra: Hola
// Segunda palabra: Mundo
// Hola.....................Mundo

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAX_LENGTH 30

void procesar_cadena(char *s){
    size_t len = strlen(s);
    if(len > 0 && s[len - 1] == '\n'){
        s[len - 1] = '\0';
    }
}

int main(void){
    char palabra1[MAX_LENGTH];
    printf("Primera palabra: ");
    if(fgets(palabra1, sizeof(palabra1), stdin) == NULL){
        return EXIT_FAILURE;
    }

    char palabra2[MAX_LENGTH];
    printf("Segunda palabra: ");
    if(fgets(palabra2, sizeof(palabra2), stdin) == NULL){
        return EXIT_FAILURE;
    }

    procesar_cadena(palabra1);
    procesar_cadena(palabra2);

    size_t len1 = strlen(palabra1), len2 = strlen(palabra2);
    if(len1 + len2 > MAX_LENGTH){
        return EXIT_FAILURE;
    }

    printf("%s", palabra1);
    for (size_t i = 0; i < MAX_LENGTH - len1 - len2; i++)
    {
        printf(".");
    }
    printf("%s\n", palabra2);
    
    return EXIT_SUCCESS;
}