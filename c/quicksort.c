#include <stdio.h> // Para el uso de funciones de entrada y salida, como printf (si se requiere para depuración o salida en el futuro).

/**
 * Encuentra el índice del elemento mínimo en un subarreglo.
 *
 * @param numeros Un puntero a un arreglo de enteros.
 * @param n La longitud del arreglo.
 * @param s El índice desde el cual se inicia la búsqueda del mínimo.
 * @return El índice del valor mínimo en el subarreglo que comienza en s y termina en n-1.
 */
int indice_del_minimo(int* numeros, int n, int s) {
    int p = s; // Inicializa el índice del mínimo en el índice de inicio s.
    // Itera sobre el subarreglo desde s hasta n-1.
    for (int i = s; i < n; i++) {
        // Actualiza el índice del mínimo si se encuentra un valor menor.
        if (numeros[i] < numeros[p]) {
            p = i;
        }
    }
    return p; // Devuelve el índice del valor mínimo encontrado.
}

/**
 * Intercambia dos elementos en un arreglo.
 *
 * @param numeros Un puntero a un arreglo de enteros.
 * @param s El índice del primer elemento a intercambiar.
 * @param e El índice del segundo elemento a intercambiar.
 */
void swap(int* numeros, int s, int e) {
    int aux = numeros[s]; // Guarda el valor de numeros[s] en una variable temporal.
    numeros[s] = numeros[e]; // Asigna el valor de numeros[e] a numeros[s].
    numeros[e] = aux; // Asigna el valor temporal a numeros[e].
}

/**
 * Ordena un arreglo de enteros en orden ascendente utilizando el algoritmo de selección.
 *
 * El algoritmo de selección encuentra el elemento mínimo en el subarreglo no ordenado
 * y lo intercambia con el primer elemento del subarreglo, luego repite este proceso
 * para el resto del arreglo hasta que esté completamente ordenado.
 *
 * @param numeros Un puntero a un arreglo de enteros que se desea ordenar.
 * @param n La longitud del arreglo.
 */
void ordenar(int* numeros, int n) {
    // Itera sobre cada elemento del arreglo, excepto el último.
    for (int i = 0; i < n-1; i++) {
        // Encuentra el índice del elemento mínimo en el subarreglo no ordenado.
        int p = indice_del_minimo(numeros, n, i);
        // Intercambia el elemento en la posición actual con el elemento mínimo encontrado.
        swap(numeros, i, p);
    }
}

int main() {
    // Ejemplo de uso del algoritmo de ordenación.
    int numeros[] = {64, 25, 12, 22, 11};
    int n = sizeof(numeros)/sizeof(numeros[0]); // Calcula la longitud del arreglo.

    // Llama a la función para ordenar el arreglo.
    ordenar(numeros, n);

    // Imprime el arreglo ordenado.
    printf("Arreglo ordenado: ");
    for (int i = 0; i < n; i++) {
        printf("%d ", numeros[i]);
    }
    printf("\n");

    return 0;
}