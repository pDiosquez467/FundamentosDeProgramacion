// Implementar en C la función invertir_arreglo(int arreglo[], unsigned int n), que invierte el arreglo 
// de números in-place.

#include <stdio.h>

/**
 * @brief Intercambia dos elementos en un arreglo de enteros.
 *
 * @param arreglo Array de enteros.
 * @param s Índice del primer elemento a intercambiar.
 * @param e Índice del segundo elemento a intercambiar.
 */
void intercambiar(int arreglo[], unsigned int s, unsigned int e) {
    int aux = arreglo[s];
    arreglo[s] = arreglo[e];
    arreglo[e] = aux;
}

/**
 * @brief Función auxiliar recursiva para invertir el arreglo en un rango específico.
 *
 * @param arreglo Array de enteros a invertir.
 * @param inicio Índice inicial desde donde comienza la inversión.
 * @param fin Índice final hasta donde se realiza la inversión.
 */
void invertir_desde_hasta(int arreglo[], unsigned int inicio, unsigned int fin) {
    if (inicio >= fin) {
        return;
    }
    intercambiar(arreglo, inicio, fin);
    invertir_desde_hasta(arreglo, inicio + 1, fin - 1);
}

/**
 * @brief Invierte un arreglo de enteros in-place.
 *
 * @param arreglo Array de enteros a invertir.
 * @param n Cantidad de elementos en el array.
 */
void invertir_arreglo(int arreglo[], unsigned int n) {
    invertir_desde_hasta(arreglo, 0, n - 1);
}

/**
 * @brief Programa principal para probar la función invertir_arreglo.
 *
 * @return 0 si el programa se ejecuta correctamente.
 */
int main(void) {
    int arr[5] = {3, 5, 1, 22, 98};

    invertir_arreglo(arr, 5);

    for (size_t i = 0; i < 5; i++) {
        printf("%d -> ", arr[i]);
    }
    printf("FIN\n");

    return 0;
}