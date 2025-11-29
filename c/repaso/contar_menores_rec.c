#include <stddef.h>
#include <stdio.h>

/**
 * @brief Cuenta la cantidad de elementos en el vector que son menores que un valor dado, 
 *        comenzando desde un índice específico.
 *
 * @param numeros Puntero a un array de enteros.
 * @param len Cantidad de elementos en el array.
 * @param valor Valor de referencia para comparar cada elemento.
 * @param indice Índice inicial desde el cual se comienza a contar los elementos menores al valor dado.
 * @return La cantidad de elementos en el array que son menores al valor dado a partir del índice especificado.
 */
unsigned int contar_menores_desde(const int* numeros, size_t len, int valor, size_t indice) {
    if (indice == len) {
        return 0;
    }
    int cantidad_menores = contar_menores_desde(numeros, len, valor, indice + 1);
    return (numeros[indice] < valor) ? 1 + cantidad_menores : cantidad_menores;
}

/**
 * @brief Cuenta la cantidad de elementos en el vector que son menores que un valor dado.
 *
 * @param numeros Puntero a un array de enteros.
 * @param len Cantidad de elementos en el array.
 * @param valor Valor de referencia para comparar cada elemento.
 * @return La cantidad de elementos en el array que son menores al valor dado.
 */
unsigned int contar_menores(const int* numeros, size_t len, int valor) {
    return contar_menores_desde(numeros, len, valor, 0);
}

/**
 * @brief Programa principal para probar la función contar_menores.
 *
 * @return 0 si el programa se ejecuta correctamente.
 */
int main(void) {
    int numeros[5] = {12, 45, 6, 23, 8};
    int valor = 20;
    printf("Cantidad de números menores a %d: %u\n", valor, contar_menores(numeros, 5, valor));
    return 0;
}