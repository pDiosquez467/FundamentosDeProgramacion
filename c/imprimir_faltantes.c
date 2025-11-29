// Implementar en C una función que reciba dos arreglos de enteros, y sus respectivos tamaños, e imprima los números del
// primer arreglo que no están presentes en el segundo.

#include <stdio.h>
#include <stdbool.h>

/// @brief Verifica si un número está presente en un arreglo.
/// @param numero El número a buscar.
/// @param numeros El arreglo donde se busca el número.
/// @param len La longitud del arreglo.
/// @return true si el número está en el arreglo, false en caso contrario.
bool esta_en(int numero, int* numeros, size_t len) {
    for (size_t i = 0; i < len; i++) {
        if (numeros[i] == numero) {
            return true;
        }
    }
    return false;
}

/// @brief Imprime los números del primer arreglo que no están en el segundo.
/// @param numeros El primer arreglo de enteros.
/// @param len1 La longitud del primer arreglo.
/// @param ignorados El segundo arreglo de enteros.
/// @param len2 La longitud del segundo arreglo.
void imprimir_faltantes(int* numeros, size_t len1, int* ignorados, size_t len2) {
    for (size_t i = 0; i < len1; i++) {
        if (!esta_en(numeros[i], ignorados, len2)) {
            printf("%d\n", numeros[i]); // Imprimir número si no está en el segundo arreglo
        }
    }
}

/// @brief Función principal del programa.
/// @return 0 si el programa se ejecuta correctamente.
int main(void) {
    int numeros[] = {1, 3, 4, 6, 7, 8}; 
    int ignorados[] = {2, 7}; 
    printf("Números en el primer arreglo que no están en el segundo:\n");
    imprimir_faltantes(numeros, sizeof(numeros) / sizeof(numeros[0]), ignorados, sizeof(ignorados) / sizeof(ignorados[0]));

    return 0; 
}