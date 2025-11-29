#include <stdio.h>

/**
 * Calcula el promedio de un arreglo de números enteros.
 *
 * @param numeros Un arreglo de enteros.
 * @param tam La cantidad de elementos en el arreglo.
 * @return El promedio de los elementos del arreglo, o 0.0 si el tamaño es 0.
 */
float promedio(int numeros[], int tam) {
    if (tam <= 0) { 
        return 0.0f; // Manejo de caso de arreglo vacío
    }
    
    long long acum = 0; // Usamos long long para evitar desbordamientos
    for (int i = 0; i < tam; i++) { 
        acum += numeros[i];
    }
    
    return (float)acum / tam; // Retornamos el promedio
}

int main() {
    int tam;

    // Solicitar la cantidad de elementos
    printf("Introduce la cantidad de elementos: ");
    scanf("%d", &tam);

    if (tam <= 0) {
        printf("El tamaño del arreglo debe ser mayor que 0.\n");
        return 1; // Terminamos el programa si el tamaño no es válido
    }

    int numeros[tam]; // Declarar el arreglo

    // Leer los elementos del arreglo
    for (int i = 0; i < tam; i++) {
        printf("Introduce el elemento %d: ", i + 1);
        scanf("%d", &numeros[i]);
    }

    // Calcular y mostrar el promedio
    float resultado = promedio(numeros, tam);
    printf("El promedio es: %.2f\n", resultado);

    return 0;
}
