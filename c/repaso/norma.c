// Escribir en lenguaje C una función que recibe un arreglo de enteros y su longitud, y devuelve la norma del arreglo.
// La norma se calcula como $\sqrt{\sum{{x_i}^2}}$.

// Nota: la biblioteca math.h contiene las funciones double sqrt(double x) y double pow(double x, double y)

#include <stddef.h>
#include <math.h>
#include <stdio.h>

/**
 * Calcula la norma de un arreglo de enteros.
 * La norma se define como la raíz cuadrada de la suma de los cuadrados
 * de cada elemento en el arreglo: √(Σ(x_i^2)).
 *
 * @param arr Arreglo de enteros.
 * @param len Longitud del arreglo.
 * @return La norma del arreglo como un valor de tipo double.
 */
double norma(int arr[], int len) {
    double suma_cuad = 0.0;  
    for (size_t i = 0; i < len; i++) {
        suma_cuad += pow((double) arr[i], 2.0); 
    }
    return sqrt(suma_cuad);
}

int main(void) {
    int arr[] = {1, 1};
    printf("%f\n", norma(arr, 2));
    return 0;
}
