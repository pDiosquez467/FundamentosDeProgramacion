#include <stdio.h>

// Función auxiliar para intercambiar dos elementos en un arreglo.
// Parámetros:
//   arr: puntero al arreglo de enteros.
//   s: índice del primer elemento a intercambiar.
//   e: índice del segundo elemento a intercambiar.
void swap(int *arr, size_t s, size_t e) {
    int aux = arr[s];
    arr[s] = arr[e];
    arr[e] = aux;
}

// Función recursiva para invertir un subarreglo.
// Parámetros:
//   arr: puntero al arreglo de enteros.
//   s: índice inicial del subarreglo a invertir.
//   e: índice final del subarreglo a invertir.
void _invertir(int *arr, size_t s, size_t e) {
    if (s >= e) {
        return;
    }

    swap(arr, s, e);

    _invertir(arr, s + 1, e - 1);
}

// Función principal para invertir un arreglo completo.
// Parámetros:
//   arr: puntero al arreglo de enteros.
//   len: longitud del arreglo.
void invertir(int *arr, size_t len) {
    if (len > 1) { // Asegurarse de que haya algo que invertir.
        _invertir(arr, 0, len - 1);
    }
}

int main(void) {
    int arr[5] = {3, 5, 7, 1, 9}; 
    invertir(arr, 5); 

    for (size_t i = 0; i < 5; i++) {
        printf("%d >> ", arr[i]);
    }
    printf("FIN\n");

    return 0;
}