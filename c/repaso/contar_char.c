// Escribir en lenguaje C una función que recibe una cadena de caracteres e imprime la cantidad de apariciones de 
// cada caracter. Ejemplo:

// caracteres("Barbara")
// a: 3
// b: 1
// r: 2
// B: 1

// Ayuda: recordar que cada caracter (char) es un número entre 0 y 255. Usar un arreglo de 255 posiciones para contar
// la cantidad de ocurrencias de cada caracter.

#include <stddef.h>
#include <stdio.h>

/**
 * @brief Imprime la cantidad de apariciones de cada carácter en una cadena de caracteres.
 * 
 * @param s Puntero a la cadena de caracteres.
 */
void caracteres(char* s) {
    int ocurrencias[256] = {0}; 

    for (int i = 0; s[i] != '\0'; i++) {
        ocurrencias[(unsigned char)s[i]]++; 
    }

    printf("Ocurrencias:\n");
    for (int i = 0; i < 256; i++) {
        if (ocurrencias[i] != 0) {
            printf("%c: %d\n", i, ocurrencias[i]); 
        }
    }
}

int main(void) {
    caracteres("Barbara"); 
    return 0; 
}
