// Implementar en C una función que reciba dos arreglos de enteros (y sus respectivos tamaños), y que imprima
// los números del primer arreglo que no están presentes en el segundo.

// Ejemplo:

// int numeros[] = {1, 2, 7, 2, 3, 5};
// int ignorar[] = {2, 3};
// imprimir_faltantes(numeros, 6, ignorar, 2);

// Debe imprimir 1, 7 y 5

#include <stdio.h>

#include <stdio.h>

/**
 * @brief Verifica si un valor está presente en un arreglo de enteros.
 *
 * @param valor El valor a buscar en el arreglo.
 * @param arreglo Array de enteros donde se realiza la búsqueda.
 * @param len Cantidad de elementos en el array.
 * @return 1 si el valor está en el array, 0 en caso contrario.
 */
int pertenece(int valor, const int* arreglo, size_t len) {
    for (size_t i = 0; i < len; i++) {
        if (valor == arreglo[i]) {
            return 1;
        }
    }
    return 0;
}

/**
 * @brief Imprime los elementos de un arreglo que no están presentes en otro arreglo de elementos a ignorar.
 *
 * @param numeros Array de enteros cuyos elementos se van a verificar.
 * @param len_numeros Cantidad de elementos en el array 'numeros'.
 * @param ignorar Array de enteros que pertenece los elementos a ignorar.
 * @param len_ignorar Cantidad de elementos en el array 'ignorar'.
 */
void imprimir_faltantes(const int* numeros, size_t len_numeros, const int* ignorar, size_t len_ignorar) {
    for (size_t i = 0; i < len_numeros; i++) {
        if (!pertenece(numeros[i], ignorar, len_ignorar)) {
            printf("%d >> ", numeros[i]);
        }
    }
    printf("FIN\n");
}

/**
 * @brief Programa principal para probar la función imprimir_faltantes.
 *
 * @return 0 si el programa se ejecuta correctamente.
 */
int main(void) {
    int numeros[] = {1, 2, 7, 2, 3, 5};
    int ignorar[] = {2, 3};
    imprimir_faltantes(numeros, 6, ignorar, 2);

    return 0;
}