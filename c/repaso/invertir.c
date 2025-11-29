// Implementar en C la función invertir_arreglo(int arreglo[], unsigned int n), que invierte el arreglo
// de números in-place.

#include <stddef.h>
#include <stdio.h>

/**
 * @brief Intercambia dos elementos en un arreglo.
 *
 * Esta función toma un arreglo de enteros y dos índices, 
 * intercambiando los elementos en esas posiciones.
 *
 * @param arreglo Puntero al arreglo de enteros.
 * @param s Índice del primer elemento a intercambiar.
 * @param e Índice del segundo elemento a intercambiar.
 */
void swap(int arreglo[], unsigned s, unsigned int e) {
    int aux = arreglo[s];
    arreglo[s] = arreglo[e];
    arreglo[e] = aux;
}

/**
 * @brief Invierte un arreglo de enteros en su lugar.
 *
 * Esta función utiliza una técnica de recursión implícita para 
 * invertir un arreglo de enteros. Toma el arreglo y dos índices 
 * que representan los extremos del segmento a invertir.
 *
 * @param arreglo Puntero al arreglo de enteros.
 * @param s Índice del inicio del segmento a invertir.
 * @param e Índice del final del segmento a invertir.
 */
void _invertir_arreglo(int arreglo[], unsigned int s, unsigned int e) {
    while (s <= e) {
        swap(arreglo, s++, e--);
    }
}

/**
 * @brief Función principal para invertir un arreglo de enteros.
 *
 * Esta función actúa como un envoltorio para la función 
 * _invertir_arreglo. Inicia la inversión del arreglo 
 * desde el primer hasta el último elemento.
 *
 * @param arreglo Puntero al arreglo de enteros.
 * @param len Longitud del arreglo de enteros.
 */
void invertir_arreglo(int arreglo[], unsigned int len) {
    _invertir_arreglo(arreglo, 0, len - 1);
}

int main(void) {
    int arr[] = {12, 3, 65, 76, 11, 0};
    invertir_arreglo(arr, 6);

    for (size_t i = 0; i < 6; i++) {
        printf("%d >> ", arr[i]);
    }
    printf("FIN\n");

    return 0;
}