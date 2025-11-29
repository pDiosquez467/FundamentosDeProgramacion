// Escribir una función que se comporte como la función input de Python. Debe
// recibir un mensaje a imprimir, y luego debe leer una línea de texto de la consola y devolverla.
// La cadena producida debe ser alojada en el heap, y debe terminar con un \0. Asumir que la línea
// de texto ingresada no puede superar los 100 caracteres. Utilizar las funciones de la biblioteca
// estándar fputs y fgets.

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAX_LEN 100

/**
 * @brief Simula el comportamiento de la función `input` de Python.
 *
 * Esta función imprime un mensaje en la consola y luego lee una línea de texto ingresada por el usuario.
 * La línea de texto se almacena en memoria dinámica (heap) y se devuelve como un puntero.
 * 
 * @param mensaje Mensaje a imprimir en la consola antes de leer la entrada.
 *                Si es `NULL`, no se imprime ningún mensaje.
 * @return Un puntero a una cadena terminada en `\0` que contiene la entrada del usuario.
 *         Retorna `NULL` si ocurre un error en la asignación de memoria o en la lectura.
 * 
 * @note La línea ingresada no debe superar los 100 caracteres. Si lo hace, el contenido extra será ignorado.
 *       Es responsabilidad del llamador liberar la memoria devuelta.
 */
char *input(const char *mensaje) {
    if (mensaje != NULL) {
        fputs(mensaje, stdout);
    }

    char *buffer = malloc(MAX_LEN + 1);
    if (buffer == NULL) {
        return NULL; 
    }

    if (fgets(buffer, MAX_LEN + 1, stdin) == NULL) {
        free(buffer);
        return NULL; 
    }

    size_t len = strlen(buffer);
    if (len > 0 && buffer[len - 1] == '\n') {
        buffer[len - 1] = '\0';
    }

    return buffer; 
}
